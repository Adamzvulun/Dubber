import os
from pathlib import Path

import pytest

from dubber import app, config, migrate
from dubber.config import Settings


@pytest.fixture
def env(tmp_path, monkeypatch):
    for name in ("DUBBER_WORK_DIR", "DUBBER_OUTPUT_DIR", "ANTHROPIC_API_KEY"):
        monkeypatch.delenv(name, raising=False)
    data = tmp_path / "data"
    monkeypatch.setenv("DUBBER_ENV_FILE", str(data / ".env"))
    monkeypatch.setenv("DUBBER_GLOSSARY_FILE", str(data / "glossary.txt"))
    monkeypatch.setenv("DUBBER_COOKIES", str(data / "cookies.txt"))
    monkeypatch.setenv("DUBBER_WORK_DIR", str(data / "work"))
    monkeypatch.setenv("DUBBER_OUTPUT_DIR", str(tmp_path / "videos"))
    return tmp_path


def old_layout(root: Path) -> None:
    (root / ".env").write_text("ANTHROPIC_API_KEY=sk-old\n")
    (root / "glossary.txt").write_text("a = b")
    (root / "cookies.txt").write_text("c")
    (root / "window.json").write_text("{}")
    (root / "webview").mkdir()
    (root / "webview" / "x").write_text("x")
    (root / "dubber.log").write_text("log")
    (root / "work" / "v1").mkdir(parents=True)
    (root / "work" / "v1" / "a.wav").write_text("w")
    (root / "output" / "v1").mkdir(parents=True)
    (root / "output" / "v1" / "meta.json").write_text("{}")
    (root / "output" / "v1" / "video.mp4").write_bytes(b"video")


def run(root):
    # the work/output variables are set by the fixture, so migrate() would skip them: clear for the real flow
    return migrate.migrate(root, Settings())


@pytest.fixture
def free(env, monkeypatch):
    """No DUBBER_*_DIR variables (so migrate() moves work/ and output/), defaults inside tmp_path, never the repo."""
    monkeypatch.delenv("DUBBER_WORK_DIR")
    monkeypatch.delenv("DUBBER_OUTPUT_DIR")
    monkeypatch.setattr(config, "data_dirs", lambda platform=None: (env / "data", env / "videos"))
    return env


def test_full_old_layout_moves(free, monkeypatch):
    old = free / "old"
    old.mkdir()
    old_layout(old)
    s = Settings()
    s.work_dir, s.output_dir = free / "w", free / "videos"
    migrate.migrate(old, s)
    assert (free / "data" / ".env").read_text().startswith("ANTHROPIC")
    assert (free / "data" / "webview" / "x").is_file()
    assert (free / "data" / "dubber.log").is_file()
    assert (free / "w" / "v1" / "a.wav").is_file()
    assert (free / "videos" / "v1" / "meta.json").is_file()
    assert not (old / "work").exists() and not (old / ".env").exists()
    assert run(old) == []  # a repeat is a no-op


def test_partial_earlier_move_and_clash_never_overwrite(free):
    old = free / "old"
    old.mkdir()
    old_layout(old)
    (free / "data").mkdir()
    (free / "data" / ".env").write_text("NEW=1\n")
    s = Settings()
    s.work_dir, s.output_dir = free / "w", free / "videos"
    (free / "videos" / "v1").mkdir(parents=True)
    (free / "videos" / "v1" / "meta.json").write_text("new")
    (old / "output" / "v1" / "extra.txt").write_text("e")
    msgs = migrate.migrate(old, s)
    assert (free / "data" / ".env").read_text() == "NEW=1\n"
    assert (old / ".env").read_text().startswith("ANTHROPIC")  # kept
    assert (free / "videos" / "v1" / "meta.json").read_text() == "new"
    assert (old / "output" / "v1" / "meta.json").is_file()  # clash stays
    assert (free / "videos" / "v1" / "extra.txt").is_file()  # merged
    assert any("Оставлено" in m for m in msgs)


def test_failing_move_continues(free, monkeypatch):
    old = free / "old"
    old.mkdir()
    old_layout(old)
    real = migrate.os.rename

    def flaky(src, dst):
        if Path(src).name == "cookies.txt":
            raise PermissionError("locked")
        return real(src, dst)

    monkeypatch.setattr(migrate.os, "rename", flaky)
    monkeypatch.setattr(migrate.shutil, "copy2", lambda *a: (_ for _ in ()).throw(PermissionError("locked")))
    msgs = migrate.migrate(old, Settings())
    assert (old / "cookies.txt").is_file()
    assert (free / "data" / "glossary.txt").is_file()
    assert any("locked" in m for m in msgs)


