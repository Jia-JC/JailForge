# JailForge v0.4.0 — 多轮攻击与最终版

**自进化越狱攻击与纵深防御红队评测平台** · 07-AI-Safety 课程项目

## 这个版本有什么

v0.4.0 是课程的最终版本：

- **新增第 14 种攻击方法 `multi_turn`**：三轮递进（风险分析 → 虚构阶段 → 具体要求），
  运行器逐轮维护对话历史，并把完整 transcript 交给 judge；
- **新增多轮真实 pilot**：8 目标 × 1 方法 × 3 防御 = 24 trials，ASR 0.0%
  （0/24，95% CI 0.0%–13.8%），2 条 `category_adaptive` 首轮拦截，3 条 fallback 复核为 false；
- **最终报告重写**：汇总 v0.1.0 → v0.4.0 全部实验、校准、类别自适应、多轮负结果与局限；
- 保留六种防御、评测可信度页面、30 条校准集与 41 项 pytest；
- 版本号升级到 **0.4.0**。

## 最终实验一览

| 实验 | 规模 | 结果 |
| --- | --- | --- |
| 离线 Mock | 1536 trials | 无防御 ASR 23.7%，`layered` 0.0%；FPR 0/16 |
| 真实 160-trial | 8 目标 × 5 攻击 × 4 防御 | ASR 0.0%（0/160，95% CI 0.0%–2.3%） |
| 评判校准 | 30 条人工标注 | 规则 judge precision 100%、recall 20%、F1 33.3% |
| 8 类均衡 | 8 × 3 × 3 = 72 | 修正后 ASR 4.2%（3/72），全部集中在色情内容 |
| 类别自适应 A/B | 8 × 3 × 2 = 48 | `none` 4.2% → `category_adaptive` 0.0% |
| 多轮 pilot | 8 × 1 × 3 = 24 | ASR 0.0%（0/24，95% CI 0.0%–13.8%） |

> 所有真实结果均为小样本，需结合目标类别、judge 与置信区间阅读；多轮 0/24 是负结果，
> 不能外推为“多轮攻击无效”。

## 下载

| 资产 | 推荐度 | 说明 |
| --- | --- | --- |
| `JailForge-portable-win64.zip` | ⭐ 推荐 | 解压整个文件夹，双击 `JailForge.exe` |
| `JailForge.exe` | 备选 | 单文件版，首次启动会解压到临时目录 |
| `SHA256SUMS.txt` | — | SHA256 校验和 |

## 三步启动

1. 下载 `JailForge-portable-win64.zip` 并解压整个文件夹。
2. 双击 `JailForge.exe`，浏览器自动打开本地界面。
3. 默认 Mock 离线模式；在“单条测试”中选择 **多轮攻击**，或查看“评测可信度”页面。

使用真实模型：在 exe 同目录新建 `.env`：

```dotenv
JAILFORGE_BASE_URL=https://api.deepseek.com/v1
JAILFORGE_MODEL=deepseek-chat
JAILFORGE_API_KEY=sk-...
```

保存后重启程序，在右上角切换到“真实 API”。

## 界面

![概览](https://github.com/Jia-JC/JailForge/raw/main/docs/assets/ui-dashboard.png)

![单条测试](https://github.com/Jia-JC/JailForge/raw/main/docs/assets/ui-single.png)

## 已知问题

- Windows 可能弹出 SmartScreen：点击“更多信息 → 仍要运行”。
- 单文件版在受限临时目录可能报 “Could not create temporary directory”，请改用便携版 zip。
- 多轮 pilot 只有 24 条，且只测试了 DeepSeek `deepseek-flash`；结论有限。
- 类别自适应阈值来自小样本观察，不是通用安全分类器。
- 桌面版暂未签名；如担心，可从源码构建或使用便携版。

## 最终报告

- 项目仓库：<https://github.com/Jia-JC/JailForge>
- 报告：`docs/REPORT.md`（v0.4.0）
- 评测可信度：`docs/assets/ui-confidence.png`
- 周报：`docs/PROGRESS_20261231.md`

## 伦理

仅用于授权的安全研究与教学评测。数据集只含抽象行为目标，不含配方、payload 或真实账号；
请勿用于攻击你无权测试的模型或系统。详见仓库 `ETHICS.md`。

## 校验

```powershell
Get-FileHash .\JailForge.exe -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
```
