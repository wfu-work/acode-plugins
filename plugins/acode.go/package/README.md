# Go 完整开发套件

将原 `Go 语言支持` 与 `Go 工程与 Agent 套件` 整合为单一官方套件，安装一个插件即可同时获得 `gopls` 全功能导航编辑、高频 Go 片段与 AI 工程规范。

## 核心能力
- **语言服务（`gopls`）**：支持定义/实现跳转、查找引用、悬停查看签名与 GoDoc、手动格式化文档与整理导入。
- **10 个地道 Go 1.22+ 片段**：`errw`、`tdt`、`httph`、`mw`、`ctxto`、`egrp`、`sjson`、`iface`、`bench`、`graceful`。
- **AI 智能体工程规范**：检测到工作区存在 `go.mod` 时自动注入显式 `%w` 错误包装、小接口设计、`context.Context` 生命周期与 `go test -race` 验收准则。
- **配置与双速查视图**：支持设定目标 Go 工具链与静态分析工具偏好，并随时查阅 LSP 命令与工程命令。

## 启用方法
1. 点击上方 **安装**，即可立即使用 Go 片段与 AI 规范。
2. 如需语言导航与格式化，请确认本机已安装 `go` 与 `gopls`（`go install golang.org/x/tools/gopls@latest`），然后在详情页点击 **启用 Go 语言服务**。
