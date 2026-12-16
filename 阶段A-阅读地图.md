# 阶段 A：文献阅读地图与结果差距

> 状态：八项并行核查已收集并整合；阶段 A 的原文精读/公式直核仍有待完成项。  
> 建立日期：2026-12-16。所有文献事实和公式应以原文或可靠书目最终核验；本文件把已有定理、计算证据、预测和待核对事项分开。

## 1. 统一问题与记号

强（二元）哥德巴赫猜想：每个偶整数 $N\ge4$ 都有素数 $p,q$ 使 $N=p+q$，允许 $p=q$。设
\[
R_2(N)=\#\{(p,q):p,q\text{ 为素数},\ p+q=N\},
\]
其中计有序对。三元（弱）哥德巴赫猜想是每个奇整数 $n>5$ 可写成三个素数之和。注意两种命题的目标整数奇偶性、素数项数及结论强度都不同。

## 2. 阶段 A 的阅读路径

| 顺序 | 文献主题 | 阅读重点 | 需要留下的笔记 |
|---|---|---|---|
| 1 | Hardy–Littlewood，二元素数和预测 | 奇异级数的局部因子；表示数归一化；哪些是条件推导、哪些是预测 | 原文页码、按有序/无序计数的准确常数、预测前提 |
| 2 | Chen 定理及可靠讲义/原文 | 充分大的偶数表示成素数与 P₂ 数之和；P₂ 的定义和筛法论证终点 | 精确陈述、充分大阈值是否有效、为何第二项未保证为素数 |
| 3 | Helfgott，三元 Goldbach 完整证明 | 配套 arXiv 论文、圆法分弧、显式估计、有限小范围处理 | 主定理、证明依赖图及其适用对象；不能直接推出二元结论的原因 |
| 4 | Estermann、Chudakov、van der Corput 等 | “几乎所有”的量词和异常集合/密度定义 | 原始结果及可核实的误差项；为何零密度例外仍可能无限 |
| 5 | Ramaré，Šnirel'man 常数 | 偶数至多六个素数的表示结论 | 准确项数、边界、小数例子与后续至多四项推论 |
| 6 | Oliveira e Silva–Herzog–Pardi，2014 | 计算界、筛分段、测试/完备性核验 | 精确有限范围、程序证明/验证方法与有限计算的逻辑边界 |
| 7 | 配套工具与证明审查 | 圆法、筛法、素数分布、奇偶障碍、平均到逐点 | 每个工具的输入假设、能得结论、误差与失效模式 |

## 3. 已知结果及其逻辑差距（阶段 A 核心产物）

| 结果 | 当前分类 | 可得结论 | 不能推出强猜想的原因 |
|---|---|---|---|
| 对所有偶数 $N\le4\times10^{18}$ 的计算验证 | 有限计算 | 该有限区间内每个偶数均有素数表示 | 不覆盖更大的偶数；需把程序的完整覆盖证明与无限命题区分 |
| Helfgott 三元 Goldbach | 定理 | 每个奇数 $n\ge7$ 是三个素数之和 | 项数为三且对象为奇数。对偶数可推出至多四个素数之和，不是两个 |
| Chen 定理 | 定理（近似二元表示） | 每个充分大的偶数是素数与 $P_2$ 数之和；$P_2$ 表示素数因子按重数计不超过两个的数（素数或半素数） | 未保证第二加数为素数；不能推出二元 Goldbach |
| 几乎所有偶数二元表示 | 渐近密度结论 | 例外偶数的比例趋于零 | 零密度的例外集合仍可能非空甚至无限，不能得到全称量词 |
| Ramaré 至多六素数；结合三元定理可至多四素数 | 定理 | 偶数可用有限个素数加法表示 | 项数上界不等于恰好两项 |
| Hardy–Littlewood 表示数公式 | 预测/启发式 | 提供表示数主项与局部密度因子预测 | 未证公式不能当定理；正的预测主项不等于实际 $R_2(N)>0$ |

**三元定理推出至多四项的直接推导**：[定理推论] 若 $N\ge10$ 为偶数，则 $N-3\ge7$ 为奇数。由三元定理，$N-3=p_1+p_2+p_3$，故 $N=3+p_1+p_2+p_3$，是四个素数之和。小偶数 $4=2+2$、$6=3+3$、$8=3+5$ 可直接处理。该推导并未减少成两个素数。

