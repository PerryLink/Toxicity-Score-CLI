# Toxicity Score CLI
[![Gitee](https://img.shields.io/badge/Gitee-mirror-c71d23?logo=gitee)](https://gitee.com/perrylink/toxicity-score-cli)

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A local text toxicity detection CLI tool - Privacy-focused, fast response, fully offline.

本地文本毒性检测 CLI 工具 - 隐私保护、快速响应、完全离线。

---

## Features | 核心特性

- 🔒 **Privacy Protection** | **隐私保护**: Local inference, data never leaves your device | 本地推理，数据不离开你的设备
- ⚡ **Fast Response** | **快速响应**: Quantized model, 2-3x faster inference | 量化模型，推理速度提升 2-3 倍
- 📊 **Visualization** | **可视化**: Geiger counter-style terminal interface | 盖革计数器风格的终端界面
- 📦 **Batch Processing** | **批量处理**: Support file input and batch analysis | 支持文件输入和批量分析
- 🌐 **Offline Available** | **离线可用**: Fully offline operation | 完全离线运行

## Quick Start | 快速开始

### Installation | 安装

```bash
pip install "git+https://github.com/PerryLink/Toxicity-Score-CLI.git"
# （PyPI 未发布，源码直装）
```

Or install from source | 或从源码安装:

```bash
git clone https://github.com/PerryLink/toxicity-score-cli.git
cd toxicity-score-cli
pip install -e .
```

### Basic Usage | 基本使用

**Single text detection | 单文本检测:**

```bash
toxicity-score-cli score "your text here"
```

**Interactive input | 交互式输入:**

```bash
toxicity-score-cli score
```

**File input | 文件输入:**

```bash
toxicity-score-cli score --file texts.txt
```

**Batch mode (table output) | 批量模式（表格输出）:**

```bash
toxicity-score-cli score --file texts.txt --batch
```

**Pre-download model | 预下载模型:**

```bash
toxicity-score-cli download
```

**View cache info | 查看缓存信息:**

```bash
toxicity-score-cli info
```

## Usage Guide | 使用指南

### Command Options | 命令选项

- `--file, -f`: Specify input file (one text per line) | 指定输入文件（每行一个文本）
- `--batch, -b`: Enable batch mode with table output | 启用批量模式，表格输出
- `--model, -m`: Specify model to use (default: unitary/toxic-bert) | 指定使用的模型（默认：unitary/toxic-bert）
- `--no-animation`: Disable loading/progress spinners (useful in scripts) | 禁用加载/处理进度指示（适合脚本）

### Example Workflow | 示例工作流

1. Download the model first (optional) | 首先下载模型（可选）:
   ```bash
   toxicity-score-cli download
   ```

2. Test with a single text | 测试单个文本:
   ```bash
   toxicity-score-cli score "This is a test message"
   ```

3. Batch process multiple texts | 批量处理多个文本:
   ```bash
   toxicity-score-cli score --file example_texts.txt --batch
   ```

## Project Structure | 项目结构

```
toxicity-score-cli/
├── src/
│   └── toxicity_score_cli/
│       ├── __init__.py
│       ├── cli.py           # CLI interface | CLI 接口
│       ├── core.py          # Core model processing | 核心模型处理
│       ├── visualizer.py    # Terminal visualization | 终端可视化
│       └── utils.py         # Utility functions | 工具函数
├── tests/                   # Test files | 测试文件
├── pyproject.toml          # Project configuration | 项目配置
├── README.md               # This file | 本文件
├── LICENSE                 # License file | 许可证文件
└── CONTRIBUTING.md         # Contribution guide | 贡献指南
```

## Tech Stack | 技术栈

- **Python**: 3.8+
- **CLI Framework**: [Typer](https://typer.tiangolo.com/) - Modern CLI framework
- **UI/Visualization**: [Rich](https://rich.readthedocs.io/) - Terminal formatting and visualization
- **ML Framework**: [PyTorch](https://pytorch.org/) - Deep learning framework
- **NLP Model**: [Transformers](https://huggingface.co/transformers/) - Hugging Face transformers library
- **Model**: [unitary/toxic-bert](https://huggingface.co/unitary/toxic-bert) - Pre-trained toxicity detection model
- **Testing**: pytest, pytest-cov
- **Code Quality**: black, ruff

## Development | 开发

```bash
# Development install (dev tools live in the Poetry dev group) | 开发安装（开发依赖在 Poetry dev 组）
poetry install

# Or with pip | 或使用 pip
pip install -e .
pip install pytest pytest-cov black ruff

# Run tests | 运行测试
pytest

# By default tests that download the model are deselected | 默认跳过需要下载模型的测试
# Run them explicitly (requires network / model download) | 显式运行慢速测试（需要联网/下载模型）
pytest -m slow

# Code formatting | 代码格式化
black src tests
ruff check src tests
```

## License | 许可证

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

本项目采用 Apache License 2.0 许可证 - 详见 [LICENSE](LICENSE) 文件。

Copyright 2026 Chance Dean (novelnexusai@outlook.com)

## Contributing | 贡献

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

欢迎贡献！详见 [CONTRIBUTING.md](CONTRIBUTING.md)。
