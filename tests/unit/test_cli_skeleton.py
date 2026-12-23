"""Unit tests for the FlagRewind CLI skeleton."""

from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from flagrewind.cli import app
from flagrewind.config import ExitCode, load_config

runner = CliRunner()


def test_cli_help_lists_all_subcommands() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    for cmd in ("doctor", "journal", "watch", "investigate", "plan", "apply", "undo", "report"):
        assert cmd in result.stdout


def test_cli_missing_config_exits_with_code_2(tmp_path: Path) -> None:
    result = runner.invoke(app, ["--config", str(tmp_path / "nope.yaml"), "doctor"])
    assert result.exit_code == int(ExitCode.CONFIG_ERROR)


def test_cli_missing_config_suggests_init(tmp_path: Path) -> None:
    result = runner.invoke(app, ["--config", str(tmp_path / "nope.yaml"), "doctor"])
    assert "flagrewind init" in result.stdout


def test_cli_subcommand_help_works_without_config(tmp_path: Path) -> None:
    missing = str(tmp_path / "nope.yaml")
    result = runner.invoke(app, ["--config", missing, "investigate", "--help"])
    assert result.exit_code == 0
    assert "Usage" in result.stdout


def test_cli_init_writes_safe_valid_config(tmp_path: Path) -> None:
    cfg_path = tmp_path / "flagrewind.yaml"
    result = runner.invoke(app, ["--config", str(cfg_path), "init"])
    assert result.exit_code == 0
    assert load_config(cfg_path).writable_environments() == set()


def test_cli_init_never_overwrites(tmp_path: Path) -> None:
    cfg_path = tmp_path / "flagrewind.yaml"
    cfg_path.write_text("keep me", encoding="utf-8")
    result = runner.invoke(app, ["--config", str(cfg_path), "init"])
    assert result.exit_code == int(ExitCode.CONFIG_ERROR)
    assert cfg_path.read_text(encoding="utf-8") == "keep me"


def test_readme_offline_flow_runs_from_starter_config(tmp_path: Path) -> None:
    base = ["--config", str(tmp_path / "flagrewind.yaml"), "--no-llm"]
    for args in (
        ["init"],
        ["investigate", "--symptom", "checkout errors"],
        ["plan", "INC-0001"],
        ["report", "INC-0001"],
    ):
        result = runner.invoke(app, [*base, *args])
        assert result.exit_code == 0, (args, result.stdout)
    assert list((tmp_path / ".flagrewind" / "incidents" / "INC-0001").glob("*.md"))


def test_cli_no_llm_flag_propagates(tmp_path: Path) -> None:
    repo_root = Path(__file__).resolve().parents[2]
    cfg_path = tmp_path / "flagrewind.yaml"
    cfg_path.write_text(
        (repo_root / "flagrewind.yaml").read_text(encoding="utf-8"), encoding="utf-8"
    )
    result = runner.invoke(
        app, ["--config", str(cfg_path), "--no-llm", "investigate", "--symptom", "unit check"]
    )
    assert result.exit_code == 0
    assert "rules-only" in result.stdout
