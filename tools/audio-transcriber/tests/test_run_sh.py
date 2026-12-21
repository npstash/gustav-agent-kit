"""Tests of run.sh in a copy of the tool with no requirements and a server that only writes a file."""

import shutil
import subprocess
from pathlib import Path

import pytest

RUN_SH: Path = Path(__file__).resolve().parent.parent / "run.sh"


@pytest.fixture
def tool(tmp_path: Path) -> Path:
    folder = tmp_path / "tool"
    (folder / "src").mkdir(parents=True)
    shutil.copy(src=RUN_SH, dst=folder / "run.sh")
    (folder / "requirements.txt").touch()
    (folder / "src" / "server.py").write_text(data="open('started', 'w').close()\n", encoding="utf-8")
    return folder


def run(tool: Path, *arguments: str) -> str:
    command = ["bash", str(tool / "run.sh"), *arguments]
    return subprocess.run(args=command, cwd=tool, check=True, capture_output=True, text=True).stdout


def test_install_does_not_start_the_server(tool: Path) -> None:
    assert run(tool, "install") == ""
    assert (tool / ".venv" / "bin" / "python").exists()
    assert not (tool / "started").exists()
    run(tool)
    assert (tool / "started").exists()


def test_install_replaces_a_runtime_without_pip(tool: Path) -> None:
    subprocess.run(args=["python3", "-m", "venv", "--without-pip", str(tool / ".venv")], check=True)
    run(tool, "install")
    subprocess.run(args=[str(tool / ".venv" / "bin" / "python"), "-m", "pip", "--version"], check=True)


def test_a_different_python_makes_a_new_runtime(tool: Path) -> None:
    run(tool, "install")
    old_file = tool / ".venv" / "old"
    old_file.touch()
    run(tool, "install")
    assert old_file.exists()
    (tool / ".venv" / "stamp.txt").write_text(data="Python 3.0.0\n", encoding="utf-8")
    run(tool, "install")
    assert not old_file.exists()
