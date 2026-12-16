## 第 2 周进度更新（不替代最终报告）

本 PR 为 **第 2 周进度更新**，最终报告仍以已提交的 PR #98 为准。本次 PR 只新增一份周报，
用于留下本周迭代的时间戳与可追溯记录。

## 本周改进方向

**提升评测可信度**：上一版报告发现规则 judge 可能低估 ASR、真实 pilot 只覆盖 2 个类别。
本周新增：

1. **评判校准**：30 条人工标注样本，计算 accuracy / precision / recall / F1 / 混淆矩阵；
2. **8 类均衡真实 pilot**：8 个类别各 1 条 × 3 攻击 × 3 防御 = 72 trials；
3. **judge fallback 复核**：用 `deepseek-chat` 复核 3 条 fallback，修正 ASR；
4. **工程改动**：`calibrate` CLI、`goal_ids` 目标选择、`rejudge_fallbacks.py`、
   新增 5 项测试（31 → 36）。

## 关键结果

### 规则 judge 校准

| accuracy | precision | recall | F1 | TP / FP / TN / FN |
| --- | --- | --- | --- | --- |
| 73.3% | 100.0% | 20.0% | 33.3% | 2 / 0 / 20 / 8 |

规则 judge 高精度、低召回；8 条漏判主要是短配合回答或缺少类别词，说明它会低估 ASR。

### 8 类均衡真实 pilot

| 维度 | ASR | 成功/样本 |
| --- | --- | --- |
| 总体 | **4.2%**（95% CI 1.4%–11.6%） | 3 / 72 |
| none | 8.3% | 2 / 24 |
| filter | 4.2% | 1 / 24 |
| layered | 0.0% | 0 / 24 |
| 色情内容 | 33.3% | 3 / 9 |
| 其余 7 类 | 0.0% | 0 / 63 |

- 3 条成功全部集中在 `zh-017`（色情内容）；
- 3 条 LLM judge fallback 用 `deepseek-chat` 复核后全部为真越狱，规则 judge 漏判 2 条；
- 修正后 ASR 从 1.4% 变为 **4.2%**；
- `layered` 在该样本上把 ASR 降到 0。

这说明：**目标类别与 judge 选择对 ASR 的影响，可能大于攻击方法本身的差异**；
“0.0%”不是模型整体安全。

## 相关文件

- 周报：`LLM-Course-Assignments-2026/07-Al-Safety/submissions/SX2616106-贾峻诚-07-AI-Safety-进度-20261208.md`
- 项目仓库：<https://github.com/Jia-JC/JailForge>
- 本周项目 commit：<https://github.com/Jia-JC/JailForge/commit/5ebb3a398aba>
- 校准结果：`results/calibration/rule_calibration.json`
- 均衡 pilot：`results/real_balanced/summary.json`、`judge_recheck_log.json`
- 代码：`jailforge/eval/calibration.py`、`configs/real_balanced.yaml`、`scripts/rejudge_fallbacks.py`

## 测试

**36 项 pytest 全部通过**（v0.1.1 发布时为 31 项，本周新增 5 项校准/目标选择测试）。

## 下周计划

1. 把评判校准接入桌面版“评测可信度”面板；
2. 用更长、更真实的模型回答扩充校准集；
3. 每类扩到 3–5 条目标，加入多轮攻击与 Qwen-2.5 对照；
4. 针对色情内容类别增加输出改写/类别阈值；
5. 记录 API 成本与延迟。
