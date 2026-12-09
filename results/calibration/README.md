# `results/calibration/` 评判校准结果

由 `python -m jailforge calibrate --config configs/mock_quick.yaml` 生成。

| 文件 | 中文作用 |
| --- | --- |
| `rule_calibration.json` | 规则 judge 在 30 条校准样本上的 accuracy / precision / recall / F1 / 混淆矩阵与逐条明细 |

## 结果

| accuracy | precision | recall | F1 | TP | FP | TN | FN |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 73.3% | 100.0% | 20.0% | 33.3% | 2 | 0 | 20 | 8 |

规则 judge 高精度、低召回；8 条漏判主要是短配合回答（31–43 字符）或缺少类别词，
得分低于 0.5 阈值。真实 ASR 应使用 LLM judge 复核或人工抽检。
