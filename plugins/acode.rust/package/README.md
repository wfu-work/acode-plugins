# Rust 语言支持

为包含 `Cargo.toml` 的本地 Rust 项目与多成员 Cargo Workspace 提供原生定义跳转与悬停类型提示。

## 核心能力

- **跨模块与依赖定义跳转**：在 `.rs` 文件中按 `F12` 或 `Cmd/Ctrl + 点击` 符号，直达函数、结构体、Trait、Impl 与本地依赖定义。
- **悬停签名与文档**：鼠标悬停即可查看推断类型、泛型签名与 Rustdoc 说明。
- **安全只读分析**：默认关闭不受信项目的 `build.rs` 与宏脚本执行，仅读取源码与本地已缓存依赖。

## 准备步骤

1. 在终端安装本机 `rust-analyzer`：`rustup component add rust-analyzer`（或通过 Homebrew 安装）。
2. 在插件详情页或本地插件卡片点击 **启用 Rust 语言支持**。
3. 打开包含 `Cargo.toml` 的本地 Rust 项目即可体验。
