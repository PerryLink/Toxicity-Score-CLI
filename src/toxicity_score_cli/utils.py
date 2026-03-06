"""工具函数模块"""

from pathlib import Path
from typing import List


def get_cache_dir() -> Path:
    """返回缓存目录路径"""
    return Path.home() / ".toxicity-score-cli" / "cache"


def ensure_cache_dir() -> Path:
    """创建缓存目录（如果不存在）"""
    cache_dir = get_cache_dir()
    cache_dir.mkdir(parents=True, exist_ok=True)
    return cache_dir


def get_model_cache_path(model_name: str) -> Path:
    """返回特定模型的缓存路径"""
    cache_dir = ensure_cache_dir()
    model_dir = cache_dir / "models" / model_name.replace("/", "_")
    model_dir.mkdir(parents=True, exist_ok=True)
    return model_dir


def read_texts_from_file(file_path: Path) -> List[str]:
    """从文件读取文本（每行一个）"""
    with open(file_path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]
