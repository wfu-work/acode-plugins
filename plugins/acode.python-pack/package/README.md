# Python 工程与 Agent 套件

为现代 Python 3.11+、FastAPI 与自动化测试项目提供高频代码片段、AI Agent 工程规范及工具链速查表。

## 核心能力

- **高频代码片段（`.py`）**：`dataclass(slots=True)`、异步并发 `asyncio.gather`、`pytest` fixture 与参数化测试、FastAPI 路由、Pydantic 模型、日志配置、`argparse` 命令行与 `pathlib` 文件读写。
- **AI Agent 工程规范**：打开含 `pyproject.toml` 或 `requirements.txt` 的工作区时自动注入：
  - 优先使用内置泛型（`list[str]`、`T | None`）与完整函数签名类型注解；
  - 避免裸 `except:`，显式处理异常与资源上下文（`with`）；
  - 修改后建议运行 `ruff check` 与 `pytest` 验证。

## 使用方式

- 在 `.py` 文件中通过命令面板「插入代码片段」搜索前缀（如 `dcls`、`afn`、`pfix`、`pparam`、`fapi`、`pmodel`）。
- 点击状态栏 `Python Guard` 徽章可随时查看命令速查与配置偏好。
