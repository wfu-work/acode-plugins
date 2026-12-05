# Git 工程与忽略套件

将原 `Git 忽略模板` 与 `Git 工作流 & PR 规范套件` 整合为单一 Git 全流程官方插件，覆盖日常 `.gitignore` 管理、协作模板、AI 提交规范与高频急救命令。

## 核心能力
- **离线 `.gitignore` 模板库**：内置 Go、Node、Python、Java、Maven、Rust 与 macOS 忽略规则，支持预览后新建或安全追加，绝不覆盖已有条目。
- **4 个协作工程模板**：一键安全创建 `PULL_REQUEST_TEMPLATE.md`、`CHANGELOG.md`（Keep a Changelog）、`.gitattributes`（跨平台统一 LF 与二进制保护）与 `BUG_REPORT.md`。
- **全局 AI 提交与历史安全规范**：自动约束所有 AI 智能体采用 Conventional Commits，提交前检查 `git status`/`diff --stat` 防止密钥或调试代码误入，禁止未经确认的破坏性历史重写。
- **双速查视图**：内嵌「Git 高频操作与急救速查（`reflog` / `worktree` / `bisect` / `rebase -i`）」与「Conventional Commits 速查指南」。

## 启用方法
点击上方 **安装** 即可在插件详情页使用全部忽略模板、工程模板与速查表；AI 提交规范在启用状态下对所有 Git 仓库自动生效。
