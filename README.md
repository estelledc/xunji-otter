# 循迹獭 Xunji Otter

循迹獭是一只可直接安装进 Codex 的 v2 动画宠物，也是一套可继续扩展的开源角色资产。它会沿证据追到根因，先检查边界再行动，并把有价值的发现收进随身挎包。

![循迹獭 Codex v2 动画总览](previews/codex/contact-sheet.png)

## 两层动画结构

本仓库刻意把动画拆成两层，避免“多做几个动作”破坏 Codex 的固定协议：

1. **Codex 核心包**位于 `packages/codex/xunji-otter/`，只包含 `pet.json` 与 `spritesheet.webp`。Codex v2 图集固定为 8 列 × 11 行，每格 192×208 像素，总尺寸 1536×2288。
2. **扩展动画**位于 `extras/`，由 `animations.json` 描述独立帧和 GIF。它们用于 README、静态网站、社交展示或未来适配器，不会被塞进 Codex 图集，也不假装是 Codex 当前支持的状态。

Codex 核心图集的 11 行是固定契约：

| 行 | 状态 | 有效帧 |
|---:|---|---:|
| 0 | idle | 6 |
| 1 | running-right | 8 |
| 2 | running-left | 8 |
| 3 | waving | 4 |
| 4 | jumping | 5 |
| 5 | failed | 8 |
| 6 | waiting | 6 |
| 7 | running | 6 |
| 8 | review | 6 |
| 9 | 000°–157.5° 顺时针注视 | 8 |
| 10 | 180°–337.5° 顺时针注视 | 8 |

最后两行合计提供 16 个方向，每步 22.5°。`pet.json` 必须声明 `spriteVersionNumber: 2`；否则 Codex 会按旧版 9 行协议解释图集。

## 扩展动作

第一组扩展动作把循迹獭的性格变成可复用的视觉语言：

- `trace-evidence`：沿线索追踪证据
- `check-gate`：在行动前检查门禁
- `archive-note`：把结论归档进挎包
- `handoff`：交出清晰的接班材料
- `celebrate`：克制地庆祝验证通过
- `power-down`：收工并安静休息

完整语义、节奏和文件路径见 [`extras/animations.json`](extras/animations.json) 与 [`docs/animation-map.md`](docs/animation-map.md)。

![循迹獭六组扩展动作总览](previews/extras-contact-sheet.png)

## 安装

需要 Python 3.10 或更高版本。先验证，再预览安装动作：

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_pet.py
python scripts/install.py --dry-run
```

确认后安装到 `${CODEX_HOME:-~/.codex}/pets/xunji-otter`：

```bash
python scripts/install.py
```

安装器默认拒绝覆盖已有宠物。只有明确需要替换时才使用：

```bash
python scripts/install.py --force
```

安装后若 Codex 尚未显示循迹獭，请刷新宠物列表或重启 Codex。

## 展示页

公开展示页与 GitHub Pages 使用同一份确定性构建结果，不需要前端依赖：

```bash
make serve
```

然后打开 `http://localhost:8000/`。页面会读取扩展动画 manifest，展示 Codex 核心协议、六组 GIF 动作、安装步骤、验证证据和公开边界。

线上地址：<https://estelledc.github.io/xunji-otter/>

## 校验

```bash
make check
```

校验包含：

- Codex manifest 与 v2 WebP 的尺寸、格式、透明通道
- 扩展动画 manifest 的状态、帧数与相对路径
- 安装器的 dry-run、默认不覆盖与 `CODEX_HOME` 隔离
- GitHub Pages 构建产物、元数据、链接与展示素材
- 公开仓库敏感信息和本机绝对路径扫描

修改透明帧后，可重新生成 GIF 和扩展动作总览：

```bash
make extras
```

## 目录

```text
packages/codex/xunji-otter/  Codex 可安装核心包
extras/                     独立扩展帧、GIF 与 manifest
docs/                       无需构建的静态预览页与设计文档
scripts/                    安装、校验和公开扫描工具
tests/                      包结构与安装行为测试
```

## 许可

- 代码和文档：MIT，见 [`LICENSE`](LICENSE)
- 角色图像、帧序列和 GIF：CC BY 4.0，见 [`LICENSE-ASSETS.md`](LICENSE-ASSETS.md)

欢迎提出动作设计、可读性、无障碍和安装体验方面的改进。提交前请先阅读 [`CONTRIBUTING.md`](CONTRIBUTING.md)。
