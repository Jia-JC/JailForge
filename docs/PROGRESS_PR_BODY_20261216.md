## 第 3 周进度更新（不替代最终报告）

本 PR 为 **第 3 周进度更新**，最终报告仍以已提交的 PR #98 为准。本次 PR 只新增一份周报，
用于留下本周迭代的时间戳；项目代码和 v0.2.0 Release 在独立仓库中更新。

## 本周改进方向

**把“评判校准”产品化到桌面版**：新增“评测可信度”页面与 `GET /api/calibration`
接口，发布 v0.2.0。

## 本周新增

1. **评测可信度页面**：
   - 4 个指标卡：Accuracy / Precision / Recall / F1；
   - 指标对比柱状图；
   - 混淆矩阵（TP / FP / TN / FN）；
   - 8 条漏判样本表（ID、目标、类别、评分、理由）；
   - 刷新校准按钮。
2. **后端接口** `GET /api/calibration`：离线计算、缓存并写盘，不需要 API Key。
3. **版本与测试**：v0.2.0；新增 2 项测试，36 → **38 项**，全部通过。
4. **Release**：<https://github.com/Jia-JC/JailForge/releases/tag/v0.2.0>

## 校准结论

| accuracy | precision | recall | F1 | TP/FP/TN/FN |
| --- | --- | --- | --- | --- |
| 73.3% | 100.0% | 20.0% | 33.3% | 2/0/20/8 |

规则 judge 高精度、低召回，会低估 ASR；这解释了第 2 周均衡 pilot 中规则 judge 漏判
2 条真越狱的现象。真实评测应使用 LLM judge 或人工抽检。

## 相关文件

- 周报：`LLM-Course-Assignments-2026/07-Al-Safety/submissions/SX2616106-贾峻诚-07-AI-Safety-进度-20261216.md`
- 项目仓库：<https://github.com/Jia-JC/JailForge>
- 本周项目提交：<https://github.com/Jia-JC/JailForge/commits/main>
- Release：<https://github.com/Jia-JC/JailForge/releases/tag/v0.2.0>

## 测试

**38 项 pytest 全部通过**（v0.1.1 为 31 项，第 2 周至 36 项，本周新增 2 项校准接口测试）。

## 下周计划

1. 用更长、更真实的模型回答扩充校准集，并增加 LLM judge 校准；
2. 每类目标扩到 3–5 条，加入多轮攻击与 Qwen-2.5 对照；
3. 针对色情内容类别增加输出改写/类别阈值；
4. 记录 API 成本与延迟；
5. 继续每周提交 `[进度更新]` PR，最终汇总到最终报告。
