# 贡献指南

感谢你帮助循迹獭变得更清晰、更可靠。优先接受可验证的小改动：修复安装兼容性、改善动作可读性、补充无障碍体验，或完善可复现的校验。

## 开始前

1. 先搜索现有 issue，避免重复工作。
2. 涉及新动作或视觉重制时，先用 issue 说明动作语义、帧数和使用场景。
3. Fork 仓库并从最新主分支创建短生命周期分支。
4. 不要提交凭证、本机绝对路径、私有链接、生成提示词或来源不明的素材。

## 本地开发

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
make check
```

Windows PowerShell 可用 `.venv\Scripts\Activate.ps1` 激活环境。

## 改动规则

- Codex 核心图集必须保持 v2 的 8×11、1536×2288、RGBA WebP 契约。
- 扩展动作必须放在 `extras/`，并同步更新 `extras/animations.json` 和 `docs/animation-map.md`。
- 每个扩展状态的 `frameCount` 必须等于 `frames` 数组长度；路径必须相对 manifest，且不得离开 `extras/`。
- 修改视觉资产时，在 `docs/asset-provenance.md` 记录生成或重制方式，不提交第三方未授权素材。
- 代码与文档应保持可移植，不依赖个人目录或特定机器配置。

## 提交 Pull Request

PR 描述请包含：

- 改了什么，以及为什么；
- 运行过的验证命令和结果；
- 视觉改动的前后对比；
- 尚未覆盖的风险或平台。

不要把格式整理、动画重制和安装器改造混进同一个 PR。维护者可能要求拆分，以便独立审查和回滚。
