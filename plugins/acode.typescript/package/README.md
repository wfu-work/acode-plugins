# TypeScript / React 完整套件

将原 `TypeScript / JS 语言支持` 与 `TypeScript / React 开发套件` 整合为单一官方插件，覆盖语言服务、高频代码片段与 AI 工程规范。

## 核心能力
- **语言服务（`typescript-language-server`）**：支持 `.ts` / `.tsx` / `.mts` / `.cts` / `.js` / `.jsx` / `.mjs` / `.cjs` 的定义跳转、类型声明定位与鼠标悬停签名提示；支持隔离工具目录或全局安全 PATH 发现，关闭自动类型抓取。
- **10 个 TS / React 片段**：`rfc`、`ust`、`uef`、`umemo`、`hook`、`fetchjson`、`union`、`zschema`、`vtest`、`narrow`。
- **AI 智能体规范**：检测到 `tsconfig.json` / `package.json` 自动注入严格类型约束（避免 `any`、使用类型守卫与 `tsc --noEmit`）及 React Hooks 清理规范。
- **配置与双速查表**：支持配置偏好包管理器与严格模式，内置 LSP 与类型工具速查。

## 启用方法
1. 点击上方 **安装**，即可立即使用 TS / TSX 代码片段与 AI 规范。
2. 如需定义跳转与悬停提示，在详情页点击 **启用 TypeScript 语言服务**，并按页面提示在隔离目录或全局安装 `typescript-language-server` 与 `typescript`。
