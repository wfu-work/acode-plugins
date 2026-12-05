# Go 工程与 Agent 套件

为 Go 1.22+ 项目打造的开箱即用工程套件，与 `acode.go`（`gopls` 语言支持）无缝互补：涵盖日常高频代码片段、`go.mod` 自动触发的 AI 智能体工程规范以及命令行速查表。

## 核心能力
- **10 个地道 Go 代码片段**：
  - `errw`（错误上下文 `%w` 包装）、`tdt`（表驱动单元测试）、`bench`（带分配统计的基准测试）
  - `httph`（HTTP JSON 处理器）、`mw`（耗时日志中间件）、`sjson`（JSON 结构体）、`iface`（小接口）
  - `ctxto`（超时 Context）、`egrp`（有界并发 `errgroup`）、`graceful`（信号优雅退出）
- **AI 智能体自动规范**：检测到工作区存在 `go.mod` 时，自动向 Claude / Codex / Gemini / Qwen / Copilot 注入错误处理、并发安全与 `go test -race` 验收准则。
- **工程配置与速查视图**：在插件页内可配置目标 Go 版本、静态分析工具，并随时查阅 `go test -race`、`benchmem`、`go mod tidy` 等常用命令。

## 启用方法
点击上方 **安装** 即刻生效；在任意 `.go` 文件中使用快捷键或命令面板即可展开代码片段，打开包含 `go.mod` 的项目即自动启用 AI 规范。