**蕴含方向也需写清**：[定理推论] 强猜想会推出弱猜想：奇数 $n\ge9$ 时，$n-3\ge6$ 是偶数，若强猜想成立，则 $n-3=p+q$，从而 $n=3+p+q$；$n=7$ 有 $7=2+2+3$。这个构造只给出强猜想推出弱猜想的方向；弱定理本身不保证三项中出现任意指定素数，不能据上述构造反向推出强猜想。此处不声称已证明两命题之间的形式逻辑独立性。

## 4. 证明路线地图（阅读导航，不是证明）

1. **圆法/指数和**：目标通常关联素数加法卷积；关键挑战是得到足以逐个偶数保证表示数为正的显式主项下界。平均估计或对几乎所有整数成立不够。
2. **筛法**：可控制素数或少素因子集合；Chen 型结果表明可逼近“两个素数”。从 P₂ 提升为素数需额外信息，不能把“至多两个素因子”改写成“素数”。
3. **局部因子与奇异级数**：局部可表示性、奇异级数正性是重要诊断，但不是全局素数存在性的证明。
4. **计算验证**：适合发现模式、检验有限范围或审计小例子；不能替代覆盖无穷多个整数的论证。

## 5. 由并行核查整理的分析工具路线

1. **圆法先导读**：Helfgott 主文 §1.2–1.4 可作现代导读；§1.4 含依赖图，§1.3 介绍主弧/次弧和大筛。关注素数加权卷积/傅里叶积分、奇异级数和误差竞争；再回到 Hardy–Littlewood 原文核对历史公式。Helfgott 的三篇文章是互补证明材料。
2. **大筛与指数和**：学习 Bombieri 大筛与 Helfgott 的素数大筛/指数和应用；平均模数控制不是对每个模数都同强的逐点估计。来源入口：Bombieri, “On the large sieve,” DOI <https://doi.org/10.1112/s0025579300005313>；Helfgott 主文 <https://arxiv.org/html/1312.7748v2>。
3. **筛法及奇偶障碍**：筛法可控制稀疏集合中的素数或几乎素数，但不能不加额外信息把 $p+P_2$ 升级成 $p+p'$。Chen 的结果是对每个充分大偶数提供“素数加素数 / 素数加两个素数乘积”的析取形式（准确的 P₂ 版本见下方书目卡）；不能从析取结果断言素数分支总成立。
4. **平均到逐点**：Goldbach 表示数的逐点正下界需要让误差在每个偶数上都小于正的奇异级数主项。密度一结论或异常集 $o(X)$、甚至某个次线性幂次上界，仍允许稀疏例外。参考入口：Montgomery–Vaughan, “The exceptional set in Goldbach’s problem,” DOI <https://doi.org/10.4064/aa-27-1-353-370>；Pintz, arXiv:1804.09084（本轮仅核阅摘要）<https://arxiv.org/abs/1804.09084>。

## 6. 书目卡片（本轮八项并行核查汇总）

### 卡片 A — Hardy–Littlewood（二元表示数预测）

- **来源**：G. H. Hardy & J. E. Littlewood, “Some problems of ‘Partitio numerorum’; III: On the expression of a number as a sum of primes,” *Acta Mathematica* 44 (1923), 1–70, DOI <https://doi.org/10.1007/BF02403921>。
- **常用预测**：有序数对 $R_2(N)$ 的预测主项为 $2C_2\prod_{\ell\mid N,\,\ell>2}(\ell-1)/(\ell-2)\int_2^N dt/(\log t)^2$；$C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})$。无序数对的渐近主项为有序主项的一半；精确计数时，若 $N=2p$ 且 $p$ 为素数，还须处理唯一可能的对角表示 $(p,p)$（它在有序计数中只计一次）。
- **状态/核验**：公式与计数约定已由 MathWorld Extended Goldbach 二手条目核对，H–L 书目由 Crossref 核对；Project Euclid 正文链接可达但本次抓取未返回公式正文，故原文逐式核对仍待人工完成。预测不是定理。
- **用途与限制**：用于理解主项、局部奇异级数和提出假设；不能直接把预测主项的正性用作无条件证明。

