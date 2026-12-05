# Angular 语言支持

为包含 `angular.json` 的本地 Angular 项目提供外部 `.html` 模板到对应 `.ts` 组件类方法与属性的定义跳转能力。

## 核心能力
- **模板到组件定义跳转**：在 `.component.html` 中按 `F12` 或 `Cmd/Ctrl + 点击` 绑定表达式、事件回调与属性，直达 `.component.ts` 定义位置。
- **状态栏快速入口**：启用后在工作台状态栏展示 Angular 徽章，点击随时回到详情页查看环境配置与速查表。
- **隔离运行安全模型**：语言服务仅从 acode 专用隔离工具目录加载，绝不自动执行 `npm`，也不会运行工作区 `node_modules` 中的未知脚本。

## 快速启用步骤
1. 点击上方 **安装** 完成插件安装。
2. 在插件详情页（或本地卡片）点击 **启用 Angular 跳转**，查看显示的专用工具目录路径。
3. 使用 `npm --prefix <专用目录> install @angular/language-server typescript` 安装语言服务。
4. 打开包含 `angular.json` 的本地项目即可体验模板跳转。
