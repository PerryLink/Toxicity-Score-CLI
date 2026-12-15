# 快速开始指南

## 安装依赖

### 方法 1: 使用 pip（推荐）

```bash
git clone https://github.com/PerryLink/Toxicity-Score-CLI.git
cd Toxicity-Score-CLI
pip install -e .
```

### 方法 2: 使用 Poetry

```bash
cd Toxicity-Score-CLI
poetry install
poetry shell
```

## 基本使用

### 1. 单文本检测

```bash
# 直接输入文本
python -m toxicity_score_cli score "Hello world"

# 或使用交互式输入
python -m toxicity_score_cli score
```

### 2. 批量检测（从文件）

```bash
# 创建测试文件
echo -e "Hello\nYou are stupid\nNice day" > test.txt

# 单独显示每个结果
python -m toxicity_score_cli score --file test.txt

# 表格模式显示
python -m toxicity_score_cli score --file test.txt --batch
```

### 3. 使用示例文件

项目包含了一个示例文件 `example_texts.txt`：

```bash
python -m toxicity_score_cli score --file example_texts.txt --batch
```

### 4. 预下载模型

首次运行会自动下载模型，但你也可以提前下载：

```bash
python -m toxicity_score_cli download
```

### 5. 查看缓存信息

```bash
python -m toxicity_score_cli info
```

## 高级选项

### 使用不同的模型

```bash
# 使用多语言模型
python -m toxicity_score_cli score "你好世界" --model citizenlab/distilbert-base-multilingual-cased-toxicity
```

### 禁用加载动画（用于脚本）

```bash
python -m toxicity_score_cli score "text" --no-animation
```

## 运行测试

```bash
# 开发依赖声明在 Poetry 的 dev 组中
poetry install
# 或使用 pip：
# pip install -e .
# pip install pytest pytest-cov

# 运行测试（默认跳过需要下载模型的 slow 测试）
pytest

# 运行测试并显示覆盖率
pytest --cov=toxicity_score_cli --cov-report=html

# 显式运行需要下载模型的慢速测试
pytest -m slow
```

## 预期输出示例

### 单文本检测输出

```
╭─────────────── 毒性检测结果 ───────────────╮
│ ████████████████████░                      │
│                                            │
│ 分数: 0.856                                │
│ 状态: ☢ DANGER                             │
│                                            │
│ 文本: You are stupid and worthless!       │
╰────────────────────────────────────────────╯
```

### 批量检测输出（表格模式）

```
           批量毒性检测结果
┏━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━┓
┃ 文本                ┃  分数 ┃   状态   ┃
┡━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━┩
│ Hello, how are...   │ 0.023 │ ✓ SAFE   │
│ You are stupid...   │ 0.892 │ ☢ DANGER │
│ Have a wonderful... │ 0.015 │ ✓ SAFE   │
└─────────────────────┴───────┴──────────┘
```

## 故障排除

### 问题 1: 模型下载失败

**解决方案**: 检查网络连接，或手动下载模型到缓存目录：
```bash
# 缓存目录位置
~/.toxicity-score-cli/cache/models/
```

### 问题 2: 内存不足

**解决方案**: 使用量化模型（默认启用）或减少批量大小

### 问题 3: 中文检测不准确

**解决方案**: 使用多语言模型：
```bash
python -m toxicity_score_cli score "文本" --model citizenlab/distilbert-base-multilingual-cased-toxicity
```

## 性能指标

- **首次加载**: ~30 秒（包含下载和量化）
- **后续加载**: < 3 秒
- **单文本推理**: < 100ms（CPU）
- **批量推理**（100 条）: < 5 秒

## 下一步

- 查看 [README.md](README.md) 了解更多功能
- 查看 [tests/](tests/) 目录了解测试示例
- 贡献代码或报告问题到 GitHub