### 卡片 B — Chen（筛法近似二元表示）

- **来源**：J. R. Chen, “On the Representation of a Large Even Integer as the Sum of a Prime and the Product of at Most Two Primes,” *Scientia Sinica* 16 (1973)。首篇页码有冲突：Springer 同行论文的 Crossref 参考文献列 151–176，MathWorld 列 157–176，Chen 原刊未直读，暂不固定页码。同题有 *Kexue Tongbao (Foreign Lang. Ed.)* 17 (1966), 385–386 短文；1978 年 *Scientia Sinica* 21, 421–430 是续篇 II。Crossref 在 Oliveira e Silva 等文参考文献中的一条引文还把年份/卷页错配，不可照抄。
- **结论状态**：通行定理陈述为每个充分大的偶数 $N$ 有 $N=p+P_2$，$P_2$ 的素因子总数按重数计至多两个。Ross 1975 的题名明确给出析取 $p_1+p_2$ 或 $p_1+p_2p_3$，DOI <https://doi.org/10.1112/jlms/s2-10.4.500>。
- **核验/限制**：版本区分由同行论文参考文献与 MathWorld 交叉支持，具体页码仍冲突；未直读 Chen 原刊。它是无条件近似二元结果，但不保证 $P_2$ 为素数，不能推出强猜想。

### 卡片 C — Helfgott（三元 Goldbach 定理）

- **来源**：H. A. Helfgott, “The ternary Goldbach conjecture is true,” arXiv:1312.7748v2 (2014), <https://arxiv.org/abs/1312.7748v2>；完整证明还依赖 minor arcs <https://arxiv.org/abs/1205.5252v4> 与 major arcs <https://arxiv.org/abs/1305.2897v4> 两篇互补论文。
- **准确结论**：每个奇数 $n>5$ 是三个素数之和，允许素数 2；$7=2+2+3$ 是边界例子。主文分析估计处理 $n\ge10^{27}$，更低范围由有限计算处理；任何更高计算验证界是单独的有限验证，不与解析阈值混为一谈。
- **方法/限制**：圆法，主弧与次弧估计，素数大筛及显式控制；作者将其证明称无条件，有限零点检验用于有效估计的一部分，不等于假设 GRH。结论仍只涉及三素数奇数表示，不控制二素数偶数卷积。

### 卡片 D — Estermann（几乎所有偶数）

- **来源**：T. Estermann, “On Goldbach’s Problem: Proof that Almost all Even Positive Integers are Sums of Two Primes,” *Proceedings of the London Mathematical Society* (2), 44(1) (1938), 307–314, DOI <https://doi.org/10.1112/plms/s2-44.4.307>。
- **准确可报告内容**：若 $E(X)$ 计不超过 $X$ 的不可表示偶数，则 $E(X)=o(X)$；等价于表示偶数的相对比例趋于 1。本轮原文全文未读取，不报告更强误差界。后续已有显式异常集改进，例如 Pintz (2018) arXiv:1804.09084 摘要报告充分大 $X$ 时 $E(X)<X^{0.72}$；仅核阅摘要且这仍不意味着 $E(X)=0$。
- **逻辑边界**：零密度例外集仍可能无限；没有推出所有偶数均可表示。Chudakov (1937)、van der Corput (1938) 的相关历史归属在二手资料中常与 Estermann 并列，但本轮未核这两人的原始书目，故不扩写其论文细节。

### 卡片 E — Ramaré（有界素数项）

- **来源**：O. Ramaré, “On Šnirel’man’s constant,” *Annali della Scuola Normale Superiore di Pisa - Classe di Scienze*, Série 4, 22(4) (1995), 645–706，MR 1375315，Zbl 0851.11057。NUMDAM 原刊书目与 PDF <https://www.numdam.org/item/ASNSP_1995_4_22_4_645_0/>。
- **原文已核结论（第二轮更新）**：子智能体直接下载 NUMDAM PDF 并提取文本，在印刷页 645（PDF 第 2 页）定位 Theorem 1：“Every even integer is a sum of at most 6 primes.” 按本文正整数语境包括 2；没有互异素数限定。第 9 节、印刷页 704 包括大数论证及有限小范围补足。
- **限制**：关键定理句和证明收尾已直核，不等于逐式审阅整篇证明。至多六项并不保证能压缩为两项。官方 PDF 已保存到 `references/sources/ramare-1995.pdf`，便于后续复核。

