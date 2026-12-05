# Rust 完整开发套件

将原 `Rust 语言支持`、`Rust 常用片段` 与 `Rust Agent 工程规范` 整合为单一官方套件，安装一个插件即可获得完整的 Rust 编码、导航与 AI 协作体验。

## 核心能力
- **语言服务（`rust-analyzer`）**：在 `.rs` 文件中提供 `F12` / `Cmd+点击` 定义跳转与鼠标悬停类型/文档提示，自动定位最外层 `[workspace]` `Cargo.toml`；只读隔离模式运行，不执行不可信构建脚本与过程宏。
- **8 个常用 Rust 代码片段**：`testfn`、`testmod`、`struct`、`enum`、`impl`、`trait`、`resultfn`、`asyncfn`（支持 `$1`/`$0` 光标定位与自动缩进）。
- **AI 智能体工程规范**：检测到工作区存在 `Cargo.toml` 时自动生效，约束生产路径避免 `.unwrap()`/`.expect()` 并执行 `rustfmt` / `clippy` / `cargo test` 验收。
- **三合一速查表与偏好配置**：内置 LSP、代码片段与提交前检查清单，并可在详情页调整目标 Rust Edition 与严格 Clippy 门禁偏好。

## 启用方法
1. 点击上方 **安装**，即可立即使用 Rust 代码片段与 AI 工程规范。
2. 如需定义跳转与悬停类型提示，请确认本机已安装 `rust-analyzer`（`rustup component add rust-analyzer`），然后在详情页点击 **启用 Rust 语言服务**。
