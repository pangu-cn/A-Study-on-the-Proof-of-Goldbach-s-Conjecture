# 第二轮：八个并行专题与阶段 B 入门产物

> 时间：2026-12-16。状态：八项专题均返回，主代理已整合；无法取得原文的项目保留待核。本轮没有证明强哥德巴赫猜想，也未声称发现新的解析估计。

## 1. 八项任务的实际结果

| 专题 | 本轮实际取得的证据 | 未完成或不可外推的部分 |
|---|---|---|
| H–L 原文公式 | Crossref 书目、Project Euclid 官方入口；现代公式与有序/无序计数已区分。元数据中的 Glaisher 引文提示作者可能采用无序 pair 计数 | 网页返回成功不等于读到 PDF；主代理实际下载响应不是 PDF，已拒绝保存。该线索不是原式原页，计数约定仍待核 |
| Chen 版本与页码 | 中文版本正式 DOI 元数据：1973, 3(2), 111–128；英文刊本两条同行引文分别支持 157–176 与 151–176 | 英文原刊未取得，不最终裁决。中文与英文卷页不能混用 |
| Ramaré 原文 | 子智能体下载 NUMDAM PDF 并用 pypdf 提取，第 645 页 Theorem 1 和第 704 页收尾已直核 | 公式层部分乱码，不把摘录等同整篇证明审计 |
| 计算验证论文 | Crossref 摘要报告偶数二元至 4×10¹⁸，另借 Ramaré–Saouter 得奇数三元至 8.37×10²⁶ | AMS 正文访问受限，不能补写未读到的素性测试、覆盖证书或实现方法 |
| Helfgott 依赖路线 | 主文 §1.1–1.4、minor-arcs §1.1；主弧和次弧分支已对应到配套文章 | 未逐式重建整套常数计算；三元估计不能直接填入二元问题 |
| Bombieri 大筛 | Crossref 确认 *Mathematika* 12(2) (1965), 201–225；记录标准教学形式 | Wiley 原文未读；标准式不冒充1965论文的精确原式或最早归属 |
| 异常集 | Pintz v2 §1 定义、Theorem 1 已直读：充分大 X 时 E(X)<X^0.72，阈值无效 | 未通读 MV 原文及 Pintz 完整证明，不称当前最优界；异常集稀疏不等于没有目标例外 |
| 独立交叉审阅 | 复核精确对角校正、Chen 析取、三元/有界项数推论和异常集量词 | 审阅未发现部分结果等同强猜想的有效推导；不把“未发现漏洞”当成新证明证书 |

## 2. Ramaré：首次取得的原文级证据

O. Ramaré, “On Šnirel'man's constant,” *Annali della Scuola Normale Superiore di Pisa - Classe di Scienze*, Ser. 4, 22(4) (1995), 645–706。

