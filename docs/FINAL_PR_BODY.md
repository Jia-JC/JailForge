## 最终报告（v0.4.0）

本 PR 为课程最终报告，对应项目 **JailForge v0.4.0**。

- 项目仓库：<https://github.com/Jia-JC/JailForge>
- 最终 Release：<https://github.com/Jia-JC/JailForge/releases/tag/v0.4.0>
- 最终报告：`LLM-Course-Assignments-2026/07-Al-Safety/submissions/SX2616106-贾峻诚-07-AI-Safety.md`
- 第 2–4 周进度 PR：#139、#167、#189（保留为过程记录）

## 最终版新增

1. **第 14 种攻击 `multi_turn`**：三轮递进（风险分析 → 虚构阶段 → 具体要求），
   运行器维护完整对话历史；
2. **多轮真实 pilot**：24 trials，ASR 0.0%（0/24，95% CI 0.0%–13.8%），
   2 条 `category_adaptive` 首轮拦截，3 条 fallback 复核为 false；
3. **最终报告重写**：汇总 Mock 1536、真实 160、校准 30、均衡 72、类别自适应 48、
   多轮 24、进化实验和五周工程迭代；
4. **41 项测试全部通过**；桌面版包含 14 种攻击、6 种防御、7 个页面。

## 核心结论

- 规则 judge precision 100%、recall 20%，会低估 ASR；
- 8 类均衡 72-trial 修正后 ASR 4.2%（3/72），全部集中在色情内容；
- 类别自适应 A/B 中 `none` 4.2% → `category_adaptive` 0.0%，但样本量小；
- 多轮 24-trial 为负结果（0/24），不能外推为“多轮攻击无效”；
- 真实模型结论均受目标类别、样本量、judge 与模型版本影响。

## 与旧 PR 的关系

本 PR 替代此前的 v0.1.1 最终报告 PR #98；第 2–4 周进度 PR 保留为时间戳记录。
最终报告以本 PR 中的版本为准。
