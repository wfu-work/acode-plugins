# Python 完整开发套件

将原 `Python 语言支持` 与 `Python 工程与 Agent 套件` 整合为单一官方插件，覆盖静态类型跳转、高频 Python 3.11+ 片段与 AI 工程规范。

## 核心能力
- **语言服务（`Pyright` / `Basedpyright`）**：支持 `.py` / `.pyi` 定义跳转与悬停类型/Docstring 提示，优先从隔离工具目录加载 `pyright`，并安全回退至 `PATH` / `~/.local/bin` 中的 `basedpyright-langserver` 或 `pyright-langserver`。
- **9 个 Python 3.11+ 片段**：`dcls`、`afn`、`pfix`、`pparam`、`fapi`、`pmodel`、`logsetup`、`cli`、`readjson`。
- **AI 智能体规范**：检测到 `pyproject.toml` / `requirements.txt` 自动注入现代类型注解（`X | None`、`list[str]`）、UTF-8 文件读写及 Ruff / Pytest 验收准则。
- **配置与双速查表**：支持配置目标 Python 版本与环境管理工具（`uv`/`poetry`/`pip-venv`/`conda`）。

## 启用方法
1. 点击上方 **安装**，即可立即使用 Python 片段与 AI 规范。
2. 如需定义跳转与悬停提示，在详情页点击 **启用 Python 语言服务**，并确认已安装 `pyright` 或 `basedpyright`。