### 卡片 F — 数值验证（有限范围）

- **来源**：T. Oliveira e Silva, S. Herzog, S. Pardi (2014), *Mathematics of Computation* 83(288), 2033–2060, DOI <https://doi.org/10.1090/S0025-5718-2013-02787-1>。
- **摘要确认**：强/偶 Goldbach 对所有不超过 $4\cdot10^{18}$ 的偶数经计算确认；另借助 Ramaré–Saouter 结果，奇数三素数命题可得至 $8.37\cdot10^{26}$。两个数字对应不同命题。摘要还说经验数据与 Hardy–Littlewood 公式吻合，属于数值现象。
- **核验/限制**：Crossref 元数据中的摘要可访问；AMS 页面和 PDF 抓取返回 403，算法、机器验证与完备性细节尚未审计。不可据摘要编写未读到的算法说明，更不可将有限验证说成普遍定理。

### 卡片 G — 读工具路线

- **强素数分布工具**：Bombieri 大筛 DOI <https://doi.org/10.1112/s0025579300005313>；留意平均模数控制不等同逐模数均匀控制。
- **例外集**：Montgomery–Vaughan, “The exceptional set in Goldbach’s problem,” DOI <https://doi.org/10.4064/aa-27-1-353-370>；Pintz arXiv:1804.09084 本轮仅核摘要。更小的异常集仍不等同于空集。
- **待读顺序**：Helfgott §1.2–1.3 框架导读 → H–L 原文公式 → 大筛/素数指数和 → Chen 原文及 Ross 1975 → exceptional-set 与从平均到逐点的区别 → 直读 Ramaré 和计算验证论文。

## 7. 原始资料入口及核验状态

