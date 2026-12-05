# Git 工作流 & PR 规范套件

跨语言通用的 Git 工程协作插件，将提交规范、常用协作模板与高频急救命令直接集成到 acode 工作台中。

## 核心能力
- **4 个即用工程模板**：
  - `PULL_REQUEST_TEMPLATE.md`（结构化 PR 描述与自查清单）
  - `CHANGELOG.md`（Keep a Changelog + SemVer 初始日志）
  - `.gitattributes`（跨平台统一 LF 与二进制保护规则，安全追加模式）
  - `BUG_REPORT.md`（标准化缺陷复现报告模板）
- **全局 AI 提交与安全规范**：启用后自动约束所有 AI 智能体采用 Conventional Commits、提交前核查敏感文件与 `diff --stat`，并禁止未经确认的破坏性历史重写。
- **双速查视图**：内置「Git 高频操作与急救速查（`reflog` / `worktree` / `bisect` / `rebase -i`）」与「Conventional Commits 速查指南」。

## 启用方法
安装后在插件详情页即可一键生成任意模板文件，或随时打开速查表；AI 规范在启用状态下对所有 Git 仓库自动生效。
