# TypeScript / React 开发套件

面向现代 TypeScript、React 与全栈前端工作区的一体化效率插件，整合高频代码片段、AI Agent 严格类型规范与速查表。

## 核心能力

- **TypeScript 片段（`.ts`）**：类型安全 `fetch` 封装、判别联合类型、Zod Schema 校验、Vitest 单元测试与工具类型定义。
- **React 片段（`.tsx`）**：函数组件与 Props 接口、`useState`、带清理函数的 `useEffect`、`useMemo` 与自定义 Hook。
- **AI Agent 工程规范**：打开含 `package.json` 或 `tsconfig.json` 的工作区时自动注入：
  - 禁止滥用 `any` 与不安全类型断言，优先 `unknown` + 类型收窄；
  - 规范 React Hooks 依赖、状态不可变更新与副作用清理；
  - 修改后建议执行 `tsc --noEmit` 与测试验证。

## 使用方式

- 在 `.ts` 或 `.tsx` 文件中打开命令面板执行「插入代码片段」，按前缀（如 `rfc`、`ust`、`uef`、`hook`、`fetchjson`）快速插入。
- 点击底部状态栏 `TS / React` 徽章可随时返回本详情页查阅速查表与配置项。
