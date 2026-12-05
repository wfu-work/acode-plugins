# TypeScript / JS 语言支持

面向 TypeScript（`.ts` / `.tsx` / `.mts` / `.cts`）与 JavaScript（`.js` / `.jsx` / `.mjs` / `.cjs`）项目的原生 LSP 导航插件。

## 核心能力

- **跨文件定义与类型声明跳转**：按 `F12` 或 `Cmd/Ctrl + 点击` 跳转到组件、函数、接口及 `.d.ts` 类型声明。
- **悬停类型推断与 JSDoc**：鼠标悬停即时显示推导出的 TypeScript 类型与注释。
- **安全隔离工具链**：优先从 acode 专用隔离工具目录加载，也兼容本机 PATH 全局安装的 `typescript-language-server`，绝不执行工作区 `node_modules` 中的未知脚本。

## 准备步骤

1. 在插件详情页点击 **启用 TypeScript 语言支持**，查看专用工具目录路径。
2. 安装语言服务（二选一）：
   - 隔离安装：`npm --prefix <专用目录> install typescript-language-server typescript`
   - 或全局安装：`npm i -g typescript-language-server typescript`
3. 打开本地 TS / JS 项目即可体验。
