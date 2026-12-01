"""Move data from the old program folder to the Windows data folders (ADR-051, PLAN 5.5).

Safe to repeat and to interrupt: an item moves only if its new place is free, a folder merges child by child,
nothing is overwritten, and nothing is deleted that wasn't moved. What can't move stays and is logged.
"""

from __future__ import annotations

import contextlib
import os
import shutil
import time
from pathlib import Path

from .config import PROJECT_ROOT, Settings


def legacy_roots(settings: Settings) -> list[Path]:
    """The program folder, plus the old folder the installer noted in `legacy-root.txt` (if it is a Dubber folder)."""
    roots = [PROJECT_ROOT]
    try:
        note = settings.env_file.parent / "legacy-root.txt"
        noted = Path(note.read_text(encoding="utf-8-sig").strip())  # utf-8-sig: Inno writes a BOM
        if (noted / "dubber" / "__init__.py").is_file() and noted.resolve() != PROJECT_ROOT.resolve():
            roots.append(noted)
    except (OSError, ValueError):
        pass
    return roots


def _move_file(src: Path, dst: Path) -> None:
    """Rename when on the same drive; else copy to a .part file and rename it only when complete, so an interrupted
    copy never leaves a half video under the real name (the next run then retries)."""
    try:
        os.rename(src, dst)
    except FileExistsError:
        raise  # another start got there first: never overwrite
    except OSError:
        part = dst.with_name(dst.name + ".part")
        shutil.copy2(src, part)
        os.replace(part, dst)
        src.unlink()


def _move(src: Path, dst: Path, log: list[str]) -> None:
    try:
        if src.resolve() == dst.resolve():
            return
        if src.is_dir() and not src.is_symlink():
            if not dst.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                try:
                    os.rename(src, dst)  # same drive: the whole folder at once
                    log.append(f"Перенесено: {src} -> {dst}")
                    return
                except OSError:
                    dst.mkdir()
            if dst.is_dir():
                for child in list(src.iterdir()):
                    _move(child, dst / child.name, log)
                if not any(src.iterdir()):
                    src.rmdir()
                return
        elif not dst.exists() and not dst.is_symlink():
            dst.parent.mkdir(parents=True, exist_ok=True)
            _move_file(src, dst)
            log.append(f"Перенесено: {src} -> {dst}")
            return
        log.append(f"Оставлено на месте (в новой папке уже есть): {src}")
    except OSError as err:
        log.append(f"Не удалось перенести {src}: {err}")


LOCK_NAME = "migrate.lock"
STALE_LOCK = 6 * 3600  # seconds; a lock this old is from a start that crashed


def lock(data_dir: Path) -> Path | None:
    """Only one Dubber migrates at a time: a second start during a long copy must not move the same files.
    The lock file, or None if another start holds it."""
    data_dir.mkdir(parents=True, exist_ok=True)
    path = data_dir / LOCK_NAME
    with contextlib.suppress(OSError):
        if time.time() - path.stat().st_mtime > STALE_LOCK:
            path.unlink()
    try:
        os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        return None
    return path


def migrate(old_root: Path, settings: Settings) -> list[str]:
    """Move the old folder's data to the places in `settings`; returns messages for the log."""
    data = settings.env_file.parent
    items = [
        (".env", settings.env_file),
        ("glossary.txt", settings.glossary_file),
        ("cookies.txt", settings.cookies_file),
        ("window.json", data / "window.json"),
        ("webview", data / "webview"),
        ("dubber.log", data / "dubber.log"),
        ("dubber.log.1", data / "dubber.log.1"),
    ]
    # A folder the user chose in .env (DUBBER_WORK_DIR / DUBBER_OUTPUT_DIR) is theirs: leave the old one alone.
    if not os.environ.get("DUBBER_WORK_DIR"):
        items.append(("work", settings.work_dir))
    if not os.environ.get("DUBBER_OUTPUT_DIR"):
        items.append(("output", settings.output_dir))
    log: list[str] = []
    for name, dst in items:
        if (old_root / name).exists():
            _move(old_root / name, dst, log)
    return log
