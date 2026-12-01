"""Keeps a PC on the newest GitHub Release (Adam publishes a release, every PC follows on its next start; ADR-051).

A release carries `latest.json` ({version, app, sha256, runtime, setup, setup_sha256}) and the program as
`app-X.Y.Z.zip`. At start
`app.main()` reads `latest.json`; when its version is newer, it downloads the ZIP, checks its SHA-256, replaces the
program files and starts the new version. When the release needs another Python (`runtime`) and this is an installed
copy, it runs the release's setup silently instead (the setup replaces everything) and the program just exits.
The website offers the same as a button when a newer version appears
while it runs. The user's data (`.env`, `glossary.txt`, `work/`, `output/`, `.venv/`, logs) is never touched: those
names are not in the repository, and they are skipped even if they were.

Off in a git checkout (a developer's copy) and with DUBBER_AUTO_UPDATE=0. For a rehearsal without GitHub,
DUBBER_UPDATE_SOURCE=<url> serves `<url>/latest.json`, `<url>/<app>` and `<url>/<setup>` instead.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import zipfile
from collections.abc import Callable
from pathlib import Path

from .config import PROJECT_ROOT

REPO = "Adamzvulun/Dubber"
MANIFEST = ".dubber-files"  # program files the last update installed: files a new version dropped get removed
DEPS_STAMP = ".dubber-deps"  # hash of the pyproject.toml whose components were installed last
KEEP = {".env", "glossary.txt", "cookies.txt", "work", "output", "models", "ffmpeg", "cloudflared", ".venv",
        "install.log", "dubber.log", "dubber.log.1", ".git", MANIFEST, DEPS_STAMP}
VERSION_FILE = "dubber/__init__.py"
_VERSION = re.compile(r'^__version__\s*=\s*"([^"]+)"', re.M)

# (url, timeout seconds) -> body
FetchFn = Callable[[str, float], bytes]


class UpdateError(Exception):
    """The update could not be downloaded or installed; the current version keeps working."""


def _fetch(url: str, timeout: float) -> bytes:
    from urllib.request import Request, urlopen

    with urlopen(Request(url, headers={"User-Agent": "Dubber-updater"}), timeout=timeout) as response:
        return response.read()


def version_tuple(version: str) -> tuple[int, ...]:
    return tuple(int(n) for n in re.findall(r"\d+", version)[:3])


def is_newer(latest: str | None, current: str) -> bool:
    return bool(latest) and version_tuple(latest) > version_tuple(current)


class Updater:
    def __init__(self, root: Path = PROJECT_ROOT, repo: str = REPO, fetch: FetchFn = _fetch,
                 run: Callable[..., object] = subprocess.run, python: str = sys.executable,
                 popen: Callable[..., object] = subprocess.Popen):
        self.root, self.fetch, self.run, self.python, self.popen = root, fetch, run, python, popen
        self.release: dict = {}  # the parsed latest.json of the last latest() call
        self.setup_started = False  # install() handed over to the release's setup: the program must just exit
        source = os.environ.get("DUBBER_UPDATE_SOURCE")
        self.latest_url = f"{source}/latest.json" if source else f"https://github.com/{repo}/releases/latest/download/latest.json"
        self.assets_url = source or f"https://github.com/{repo}/releases/download/v{{version}}"

    def enabled(self) -> bool:
        return os.environ.get("DUBBER_AUTO_UPDATE", "1") != "0" and not (self.root / ".git").exists()

    def latest(self, timeout: float = 5.0) -> str | None:
        """The newest release's version, or None when GitHub can't be reached (no internet: just start as usual)."""
        try:
            release = json.loads(self.fetch(self.latest_url, timeout).decode("utf-8-sig"))
            version = release["version"]
            if not (isinstance(version, str) and re.fullmatch(r"\d+\.\d+\.\d+", version)):
                return None
        except Exception:  # offline, proxy, GitHub down, no release yet (404), bad JSON
            return None
        self.release = release
        return version

    def _asset(self, name: object, timeout: float) -> bytes:
        if not (isinstance(name, str) and re.fullmatch(r"[\w.-]+", name)):  # a plain file name, nothing else
            raise UpdateError("the release has a bad file name")
        try:
            return self.fetch(f"{self.assets_url.format(version=self.release['version'])}/{name}", timeout)
        except Exception as exc:
            raise UpdateError(f"download failed: {exc}") from exc

    def install(self, timeout: float = 120.0) -> str:
        """Download the release and put its files in place; returns the installed version. Raises UpdateError."""
        if not self.release and not self.latest(timeout):
            raise UpdateError("download failed: no release found")
        release = self.release
        if release.get("runtime") not in (None, platform.python_version()) and release.get("setup") \
                and (self.root.parent / "unins000.exe").is_file():  # same test as app.shortcut_command
            self._run_setup(release, timeout)
            return release["version"]
        data = self._asset(release.get("app"), timeout)
        if hashlib.sha256(data).hexdigest() != str(release.get("sha256", "")).lower():
            raise UpdateError("checksum of the download does not match")
        try:
            files = _read_zip(data)
        except Exception as exc:
            raise UpdateError(f"download failed: {exc}") from exc
        match = _VERSION.search(files[VERSION_FILE].decode("utf-8"))
        if not match:
            raise UpdateError("the download has no version")
        if match.group(1) != release["version"]:  # a mislabelled release could move a PC back: only ever higher
            raise UpdateError(f"the download is {match.group(1)}, the release says {release['version']}")
        stamp = _read(self.root / DEPS_STAMP).decode("ascii", "replace").strip()
        new_deps = hashlib.sha1(files["pyproject.toml"]).hexdigest()
        # A PC installed from a ZIP has no stamp yet: its components match the pyproject.toml it came with.
        deps_changed = new_deps != (stamp or hashlib.sha1(_read(self.root / "pyproject.toml")).hexdigest())
        try:
            self._apply(files, deps_changed)
        except OSError as exc:  # e.g. a file locked by antivirus on Windows
            raise UpdateError(f"could not replace the program files: {exc}") from exc
        finally:
            for partial in self.root.rglob("*.partial"):
                if partial.relative_to(self.root).parts[0] not in KEEP:
                    partial.unlink(missing_ok=True)
        return match.group(1)

    def _run_setup(self, release: dict, timeout: float) -> None:
        """A new Python is needed: the release's setup replaces everything, silently, in this install folder, and
        starts Dubber again when done (/LAUNCH=1, installer/dubber.iss). Runs only with a matching checksum."""
        data = self._asset(release["setup"], timeout)
        if hashlib.sha256(data).hexdigest() != str(release.get("setup_sha256", "")).lower():
            raise UpdateError("checksum of the setup does not match")
        # One fixed file, replaced by each update: no setup copies pile up in %TEMP%.
        setup = Path(tempfile.gettempdir()) / "DubberSetup-update.exe"
        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0) | getattr(subprocess, "DETACHED_PROCESS", 0)
        try:
            setup.write_bytes(data)
            self.popen([str(setup), "/VERYSILENT", "/SUPPRESSMSGBOXES", "/CURRENTUSER", f"/DIR={self.root.parent}",
                        "/LAUNCH=1"], creationflags=flags)
        except OSError as exc:
            setup.unlink(missing_ok=True)
            raise UpdateError(f"could not start the setup: {exc}") from exc
        # shortcut: the detached setup's result isn't seen; if its pip step fails, setup exits with code 10 and
        # doesn't relaunch (its "Setup Log <date>.txt" is in %TEMP%), and the user runs DubberSetup.exe again.
        # Add a report if it happens.
        self.setup_started = True

    def _apply(self, files: dict[str, bytes], deps_changed: bool) -> None:
        """Put the files in place. The version file goes last, only once everything else worked: until then the PC
        still reports its old version, so a failed update is simply tried again on the next start."""
        for name, content in sorted(files.items(), key=lambda item: item[0] == VERSION_FILE):
            if name == VERSION_FILE:
                pip = [self.python, "-m", "pip", "install", "-q", "--upgrade", "--disable-pip-version-check"]
                if deps_changed:  # new or updated components (like install_windows.bat)
                    (self.root / DEPS_STAMP).write_text("pending")  # a failed install is redone next time
                    done = self.run([*pip, "--no-build-isolation", "-e", "."], cwd=self.root)
                    if getattr(done, "returncode", 0):
                        raise UpdateError("installing the new components failed (run install_windows.bat)")
                    (self.root / DEPS_STAMP).write_text(hashlib.sha1(files["pyproject.toml"]).hexdigest())
                # YouTube, TikTok, Instagram change often; a fresh downloader (with curl-cffi) fixes most
                self.run([*pip, "yt-dlp[default,curl-cffi]"], cwd=self.root)
            target = self.root / name
            if _read(target) == content:
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            partial = target.with_name(target.name + ".partial")
            partial.write_bytes(content)
            partial.replace(target)
        manifest = self.root / MANIFEST
        for name in set(_read(manifest).decode("utf-8", "replace").splitlines()) - set(files):
            if _safe_name(name):
                (self.root / name).unlink(missing_ok=True)
        manifest.write_text("\n".join(sorted(files)) + "\n", encoding="utf-8")


def _safe_name(name: str) -> bool:
    """A plain relative path inside the program folder, outside the user's data (no "..", drive or backslash)."""
    parts = name.split("/")
    return (bool(name) and "\\" not in name and ":" not in name and parts[0] not in KEEP
            and all(p not in ("", ".", "..") for p in parts))


def _read(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError:
        return b""


def _read_zip(data: bytes) -> dict[str, bytes]:
    """{path inside the repository: content} from the release ZIP (one top folder, "Dubber/")."""
    files: dict[str, bytes] = {}
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for item in archive.infolist():
            name = item.filename.partition("/")[2]
            if not item.is_dir() and _safe_name(name):
                files[name] = archive.read(item)
    if VERSION_FILE not in files or "pyproject.toml" not in files:
        raise UpdateError("the download is not a Dubber version")
    return files
