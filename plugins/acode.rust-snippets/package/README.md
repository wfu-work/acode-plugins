# Rust 常用片段

内置 8 个常用 Rust 代码模板，支持 `$1`/`$0` 多光标占位符与多行自动缩进对齐，插入后一次撤销即可完整回退。

## 包含片段一览
- `testfn` — 单元测试函数（`#[test] fn ...()`）
- `testmod` — `#[cfg(test)] mod tests` 测试模块骨架
- `structd` — 带常用 `#[derive(Debug, Clone)]` 的结构体定义
- `implb` — `impl` 方法实现块
- `enumd` — 带派生的枚举类型模板
- `resultfn` — 返回 `anyhow::Result<T>` 的错误处理函数
- `matchopt` — `Option` 匹配分支模板
- `matchres` — `Result` 匹配分支模板

## 使用方法
1. 安装后即自动生效（无需额外开启）。
2. 在任意 `.rs` 文件中按 `Cmd+Shift+P` / `Ctrl+Shift+P`（或 `F1`），运行 **插入代码片段**。
3. 输入短名（如 `testfn`、`resultfn`）回车插入，自动选中首个占位符以便直接改名。
