# Contributing to Toxicity Score CLI

# 贡献指南

[English](#english) | [中文](#中文)

---

## English

Thank you for your interest in contributing to Toxicity Score CLI!

### Project Status

This is currently a personal project maintained by Chance Dean ([@PerryLink](https://github.com/PerryLink)). While contributions are welcome, please note that this project is primarily developed and maintained by a single person.

### How to Report Issues

If you encounter any bugs or have feature requests, please:

1. Check the [existing issues](https://github.com/PerryLink/toxicity-score-cli/issues) to avoid duplicates
2. Create a new issue with a clear title and description
3. Include:
   - Your operating system and Python version
   - Steps to reproduce the issue
   - Expected vs actual behavior
   - Any relevant error messages or logs

### Development Environment Setup

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/PerryLink/toxicity-score-cli.git
   cd toxicity-score-cli
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

4. **Run tests to verify setup**
   ```bash
   pytest
   ```

### Code Standards

This project follows **PEP 8** style guidelines. Please ensure your code:

- Uses 4 spaces for indentation (no tabs)
- Has maximum line length of 88 characters (Black formatter default)
- Includes docstrings for all public functions and classes
- Has meaningful variable and function names

**Before submitting code:**

```bash
# Format code with Black
black src tests

# Check code quality with Ruff
ruff check src tests

# Run tests
pytest

# Check test coverage
pytest --cov=toxicity_score_cli
```

### Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write clear, concise commit messages
   - Keep commits focused and atomic
   - Add tests for new functionality

3. **Ensure all checks pass**
   ```bash
   black src tests
   ruff check src tests
   pytest
   ```

4. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Create a Pull Request**
   - Provide a clear description of the changes
   - Reference any related issues
   - Explain the motivation and context

### Questions?

Feel free to open an issue for any questions or reach out to:
- Email: novelnexusai@outlook.com
- GitHub: [@PerryLink](https://github.com/PerryLink)

---

## 中文

感谢你对 Toxicity Score CLI 项目的关注!

### 项目状态

这是一个由 Chance Dean ([@PerryLink](https://github.com/PerryLink)) 个人维护的项目。虽然欢迎贡献,但请注意这个项目主要由一个人开发和维护。

### 如何报告问题

如果你遇到任何 bug 或有功能建议,请:

1. 检查[现有 issues](https://github.com/PerryLink/toxicity-score-cli/issues) 避免重复
2. 创建新 issue,提供清晰的标题和描述
3. 包含以下信息:
   - 你的操作系统和 Python 版本
   - 重现问题的步骤
   - 期望行为 vs 实际行为
   - 相关的错误信息或日志

### 开发环境搭建

1. **Fork 并克隆仓库**
   ```bash
   git clone https://github.com/PerryLink/toxicity-score-cli.git
   cd toxicity-score-cli
   ```

2. **创建虚拟环境**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows 系统: venv\Scripts\activate
   ```

3. **安装依赖**
   ```bash
   pip install -e ".[dev]"
   ```

4. **运行测试验证环境**
   ```bash
   pytest
   ```

### 代码规范

本项目遵循 **PEP 8** 代码风格指南。请确保你的代码:

- 使用 4 个空格缩进(不使用 tab)
- 最大行长度为 88 字符(Black 格式化工具默认值)
- 为所有公共函数和类添加文档字符串
- 使用有意义的变量名和函数名

**提交代码前:**

```bash
# 使用 Black 格式化代码
black src tests

# 使用 Ruff 检查代码质量
ruff check src tests

# 运行测试
pytest

# 检查测试覆盖率
pytest --cov=toxicity_score_cli
```

### Pull Request 流程

1. **创建功能分支**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **进行修改**
   - 编写清晰、简洁的提交信息
   - 保持提交专注和原子化
   - 为新功能添加测试

3. **确保所有检查通过**
   ```bash
   black src tests
   ruff check src tests
   pytest
   ```

4. **推送到你的 fork**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **创建 Pull Request**
   - 提供清晰的变更描述
   - 引用相关的 issues
   - 解释修改的动机和背景

### 有问题?

欢迎通过以下方式联系:
- 邮箱: novelnexusai@outlook.com
- GitHub: [@PerryLink](https://github.com/PerryLink)