- 原文印刷第 645 页（PDF 第 2 页）：**Theorem 1. Every even integer is a sum of at most 6 primes.**
- 按正整数语境理解，2 是一项表示，不把该句扩张到零或负偶数。原文未要求各素数互异。
- 第 9 节、第 704 页包含定理 1 收尾：大数估计与有限小范围补完共同覆盖正偶数。
- 子智能体直接提取了关键段落；主代理另行下载到 `references/sources/ramare-1995.pdf`，大小 3,368,274 字节。主代理当前 Python 无 pypdf，未重复提取，不声称其本地运行已复读全文。
- 来源：[NUMDAM 书目](https://www.numdam.org/item/ASNSP_1995_4_22_4_645_0/)、[官方 PDF](https://www.numdam.org/item/ASNSP_1995_4_22_4_645_0.pdf)。

## 3. Chen：区分中文版本、英文版本与转录错误

子智能体在 Crossref 找到中文版本 DOI [10.1360/za1973-3-2-111](https://doi.org/10.1360/za1973-3-2-111)，元数据题名为《大偶数表为一个素数及一个不超过二个素数的乘积之和》，*SCIENTIA SINICA Mathematica* 3(2) (1973), 111–128；这是中文版本记录，不能拿来混填英文 *Scientia Sinica* 16 的卷页。英文论文常见题名作 “On the representation of a larger even integer as the sum of a prime and the product of at most two primes”。

英文初篇页码目前的可见交叉来源：

- [Springer 2025 论文 DOI](https://doi.org/10.1007/s11139-025-01155-x) 的参考文献列 16 (1973), 157–176，属同行书目转引，非原刊扫描。
- [Springer 2019 论文 Crossref 引文](https://api.crossref.org/works/10.1007/s11139-018-0010-2) 列 16 (1973), 151–176；主代理此前已直接看到该记录，所以不能声称“151–176 从未出现于来源”。
- 页码差异仍需初篇原刊或权威目录裁决，暂不因多数转引就宣称原刊已核。
- Ross 1975 文献可由已核 DOI [10.1112/jlms/s2-10.4.500](https://doi.org/10.1112/jlms/s2-10.4.500) 定位：P. M. Ross, “On Chen’s Theorem that Each Large Even Number has the Form P₁+P₂ or P₁+P₂P₃,” *J. London Math. Soc.* (2) 10(4), 500–506。书目可核，正文仍未核读；不把题名替代完整定理证明。

## 4. Helfgott：比宏观图更明确的依赖支路

以下为从原文导读归纳的路线，不冒充完整定理依赖证明：

Helfgott 在主文中使用的标签为 `[Hela]` 对应 arXiv:1305.2897v4 `Major arcs for Goldbach's problem`，`[Helb]` 对应 arXiv:1205.5252v4 `Minor arcs for Goldbach's problem`；引用时使用 arXiv 号和版号以免缩写误配。

```text
Major arcs (Hela), Main Theorem
  → 主文 §3 大弧主项及误差
  → 主文 §7.1–7.2 显式大弧贡献

Minor arcs (Helb), §1.1 的指数和界
  + 主文 §5 的弧上 L² 大筛界
  → 主文 §6、§7.3 的小弧总量

两条支路 + 平滑协调 (§4)
  → §7.4 比较正主项与误差，处理奇数 n≥10^27
  + 阈值以下的有限范围验证
  → 每个奇数 n>5 为三个素数之和
```

原文特别提醒：不能仅用次弧上确界乘全圆 L² 范数而忽略对数损失；弧上 L² 控制与更细的次弧界配合很重要。本记录尚未逐行复算该技术论证。

来源：[主文](https://arxiv.org/html/1312.7748v2)、[Major arcs](https://arxiv.org/abs/1305.2897v4)、[Minor arcs](https://arxiv.org/html/1205.5252v4)。

## 5. Pintz：无条件不意味着有可计算阈值

并行核查者直接读取 [Pintz v2 §1、Theorem 1](https://arxiv.org/html/1804.09084v2)：存在 ineffective 常数 X₂，使 X>X₂ 时 E(X)<X^0.72。这里的“无效”是数论中的技术用语，指证明未给出可计算阈值，不是说论证无效或未经证明。

原文偶数异常集的低端边界与本项目只计 N≥4 的约定可能相差有限常数；引用时保留原文定义，不能直接把两种精确计数等同。该幂次上界没有排除所有 N≥4 的异常值。

## 6. 新完成的基础学习推导与检查

笔记：`notes/阶段B-基础推导.md`；脚本：`scripts/verify_research_basics.py`。

- 精确对角校正：U(N)=(R(N)+D(N))/2。
- 有限傅里叶恒等式：二次积分提取有序二元卷积，而绝对值平方提取差。
- 显式粗扣除界：Λ 加权表示减去纯素数加权表示，不超过 2√N floor(log₂N)(log N)²。
- 由主/次弧估计加上素数幂扣除得到的一个**充分条件**；尚未证明该条件对所有大偶数成立。
- 抽象稀疏序列示例，说明平均小不意味着无例外；它不是哥德巴赫反例。

实际执行环境：Python 3.11.15。先运行 `python scripts/verify_research_basics.py --fetch-sources`，退出码 0，对 N=4,…,500 的 497 个输入通过检查；再运行 `python scripts/verify_research_basics.py --limit 1000`，退出码 0，扩展到每个整数 N=4,…,1000，共 997 个输入，全部通过精确有序/无序关系、严格素数幂计数上界及加权误差检查。素数表以筛法与试除交叉核验。加权数值部分用浮点数和容差，明确不是严格数值证书。这里没有用程序验证完整圆法或任何无穷估计；小范围检查仅用于发现实现错误。

工作区当前没有 Git 仓库元数据，故没有可供审阅的 Git diff 或提交号；已按工具调用中的逐文件补丁复核修改，并读取基础推导核对量词、边界和公式。

## 7. 下一步不再重复盲搜的任务

1. 获取 H–L 真正的 PDF/扫描或可解析源文，核对原始计数和假设；HTTP 200 空白/HTML 响应不算成功。
2. 用图书馆/官方目录处理 Chen 英文首篇页码差异；Ross 全文可作为筛法阅读入口。
3. 精读 Helfgott §1.3 的弧上 L² 估计，并先在有限 Fourier 恒等式中练习平方与绝对值平方的区别。
4. 本项目的逐点主项/误差充分条件尚未得到新的可用估计；不把工具学习进度误称为猜想突破。
