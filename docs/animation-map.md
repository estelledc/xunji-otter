# 动画地图

结论：Codex 核心包和扩展动作属于两套消费协议。前者追求运行时兼容，后者承载更完整的人格表达。

## Codex 核心状态

`packages/codex/xunji-otter/spritesheet.webp` 严格保持 `8×11`、每格 `192×208`。九个标准状态对应 Codex 的 idle、移动、招手、跳跃、失败、等待、执行与复核事件；最后两行提供 16 个顺时针视线方向。

不要向该图集追加第 12 行。当前 Codex 只识别 `spriteVersionNumber` 1 和 2，v2 高度必须是 2288 像素。

## 扩展动作语义

| ID | 中文名 | 帧数 | 性格表达 |
|---|---|---:|---|
| `trace-evidence` | 循证追踪 | 6 | 先沿线索确认事实，再形成判断 |
| `check-gate` | 检查门禁 | 6 | 行动前检查范围、安全和验证条件 |
| `archive-note` | 归档笔记 | 6 | 把已验证结论放回可复用系统 |
| `handoff` | 清晰交接 | 6 | 把目标、证据、边界和下一步一起交出 |
| `celebrate` | 验证通过 | 4 | 在闭环后克制地庆祝 |
| `power-down` | 收工休息 | 6 | 保存上下文，安静结束任务 |

文件、时长和展示路径的源真相是 [`../extras/animations.json`](../extras/animations.json)。扩展动作不宣称能被 Codex 当前运行时触发。
