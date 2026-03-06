"""测试工具函数"""

import pytest
from pathlib import Path
from toxicity_score_cli.utils import (
    get_cache_dir,
    ensure_cache_dir,
    get_model_cache_path,
    read_texts_from_file
)


def test_get_cache_dir():
    """测试获取缓存目录"""
    cache_dir = get_cache_dir()
    assert isinstance(cache_dir, Path)
    assert ".toxicity-score-cli" in str(cache_dir)


def test_ensure_cache_dir(tmp_path, monkeypatch):
    """测试创建缓存目录"""
    test_cache = tmp_path / "test_cache"
    monkeypatch.setattr("toxicity_score_cli.utils.get_cache_dir", lambda: test_cache)

    result = ensure_cache_dir()
    assert result.exists()
    assert result.is_dir()


def test_get_model_cache_path(tmp_path, monkeypatch):
    """测试获取模型缓存路径"""
    test_cache = tmp_path / "test_cache"
    monkeypatch.setattr("toxicity_score_cli.utils.get_cache_dir", lambda: test_cache)

    model_path = get_model_cache_path("unitary/toxic-bert")
    assert model_path.exists()
    assert "unitary_toxic-bert" in str(model_path)


def test_read_texts_from_file(tmp_path):
    """测试从文件读取文本"""
    test_file = tmp_path / "test.txt"
    test_file.write_text("line1\nline2\n\nline3\n", encoding="utf-8")

    texts = read_texts_from_file(test_file)
    assert len(texts) == 3
    assert texts == ["line1", "line2", "line3"]
