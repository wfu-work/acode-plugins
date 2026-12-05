# Python 语言支持

基于 `Pyright` 或 `Basedpyright` 的轻量原生 Python 语言服务插件，支持 `.py` 源码与 `.pyi` 类型存根的快速跳转和悬停类型提示。

## 核心能力

- **精准定义跳转**：在 `.py` / `.pyi` 中按 `F12` 或 `Cmd/Ctrl + 点击` 跳转到类、方法、模块与类型存根定义。
- **静态类型悬停**：鼠标悬停显示函数签名、参数/返回值类型推断与 Docstring 文档。
- **零侵入只读分析**：自动定位 `pyproject.toml` / `pyrightconfig.json` / `requirements.txt` 根目录，不执行项目脚本。

## 准备步骤

1. 在插件详情页点击 **启用 Python 语言支持**，查看专用工具目录路径。
2. 安装语言服务（任选其一）：
   - 隔离安装：`npm --prefix <专用目录> install pyright`
   - 或全局安装：`pipx install basedpyright` / `uv tool install basedpyright` / `npm i -g pyright`
3. 打开本地 Python 项目即可体验。
