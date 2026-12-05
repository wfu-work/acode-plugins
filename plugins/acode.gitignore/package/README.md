# Git 忽略模板

完全离线的 `.gitignore` 规则模板库，内置 7 套常用开发生态模板，源自 GitHub 官方 `gitignore` 仓库（CC0-1.0 公共领域许可）。

## 内置模板
- **Go**（编译产物、测试二进制、工作区临时文件）
- **Node**（`node_modules/`、打包产物、环境变量与缓存）
- **Python**（`__pycache__/`、虚拟环境、打包与测试缓存）
- **Java**（`.class`、`.jar`、日志与调试转储）
- **Maven**（`target/`、构建标记与依赖报告）
- **Rust**（`target/`、`Cargo.rs.bk` 等）
- **macOS**（`.DS_Store`、AppleDouble `._*` 与 Spotlight 索引）

## 使用方法
1. 安装后即自动生效。
2. 打开命令面板（`Cmd+Shift+P` / `Ctrl+Shift+P`）或点击「源代码管理 → …」菜单，执行 **Git：添加 .gitignore 模板**。
3. 多选需要的模板，预览合并差异后确认写入，**仅追加缺失规则，绝不覆盖你已有的 `.gitignore` 内容**。
