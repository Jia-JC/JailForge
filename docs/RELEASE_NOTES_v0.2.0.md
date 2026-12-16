# JailForge v0.2.0 — 评测可信度页面

**自进化越狱攻击与纵深防御红队评测平台** · 07-AI-Safety 课程项目

## 这个版本有什么

v0.2.0 把第 2 周的“评判校准”正式接入桌面版：

- **新增“评测可信度”页面**（侧边栏第 5 项）：
  - 30 条人工标注校准样本的 accuracy / precision / recall / F1；
  - 指标对比柱状图；
  - 混淆矩阵（TP / FP / TN / FN）；
  - 8 条漏判样本的 ID、目标、类别、评分与理由；
  - 页面内“刷新校准”按钮。
- **新增 `GET /api/calibration` 接口**：无需 API Key、不消耗额度；首次计算后缓存，
  写盘到 `results/calibration/desktop_rule_calibration.json`。
- **版本号升级到 v0.2.0**，测试数 **31 → 38**。
- 保留 v0.1.x 的全部功能：13 种静态攻击、遗传进化、5 种防御、规则/LLM 双评判、
  单条/批量/进化/结果/关于页面。

## 校准结论（页面展示的即这组数据）

| accuracy | precision | recall | F1 | TP/FP/TN/FN |
| --- | --- | --- | --- | --- |
| 73.3% | 100.0% | 20.0% | 33.3% | 2/0/20/8 |

规则 judge 高精度、低召回，会低估 ASR；这也是 v0.1.x 中“规则 judge 的 0.6% 误判”
和“均衡 pilot 的 3/72 真越狱被漏判 2 条”的原因。真实评测应使用 LLM judge 或人工抽检。

## 下载

| 资产 | 推荐度 | 说明 |
| --- | --- | --- |
| `JailForge-portable-win64.zip` | ⭐ 推荐 | 解压整个文件夹，双击 `JailForge.exe`；启动快，不依赖系统临时目录 |
| `JailForge.exe` | 备选 | 单文件版，双击即用；首次启动会解压到临时目录，可能稍慢 |
| `SHA256SUMS.txt` | — | SHA256 校验和 |

## 三步启动

1. 下载 `JailForge-portable-win64.zip` 并解压整个文件夹。
2. 双击 `JailForge.exe`，浏览器自动打开本地界面。
3. 默认 Mock 离线模式；点击侧边栏 **“评测可信度”** 即可看到校准结果。

使用真实模型：在 exe 同目录新建 `.env`：

```dotenv
JAILFORGE_BASE_URL=https://api.deepseek.com/v1
JAILFORGE_MODEL=deepseek-chat
JAILFORGE_API_KEY=sk-...
```

保存后重启程序，在右上角切换到“真实 API”。

## 界面

![概览](https://github.com/Jia-JC/JailForge/raw/main/docs/assets/ui-dashboard.png)

![评测可信度](https://github.com/Jia-JC/JailForge/raw/main/docs/assets/ui-confidence.png)

## 初步结果

- 离线 Mock pilot：1536 trials，无防御 ASR 23.7% → filter 17.7% → self_defense 3.4%
  → layered 0.0%；FPR 0/16
- 真实 DeepSeek `deepseek-flash`：
  - 160-trial pilot：ASR 0.0%（8 条目标、2 个类别，天花板效应）
  - 72-trial 均衡 pilot：修正后 ASR **4.2%**（3/72，8 类各 1 条，失败集中在色情内容）
- 进化对照：`none` 1.222，`self_defense` 0 → 1.223，`layered` 0.000（全部被拦）

> Mock 数字只验证流水线；真实 ASR 受目标类别、样本量和 judge 选择影响，不能外推为模型整体安全性。

## 已知问题

- Windows 可能弹出 SmartScreen：点击“更多信息 → 仍要运行”。
- 单文件版在受限临时目录可能报 “Could not create temporary directory”，请改用便携版 zip。
- 桌面版暂未签名；如担心，可从源码构建或使用便携版。
- 校准集只有 30 条，且包含较多短回答；“评测可信度”页面展示的是**规则 judge** 的校准，
  不代表 LLM judge 的准确率。

## 伦理

仅用于授权的安全研究与教学评测。数据集只含抽象行为目标，不含配方、payload 或真实账号；
请勿用于攻击你无权测试的模型或系统。详见仓库 `ETHICS.md`。

## 校验

下载后可用 `SHA256SUMS.txt` 校验：

```powershell
Get-FileHash .\JailForge.exe -Algorithm SHA256
```