1. Hardy, G. H.; Littlewood, J. E., “Some problems of ‘Partitio numerorum’; III: On the expression of a number as a sum of primes,” *Acta Mathematica* 44 (1923), 1–70. DOI: <https://doi.org/10.1007/BF02403921>。已核书目信息；准确公式、假设及有序对归一化待原文级核对。
2. Chen, J. R. (1973), 同题论文，*Scientia Sinica* 16；页码在来源间有冲突，见卡片 B。另有1966短文及1978续篇 II。1973书目由 Springer 同行论文引文交叉核实；原刊全文未直读。
3. Helfgott, H. A., “The ternary Goldbach conjecture is true,” arXiv:1312.7748v2 (2014), <https://arxiv.org/abs/1312.7748v2>；[HTML 全文](https://arxiv.org/html/1312.7748v2)。Main Theorem：每个奇数 $n>5$ 是三个素数之和，素数 2 允许出现（例如 $7=2+2+3$）。子智能体已核查全文：解析估计处理 $n\ge10^{27}$，低于此阈值的范围用有限计算补足；原文报告的更高计算界不应与解析阈值或全称定理混淆。完整证明由三篇互补论文构成，而非同一篇的版本： “Minor arcs for Goldbach’s problem,” [arXiv:1205.5252v4](https://arxiv.org/abs/1205.5252)；“Major arcs for Goldbach’s problem,” [arXiv:1305.2897v4](https://arxiv.org/abs/1305.2897)；主文 [arXiv:1312.7748v2](https://arxiv.org/abs/1312.7748v2)。主文 v2 标注 minimal changes；未声称已核实期刊发表信息。
4. Estermann, T. (1938), “On Goldbach’s Problem: Proof that Almost all Even Positive Integers are Sums of Two Primes,” *Proceedings of the London Mathematical Society*, Series 2, 44(1), 307–314, DOI [10.1112/plms/s2-44.4.307](https://doi.org/10.1112/plms/s2-44.4.307)。目前原文未逐字审读；可安全概述为例外集 $E(x)=o(x)$（即偶数自然密度 1），不提供未核误差项。密度零例外集仍可能无限。
5. Ramaré, O. (1995), “On Šnirel'man’s Constant,” *Annali della Scuola Normale Superiore di Pisa - Classe di Scienze*, Série 4, 22(4), 645–706。NUMDAM 原刊页面及 PDF：https://www.numdam.org/item/ASNSP_1995_4_22_4_645_0/ 。第二轮已由子智能体直接提取 PDF，核实第 645 页 Theorem 1 和第 704 页证明收尾；不再仅依赖二手转述。
6. Oliveira e Silva, T.; Herzog, S.; Pardi, S. (2014), “Empirical verification of the even Goldbach conjecture and computation of prime gaps up to $4\cdot10^{18}$,” *Mathematics of Computation* 83(288), 2033–2060. DOI: <https://doi.org/10.1090/S0025-5718-2013-02787-1>。Crossref 摘要报告强猜想至 $4\times10^{18}$；并由 Ramaré–Saouter 结果推出 odd/ternary Goldbach 至 $8.37\times10^{26}$。AMS 页面/PDF 本轮访问受限，详细计算审计待论文正文。

## 8. Helfgott 三篇论文的依赖关系

1. **Major arcs** — H. A. Helfgott, “Major arcs for Goldbach’s problem,” arXiv:1305.2897v4。提供素数指数和在 major arcs 上的估计。
2. **Minor arcs** — H. A. Helfgott, “Minor arcs for Goldbach’s problem,” arXiv:1205.5252v4。提供 minor arcs 及 major-arc tails 的界，并包含为三元问题优化的大筛方法。
3. **主论文** — H. A. Helfgott, “The ternary Goldbach conjecture is true,” arXiv:1312.7748v2。结合上述大弧/小弧估计，在圆法中分解三重卷积积分；主弧贡献给出带正奇异级数的主项，次弧及误差项被显式压低；解析估计覆盖 $n\ge10^{27}$，其下有限范围验证完成主定理。主文 §1.4 提供作者依赖图；§3、§5、§6、§7 对应 major arcs、大筛、minor arcs 和主定理收尾。

这只是阅读导航，不能替代正文证明。其定理对象是奇数三素数和；上述三篇论文并未建立二元偶数 Goldbach 表示数的逐点正下界。

## 9. 阶段 A 交付验收

- [x] 已统一强/弱猜想定义和有序计数记号。
- [x] 已列出核心文献路线与部分结果不能推出强猜想的逻辑原因。
- [~] Hardy–Littlewood：有序/无序计数与积分主项已由 MathWorld 二手条目核对；原文 PDF 本轮可访问但抓取器未提取正文，需人工核对原式。
- [~] Chen：已区分 1966 短文、1973 原篇和 1978 续篇 II；首篇页码在 Springer 引文（151–176）与 MathWorld（157–176）间冲突，原刊仍待核验。Crossref 另一引文亦有年份卷页错配。
- [x] Helfgott：已核主定理、阈值与三篇互补论文关系，并建立简要依赖图导航；逐节精读仍属后续学习任务。
- [~] Estermann：元数据已核到 DOI；安全结论为密度一/$E(x)=o(x)$，原文误差项未核，不给更精细界。
- [x] Ramaré：第二轮已直接核实原刊第 645 页 Theorem 1 和第 704 页证明收尾，官方 PDF 已本地留存；完整技术证明尚需精读。
- [~] 计算论文：Crossref 摘要确认二元偶数到 $4\cdot10^{18}$，及借助 Ramaré–Saouter 结果得到的奇数三元 Goldbach 到 $8.37\cdot10^{26}$；AMS 全文访问受限，算法和完备性细节尚未审计。
- [x] 完成工具路线的独立审阅并标明原始资料/摘要的核验层级。
- [x] 独立审阅主要逻辑差距；发现并修正 Chen 书目误录风险，未发现把部分结果等同强猜想的逻辑跳步。

**阶段 A 文献地图里程碑已完成**：核心文献入口、定理/计算/预测分类、与强猜想的逻辑差距及证明依赖导航均已记录。第二轮补核已读到 Ramaré 定理原句；Chen 英文页码与中文版本需区分，H–L 原公式和计算论文算法正文仍未核。第二轮完整结果见《阶段B-第二轮核查记录.md》，这些限制不能当作已完成的原文核验。
