"""Behavior tests for the handoff skill's ``handoff_path.py`` helper."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from conftest import GIT_ENV, commit_file, git, init_repo, requires, run_script

SKILL = "handoff"
SCRIPT = "handoff_path.py"


@pytest.fixture
def home(tmp_path: Path) -> Path:
    return tmp_path / "handoffs"


def handoff(home: Path, cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return run_script(SKILL, SCRIPT, *args, cwd=cwd, env={"HANDOFF_HOME": str(home)})


def touch(path: Path, mtime: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x\n", encoding="utf-8")
    os.utime(path, (mtime, mtime))


def test_new_numbers_per_topic(tmp_path: Path, home: Path) -> None:
    repo = init_repo(tmp_path / "My Repo")
    first = handoff(home, repo, "new", "Auth Fix")
    assert first.returncode == 0, first.stderr
    path = Path(first.stdout.strip())
    assert path == home / "my-repo" / "handoff-auth-fix-1.md"
    assert path.is_absolute()

    path.write_text("x\n", encoding="utf-8")
    (path.parent / "handoff-auth-fix-7.md").write_text("x\n", encoding="utf-8")
    assert handoff(home, repo, "new", "auth-fix").stdout.strip().endswith("handoff-auth-fix-8.md")
    assert handoff(home, repo, "new", "other").stdout.strip().endswith("handoff-other-1.md")


def test_latest_and_list_sort_by_mtime(tmp_path: Path, home: Path) -> None:
    repo = init_repo(tmp_path / "proj")
    folder = home / "proj"
    touch(folder / "handoff-a-1.md", 100)
    touch(folder / "handoff-b-1.md", 300)
    touch(folder / "handoff-a-2.md", 200)

    assert handoff(home, repo, "latest").stdout.strip() == str(folder / "handoff-b-1.md")
    assert handoff(home, repo, "latest", "a").stdout.strip() == str(folder / "handoff-a-2.md")
    listed = handoff(home, repo, "list").stdout.split()
    assert [Path(p).name for p in listed] == ["handoff-b-1.md", "handoff-a-2.md", "handoff-a-1.md"]


def test_latest_fails_when_empty(tmp_path: Path, home: Path) -> None:
    repo = init_repo(tmp_path / "proj")
    result = handoff(home, repo, "latest")
    assert result.returncode == 1
    assert "no handoffs" in result.stderr


def test_git_worktree_shares_main_repo_folder(tmp_path: Path, home: Path) -> None:
    repo = init_repo(tmp_path / "proj")
    commit_file(repo, "README.md", "v1\n", "chore: initial")
    worktree = tmp_path / "elsewhere" / "feature"
    git(repo, "worktree", "add", "-b", "feature", str(worktree))
    assert handoff(home, worktree, "new", "t").stdout.strip() == str(home / "proj" / "handoff-t-1.md")


@requires("jj")
def test_jj_workspace_shares_main_repo_folder(tmp_path: Path, home: Path) -> None:
    repo = tmp_path / "proj"
    config = tmp_path / "jj.toml"
    config.write_text('[user]\nname = "T"\nemail = "t@example.com"\n', encoding="utf-8")
    env = {**GIT_ENV, "JJ_CONFIG": str(config)}
    subprocess.run(["jj", "git", "init", str(repo)], env=env, check=True, capture_output=True)
    workspace = tmp_path / "ws" / "feature"
    workspace.parent.mkdir()
    subprocess.run(
        ["jj", "workspace", "add", str(workspace)], cwd=repo, env=env, check=True, capture_output=True
    )
    assert handoff(home, workspace, "new", "t").stdout.strip() == str(home / "proj" / "handoff-t-1.md")


def test_outside_repo_uses_directory_name(tmp_path: Path, home: Path) -> None:
    plain = tmp_path / "notes"
    plain.mkdir()
    assert handoff(home, plain, "new", "t").stdout.strip() == str(home / "notes" / "handoff-t-1.md")
