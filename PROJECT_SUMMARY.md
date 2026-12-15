# Toxicity Score CLI - 项目实现总结

## 📋 项目概述

- **项目名称**: Toxicity Score CLI
- **版本**: 0.1.0
- **描述**: 本地文本毒性检测 CLI 工具
- **许可证**: Apache License 2.0（见 `LICENSE`）
- **最后核对**: 2026-12-15

## ✅ 已实现的功能

### 核心模块

- `src/toxicity_score_cli/core.py`：模型加载/缓存、PyTorch 动态量化、单条与批量推理。
- `src/toxicity_score_cli/visualizer.py`：盖革计数器风格面板与批量结果表格；颜色映射
  绿 → 黄 → 橙（`orange1`）→ 红；用户文本会经 Rich 转义。
- `src/toxicity_score_cli/cli.py`：`score`、`download`、`info` 三个子命令；
  支持 `--file`、`--batch`、`--model`、`--no-animation`（关闭加载/处理进度指示）。
- `src/toxicity_score_cli/utils.py`：缓存目录与模型路径管理、文本文件读取。

### 测试

- `tests/test_core.py`：评分器初始化，以及带 `@pytest.mark.slow` 的真实模型推理测试。
- `tests/test_cli.py`：CLI 帮助与 `info` 命令。
- `tests/test_utils.py`：工具函数。
- `tests/test_visualizer.py`：颜色映射、WARNING 分数段渲染与 Rich markup 转义。
- `pytest.ini` 默认通过 `-m "not slow"` 跳过需要联网下载模型的测试；
  需要验证真实推理时运行 `pytest -m slow`。

### 配置与文档

- `pyproject.toml`：Poetry 配置与依赖。
- `setup.py`：Setuptools 兼容配置。
- `README.md`、`QUICKSTART.md`、`example_texts.txt`。

## 📂 项目结构

```
toxicity-score-cli/
├── src/toxicity_score_cli/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── core.py
│   ├── visualizer.py
│   └── utils.py
├── tests/
│   ├── __init__.py
│   ├── test_cli.py
│   ├── test_core.py
│   ├── test_utils.py
│   └── test_visualizer.py
├── LICENSE
├── README.md
├── QUICKSTART.md
├── example_texts.txt
├── pyproject.toml
├── pytest.ini
└── setup.py
```

仓库当前没有 `.github/` 目录，因此没有自带的 CI/CD workflow。

## 🚀 使用方法

```bash
# 安装（源码直装；PyPI 尚未发布）
git clone https://github.com/PerryLink/Toxicity-Score-CLI.git
cd Toxicity-Score-CLI
pip install -e .

# 单文本检测
python -m toxicity_score_cli score "Hello world"

# 文件检测（表格输出）
python -m toxicity_score_cli score --file example_texts.txt --batch

# 预下载模型
python -m toxicity_score_cli download

# 查看缓存信息
python -m toxicity_score_cli info
```

## 🔄 后续可选项

- 发布到 PyPI / 创建 GitHub Release
- 添加 CI workflow
- 导出结果为 JSON/CSV、自定义阈值
