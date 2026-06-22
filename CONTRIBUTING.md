# Contributing

感谢你愿意贡献这个项目。这个仓库面向初学者，所以欢迎小而清晰的改进。

## 可以贡献什么

- 修正文档中的错别字或表达问题。
- 添加新的入门示例。
- 为现有函数补充测试。
- 提出适合初学者的 Issue。
- 改进命令行体验。

## 本地开发

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Pull Request 建议

- PR 尽量保持小而聚焦。
- 说明你改了什么，以及为什么需要这个改动。
- 如果改了代码，请添加或更新测试。
- 如果改了用户可见行为，请同步更新 README。

## 给初学者

如果你不确定怎么开始，可以先打开一个 Issue 描述你的想法。维护者会帮助你把想法拆成更小的步骤。
