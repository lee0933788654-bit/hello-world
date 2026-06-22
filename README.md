# Hello World Lab

一个面向编程初学者的开源练习仓库，用简单、可运行、可测试的示例帮助新手理解 Python 项目的基本结构。

This repository is a beginner-friendly open source lab for learning how a small Python project is organized, tested, documented, and maintained.

## 项目目标

- 用最小示例讲清楚 Python 函数、命令行程序和自动化测试。
- 给初学者一个可以 fork、修改、提交 PR 的练习项目。
- 持续补充中文说明、入门任务和简单测试案例。
- 作为学习 AI 辅助编程、代码审查和文档维护的公开样例。

## 功能

- `hello_world.greet()`：生成问候语。
- `hello-world` 命令行工具：在终端输出问候语。
- `pytest` 测试：验证基础行为。
- GitHub Actions：每次 push 或 PR 自动运行测试。
- Issue / PR 模板：方便后续维护和协作。

## 快速开始

```powershell
git clone https://github.com/lee0933788654-bit/hello-world.git
cd hello-world
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
python -m pip install -e ".[dev]"
```

运行命令行示例：

```powershell
hello-world Codex
```

运行测试：

```powershell
pytest
```

## 示例

```python
from hello_world import greet

print(greet("Open Source"))
```

输出：

```text
Hello, Open Source!
```

## 适合贡献的任务

- 增加更多入门示例，例如变量、循环、条件判断和文件读写。
- 改进中文 README 和英文 README 内容。
- 添加更多测试用例。
- 增加 beginner-friendly issue。
- 整理学习路线和常见问题。

## 项目路线图

- [x] 建立基础 Python 包结构。
- [x] 增加命令行入口和单元测试。
- [x] 增加贡献指南、行为准则和 GitHub 模板。
- [ ] 增加更多 beginner-friendly 示例。
- [ ] 增加中英文教程页面。
- [ ] 增加自动发布流程。

## 贡献

欢迎提交 Issue 或 Pull Request。开始前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

本项目使用 MIT License，详见 [LICENSE](LICENSE)。
