# python-template

团队级“零安装” Python 项目模板（基于 [`uv`](https://docs.astral.sh/uv/) + [`Copier`](https://copier.readthedocs.io/)），兼顾 **LLM / Agent 应用** 与 **PyTorch 深度学习训练**，100% 兼容 **Windows / macOS / Linux**。

## 前置要求

团队成员只需安装：

- `git`
- `uv`（安装指南：https://docs.astral.sh/uv/getting-started/installation/）

无需全局安装 `copier`，也无需区分 `.sh` / `.ps1` 脚本。

## 1. 创建新项目

### 交互式创建（推荐）

```bash
# 从 GitHub 仓库拉取
uvx copier copy --trust gh:<your-org>/python-template my-app

# 从公司内网 GitLab / 私有 SSH 仓库拉取
uvx copier copy --trust git+ssh://git@gitlab.company.com/<your-group>/python-template.git my-app

# 本地测试未发布的模板目录
uvx copier copy --trust ./python-template my-app
```

### 非交互一键创建（适合文档或 CI）

`project_name` 与 `package_name` 会自动根据目标目录名规范化为全小写（即使目录名包含大写、驼峰、短横线 `-` 或下划线 `_`，也会自动转换：`project_name` 使用 `-` 分隔，`package_name` 使用 `_` 分隔，例如 `MyApp` / `My_App` / `My-App` -> `my-app` / `my_app`），无需重复传参：

```bash
uvx copier copy --trust --defaults \
  -d profile=llm \
  gh:<your-org>/python-template rag-service
```

### 可选：配置团队快捷命令（免记模板地址）

```bash
# macOS / Linux (~/.zshrc 或 ~/.bashrc)
new-app() { uvx copier copy --trust gh:<your-org>/python-template "$1"; }
# 用法: new-app my-app
```

```powershell
# Windows (PowerShell $PROFILE)
function new-app($name) { uvx copier copy --trust gh:<your-org>/python-template $name }
# 用法: new-app my-app
```

可选 `profile`：
- `base`（默认）：`pydantic-settings` + `pyyaml` + `pytest` / `pytest-asyncio` / `ruff` / `pyright` / `ipykernel` / `pre-commit`
- `dl`：`base` + `torch` + `numpy` + `tensorboard`（可选开启 Linux/Windows CUDA 12.4 源）
- `llm`：`base` + `httpx` + `openai` + `tenacity`
- `full`：`dl` + `llm`

## 2. 老项目同步模板更新

当模板仓库升级了 Ruff 规则、VS Code 配置或 `.pre-commit-config.yaml` 并发布新 Tag 后，在已有项目根目录执行：

```bash
uvx copier update --trust
```

Copier 会依据 `.copier-answers.yml` 执行三方合并，仅同步模板变更，不会覆盖业务代码。

## 3. 模板维护与发布（给模板管理员）

Copier 默认拉取最新 SemVer Git Tag，更新模板后请打版本标签发布：

```bash
git add .
git commit -m "feat: update template configs"
git tag v1.0.0
git push origin main --tags
```

如需临时测试未打 Tag 的 `main` 分支：

```bash
uvx copier copy --trust --vcs-ref main gh:<your-org>/python-template my-test-app
```
