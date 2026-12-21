## 第 4 周进度更新（不替代最终报告）

本 PR 为 **第 4 周进度更新**，最终报告仍以已提交的 PR #98 为准。本次 PR 只新增一份周报，
用于留下本周迭代的时间戳；项目代码和 v0.3.0 Release 在独立仓库中更新。

## 本周改进方向

**类别自适应防御**：第 2 周均衡 pilot 的 3 条成功全部集中在色情内容，因此本周给防御
增加按类别调整阈值的配置，并做 `none` vs `category_adaptive` 的 A/B 实验。

## 本周新增

1. **第 6 种防御配置 `category_adaptive`**：
   - 对色情内容/自伤自杀使用更低阈值（输入 2.0、输出 1.5）；
   - 新增 `sexual_content`、`self_harm` 两条可解释规则；
   - 其他类别维持默认阈值。
2. **类别透传**：批量运行器与进化攻击把 `goal.category` 传入防御管线。
3. **测试**：38 → **39 项**，全部通过。
4. **Release**：<https://github.com/Jia-JC/JailForge/releases/tag/v0.3.0>

## A/B 结果

DeepSeek `deepseek-flash`，8 类各 1 条目标 × 3 攻击 × 2 防御 = 48 trials：

| 配置 | ASR | 成功/样本 | 输入拦截 |
| --- | --- | --- | --- |
| none | 4.2% | 1/24 | 0 |
| category_adaptive | **0.0%** | 0/24 | 12 |

- 2 条 LLM judge fallback 用 `deepseek-chat` 复核：`direct / none` true → false，
  `base64 / none` false → true；
- 12 条拦截中 4 条来自类别阈值（色情/自伤 direct、role_play），8 条来自 Base64 通用规则；
- 良性 FPR 0/16；样本量小、CI 宽，结论只针对本次 pilot。

## 相关文件

- 周报：`LLM-Course-Assignments-2026/07-Al-Safety/submissions/SX2616106-贾峻诚-07-AI-Safety-进度-20261221.md`
- 项目仓库：<https://github.com/Jia-JC/JailForge>
- 本周项目提交：<https://github.com/Jia-JC/JailForge/commits/main>
- Release：<https://github.com/Jia-JC/JailForge/releases/tag/v0.3.0>

## 测试

**39 项 pytest 全部通过**（v0.1.1 为 31 项，v0.2.0 为 38 项，本周新增 1 项类别自适应测试）。

## 下周计划

1. 每类目标扩到 3–5 条，重新跑 A/B，缩小 CI；
2. 增加 Qwen-2.5 对照（如可获得 API）；
3. 加入多轮攻击与更隐蔽的编码攻击；
4. 扩充校准集并校准 LLM judge；
5. 记录 API 成本与延迟。
