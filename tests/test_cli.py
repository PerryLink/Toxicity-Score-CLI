"""测试 CLI 接口"""

import pytest
from typer.testing import CliRunner
from toxicity_score_cli.cli import app

runner = CliRunner()


def test_cli_help():
    """测试帮助命令"""
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "toxicity-score-cli" in result.stdout


def test_score_command_help():
    """测试 score 命令帮助"""
    result = runner.invoke(app, ["score", "--help"])
    assert result.exit_code == 0
    assert "检测文本的毒性分数" in result.stdout


def test_download_command_help():
    """测试 download 命令帮助"""
    result = runner.invoke(app, ["download", "--help"])
    assert result.exit_code == 0
    assert "预下载模型" in result.stdout


def test_info_command():
    """测试 info 命令"""
    result = runner.invoke(app, ["info"])
    assert result.exit_code == 0
    assert "缓存目录" in result.stdout
