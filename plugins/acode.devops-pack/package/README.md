# Docker & CI/CD 工程套件

面向容器化部署与 GitHub Actions 自动化流水线的模板与片段集合，覆盖 Node.js、Go、Python、Rust 多阶段镜像与缓存优化 CI 配置。

## 内置能力

- **一键文件模板**：
  - `Dockerfile`（Node.js 22 多阶段构建，非 root 用户运行）
  - `docker-compose.yml`（含健康检查、重启策略与卷挂载）
  - `.dockerignore`（安全追加敏感文件与缓存排除规则）
  - `ci.yml`（GitHub Actions 并发取消、依赖缓存与 lint/test 流水线，生成后可移至 `.github/workflows/ci.yml`）
- **高频片段（`dockerfile` / `yaml`）**：多阶段 Go/Python/Node 镜像、健康探针 `HEALTHCHECK`、GitHub Actions 矩阵构建、Rust Cargo 缓存与 Tag 发布流程。

## 安全说明

- 纯声明式数据插件，不执行任何 Docker 或外部命令。
- 模板采用 `create_only` 或 `append` 模式，不覆盖项目已有配置。