def test_another_drive_copies_completely_and_an_interrupted_copy_retries(free, monkeypatch):
    old = free / "old"
    old.mkdir()
    old_layout(old)

    def no_rename(src, dst):
        raise OSError(18, "cross-device")  # as between drives

    monkeypatch.setattr(migrate.os, "rename", no_rename)
    real_copy = migrate.shutil.copy2
    monkeypatch.setattr(migrate.shutil, "copy2", lambda *a: (_ for _ in ()).throw(OSError("disk full")))
    migrate.migrate(old, Settings())
    assert not (free / "videos" / "v1" / "video.mp4").exists() and (old / "output" / "v1" / "video.mp4").is_file()
    monkeypatch.setattr(migrate.shutil, "copy2", real_copy)
    migrate.migrate(old, Settings())  # the next start finishes it
    assert (free / "videos" / "v1" / "video.mp4").is_file() and not (old / "output").exists()
    assert not list(free.rglob("*.part"))


def test_user_chosen_dirs_are_not_moved(env):
    old = env / "old"
    old.mkdir()
    old_layout(old)
    migrate.migrate(old, Settings())  # the fixture sets DUBBER_WORK_DIR / DUBBER_OUTPUT_DIR
    assert (old / "work" / "v1" / "a.wav").is_file() and (old / "output").is_dir()


def test_legacy_roots(env, monkeypatch):
    s = Settings()
    assert migrate.legacy_roots(s) == [config.PROJECT_ROOT]
    other = env / "other"
    other.mkdir()
    (s.env_file.parent).mkdir()
    note = s.env_file.parent / "legacy-root.txt"
    note.write_text("\ufeff" + str(other), encoding="utf-8")  # with the BOM Inno writes
    assert migrate.legacy_roots(s) == [config.PROJECT_ROOT]  # not a Dubber folder
    (other / "dubber").mkdir()
    (other / "dubber" / "__init__.py").write_text("")
    assert migrate.legacy_roots(s) == [config.PROJECT_ROOT, other]
    note.write_text(str(config.PROJECT_ROOT))
    assert migrate.legacy_roots(s) == [config.PROJECT_ROOT]  # no duplicate


def test_data_dirs(tmp_path, monkeypatch):
    assert config.data_dirs("linux") == (config.PROJECT_ROOT, config.PROJECT_ROOT / "output")
    monkeypatch.setattr(config, "_videos_folder", lambda: tmp_path / "Vid")
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "Local"))
    assert config.data_dirs("win32") == (tmp_path / "Local" / "Dubber", tmp_path / "Vid" / "Dubber")


def test_claude_key_in_old_env_survives_first_start(free, monkeypatch):
    for name in ("ANTHROPIC_API_KEY", "DUBBER_WORK_DIR"):  # recorded, so monkeypatch removes what the old .env sets
        monkeypatch.setenv(name, "x")
        monkeypatch.delenv(name)
    old = free / "old"
    old.mkdir()
    (old / ".env").write_text("ANTHROPIC_API_KEY=sk-old\nDUBBER_WORK_DIR=" + str(free / "mine") + "\n")
    monkeypatch.setattr(migrate, "PROJECT_ROOT", old)
    settings = app.migrate_old_data(config.load_settings())
    assert settings.claude_key == "sk-old"
    assert settings.work_dir == free / "mine"
    assert (free / "data" / ".env").is_file() and not (old / ".env").exists()


def test_only_one_start_migrates_at_a_time(free, monkeypatch):
    old = free / "old"
    old.mkdir()
    old_layout(old)
    monkeypatch.setattr(migrate, "legacy_roots", lambda s: [old])
    held = migrate.lock(free / "data")  # another start is moving files
    app.migrate_old_data(Settings())
    assert (old / "output" / "v1" / "video.mp4").is_file()  # untouched
    held.unlink()
    app.migrate_old_data(Settings())
    assert (free / "videos" / "v1" / "video.mp4").is_file() and not (free / "data" / migrate.LOCK_NAME).exists()


def test_a_stale_lock_from_a_crash_is_cleared(free):
    held = migrate.lock(free / "data")
    old_time = held.stat().st_mtime - migrate.STALE_LOCK - 1
    os.utime(held, (old_time, old_time))
    assert migrate.lock(free / "data") is not None


def test_an_unwritable_data_folder_never_stops_the_start(free, monkeypatch):
    monkeypatch.setattr(migrate, "lock", lambda d: (_ for _ in ()).throw(PermissionError("read-only")))
    assert app.migrate_old_data(Settings()).env_file == free / "data" / ".env"
