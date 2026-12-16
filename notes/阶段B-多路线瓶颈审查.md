# 阶段 B：强 Goldbach 多路线瓶颈审查

> 日期：2026-12-17。性质：研究/来源审查记录，不是强哥德巴赫猜想的证明，也不是穷尽性文献综述。分清原文直接读到的定理陈述、自主基础推导、书目元数据、条件性结果与未审计的证明。

## 1. 目标、状态与可用的精确归约

目标仍是：每个偶整数 $N\ge4$ 有素数 $p,q$ 使 $N=p+q$。以有序表示数 $R(N)$ 计，目标等价于每个这样的 $N$ 有 $R(N)>0$。

本地笔记 `notes/阶段B-基础推导.md` 的有限卷积恒等式、对角修正与素数幂误差扣除经独立逐行审阅，主推理未发现错误。具体说，若对某个固定偶数 $N\ge4$，有可证明的弧分解下界
\[
\operatorname{Re} I_{\mathfrak M}(N)\ge M(N)-E_{\mathfrak M}(N),\qquad
|I_{\mathfrak m}(N)|\le E_{\mathfrak m}(N),
\]
且误差为非负实数，并且
\[
M(N)-E_{\mathfrak M}(N)-E_{\mathfrak m}(N)>B(N),\quad
B(N)=2\sqrt N\lfloor\log_2N\rfloor(\log N)^2,
\]
则从 $W(N)>B(N)\ge W(N)-G(N)$ 得 $G(N)>0$，从而 $R(N)>0$。这是一个已证明的充分条件；它尚未由本项目对所有充分大偶数验证。即使单个 $N$ 满足，也只得到该 $N$ 的表示。

## 2. 二元与三元圆法：不能把积分次数降掉

Helfgott, “The ternary Goldbach conjecture is true,” arXiv:1312.7748v2（[官方 HTML](https://arxiv.org/html/1312.7748v2)）§1.3 的三元加权表示为
\[
\int_{\mathbb R/\mathbb Z} S(\alpha,x)^3e(-N\alpha)\,d\alpha,
\quad S(\alpha,x)=\sum_{n\le x}\Lambda(n)e(\alpha n),
\]
并拆为主弧/次弧；§1.3.1 展示了平滑后的 $S_{\eta_+}^2S_{\eta_*}$ 形式。原文明确证明奇数三素数结果，不是二元强猜想；这里只核到相关 HTML 的 §1.3 与 §1.3.1 等内容，并未完整重审整篇证明。

自主基础计算：对有限支撑 $S$，二元系数是 $\int S^2e(-N\alpha)d\alpha$，三元系数是 $\int S^3e(-N\alpha)d\alpha$。Parseval 给精确等式 $\int_0^1|S|^2d\alpha=\sum_{n\le x}\Lambda(n)^2$。三元 minor-arc 积分可以抽出一个 $\sup_{\mathfrak m}|S|$，再乘一个 L² 能量；二元只有两个因子，朴素绝对值法直接留下 $\int_{\mathfrak m}|S|^2$，而全圆 Parseval 的总能量本身不是足够小的二元误差界。更具体地，Cauchy 给 $|I_{\mathfrak m}|\le\sup_{\mathfrak m}|S|\,|\mathfrak m|^{1/2}(\sum_{n\le x}\Lambda(n)^2)^{1/2}$。用标准能量量级 $O(x\log x)$、$x\asymp N$ 及 $|\mathfrak m|\le1$，若只知上确界 $O(x^{1-\delta})$，此法给 $O(x^{3/2-\delta}\sqrt{\log x})$；要由这个粗界保证 $o(N)$，固定指数需 $\delta>1/2$，不是任意 $\delta>0$ 都够。能量的渐近量级需要标准素数分布输入，不是单由 Parseval 恒等式推出。此比较解释一种常见技术缺口，不是“所有二元圆法都不可能”的定理；更细的弧上均方或双线性抵消是不同的待查输入。

引用：Helfgott, arXiv:1312.7748v2；[HTML §1.3](https://arxiv.org/html/1312.7748v2#S1.SS3)。

## 3. 局部因子、筛法奇偶障碍与 Chen 终点

### 3.1 局部奇异级数（启发式/自主局部计数）

对偶数 $N$ 和奇素数 $\ell$，若 $\ell\nmid N$，模 $\ell$ 的素数候选 $x,N-x$ 避开两个不同零剩余类，有 $\ell-2$ 个类；若 $\ell\mid N$，零类重合，有 $\ell-1$ 类。相对基准密度校正分别为
\[
1-\frac1{(\ell-1)^2},\qquad \frac{\ell-1}{\ell-2}\;\text{(在通用因子之上)}.
\]
模 2 对偶数留下奇数对并贡献因子 2。由此得到常用局部乘积
\[
\mathfrak S(N)=2C_2\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2},\qquad
C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)>0.
\]
$C_2>0$ 可由 $\sum_{\ell>2}(\ell-1)^{-2}<\infty$ 和 $-\log(1-x)\ll x$ 基础证明。将局部因子与“素数概率约为 $1/\log t$”组合，预言有序表示数主阶约 $\mathfrak S(N)N/(\log N)^2$，但概率独立性/渐近公式不是本地模计数推出的定理。局部乘积为正只表明没有明显同余禁阻，不等于确有素数对。

Hardy–Littlewood 1923 原文公式本轮仍未读到；公式归一化只可作为现代常用预测/本地独立推导，不宣称原文逐式核对。原文入口：[DOI](https://doi.org/10.1007/BF02403921)。

### 3.2 parity barrier 与 Chen 定理

定义 $\Omega(m)$ 为整数 $m\ge2$ 按重数计的素因子个数。谨慎说法：传统筛框架若仅输入有限层整除/剩余类信息，通常不足以辨别筛后整数 $m$ 的 $\Omega(m)$ 奇偶性（$\lambda(m)=(-1)^{\Omega(m)}$），故不能仅靠这些信息强制余项为素数；可达的典型终点是 $P_2$ 几乎素数。这是特定信息/标准筛框架的障碍，不是所有方法不可能的定理。

Chen 定理的通行表述：充分大的偶数 $N=p+P_2$，$p$ 为素数、$\Omega(P_2)\le2$。若 $\Omega(P_2)=2$，唯一分解只给 $P_2=rs$（$r,s$ 可相等），不能推出其为素数。J. R. Chen, “On the Representation of a Large Even Integer as the Sum of a Prime and the Product of at Most Two Primes,” *Scientia Sinica* 16 (1973)；英文首篇页码仍有 151–176 / 157–176 来源冲突。本轮 DOI 页面正文为空，精确原文定义和页码不作已核结论。[DOI](https://doi.org/10.1360/ya1973-16-2-157)。

## 4. 短区间与异常集：明确量词

- János Pintz, arXiv:1804.09084v2 §1 Theorem 1：对原文定义的不可表示偶数异常计数 $E(X)$，存在无效阈值 $X_2$，$X>X_2$ 时 $E(X)<X^{0.72}$。这是次幂异常集上界，不推出 $E(X)=0$。来源：[官方 HTML](https://arxiv.org/html/1804.09084v2)。
- Genheng Zhao, “The exceptional set of Goldbach problem and Linnik’s constant,” arXiv:2511.05631v2（2026-01-23），§1 Theorem 1.1 声称 $E(X)=O(X^{7/10})$，隐常数 ineffective；作者称由对 Pintz 零点分组加权估计的改进导出。Theorem 1.2 的关键形式为 $\sum_i(\sum_{\rho\in\mathcal Z_i}e^{-10\lambda/3})^2\le1-c_1$，适用于文中给定的 character 组/零点假设。主代理已直读官方 HTML 摘要和定理陈述，但未逐行审计 §2–4 证明，同行评审/出版状态未核：[官方 HTML](https://arxiv.org/html/2511.05631v2)。
- 对指数的时效性保持谨慎：Pintz–Althöfer arXiv:2610.15559v1 §1 提及 Zhao 指数 .709，与 Zhao v2 自身明示的 $7/10=.700$ 不一致；同文还提未发表数值推算 .684。该不一致未解释，未刊数值不能当定理，因此本记录报告 Zhao 原文自身 Theorem 1.1 的 $7/10$ 声称，但不声称确认“目前最优”。[官方 HTML](https://arxiv.org/html/2610.15559v1)。
- Lasse Grimmelt, arXiv:1910.05187v2, Theorem 1.1：任意 $\varepsilon,A>0$，若 $H>X^{7/120+\varepsilon}$，短区间 $[X-H,X]$ 内未表示偶数集合大小 $\ll_{\varepsilon,A}H(\log X)^{-A}$。表示为“区间内几乎所有”，而不是每个偶数。只直读摘要、引言和定理，未审计证明全文。[官方 HTML](https://arxiv.org/html/1910.05187v2)。
- Andrés Chirre & Markus Valås Hagen, arXiv:2512.23534v1, Theorem 1：在 RH 假设下，每个 $x\ge2$ 的区间 $(x,x+123\log^2x]$ 至少包含一个 Goldbach 偶数；不是区间中每个偶数均 Goldbach。只核定理和引言，完整证明未审计。[官方 HTML](https://arxiv.org/html/2512.23534v1)。
- Zhao 的引言也回顾 GRH 下的异常集界，但这不是“RH/GRH 单独证明二元 Goldbach”。本轮没有核到可验证的 RH/GRH-alone 强猜想定理；应报告为“本轮未找到可核验陈述”，不声称已证明形式逻辑上的非蕴含。

## 5. 加法组合/转移原理的边界

Xuancheng Shao, “A New Proof of Vinogradov’s Three Primes Theorem,” arXiv:1303.2276v1（正式版 *Forum of Mathematics, Sigma* 2 (2014), e27，DOI [10.1017/fms.2014.27](https://doi.org/10.1017/fms.2014.27)）。原文摘要、§1 和定理陈述表明其使用 transference principle 与 popular sums/additive combinatorics，结论为充分大的奇数三素数和；定理要求伪随机主控函数、均值、$L^q$ extension 与 regularity 等条件，不能把稀疏素数指示函数直接套进稠密集定理。这里未审计 §2 之后的证明。它解决三元稀疏集合问题，不是二元固定偶数逐点正卷积，也未给出移除二元筛 parity 障碍的论证。[arXiv HTML](https://arxiv.org/html/1303.2276v1)。

## 6. 有限傅里叶测试与代码审计修正

独立代码审查确认此前脚本的 `assert` 在 `python -O` 下会整体删除，可能“跳过检查仍报 passed”。现已改用显式 `check` 抛出异常，并增加标准库 `unittest`，以整数/有理数有限序列直接检查卷积系数（等价于 Laurent 多项式常数项/积分正交性的精确代数核查），覆盖一般序列及素数指示序列 $N=4,5,6$。这不是浮点积分，也不是无限命题证明。

复现：

```text
python -m unittest discover -s tests -v
python -O -m unittest discover -s tests -v
python scripts/verify_research_basics.py --limit 1000
python -O scripts/verify_research_basics.py --limit 1000
```

已在 Python 3.11.15 环境执行：普通及优化模式各通过 7 个 unit test，包括显式失败能触发异常、非法 API 输入、过小离散模数导致混叠，以及 $S^2$ 与 $|S|^2$ 不同的例子；脚本在普通/优化模式各检查 $N=4,\dots,1000$ 共 997 个输入并通过。素性筛表与试除交叉核验；计数恒等式是精确整数运算；$\Lambda$ 对数权重界仍以浮点和经验容差检查，不构成严格数值证书。测试覆盖有限实现行为，不验证研究笔记的所有公式，更不能证明无限多/全体 Goldbach 命题。

## 7. 八方向核查结果总表

| 方向 | 收获 | 证据/剩余边界 |
|---|---|---|
| 二元圆法 | 对照三次/二次卷积，识别 minor-arc L² 不足 | Helfgott 部分原文 + 自主估计；未给二元新界 |
| 筛法奇偶障碍 | 精确限定传统筛信息的局限；陈结论止于 $P_2$ | 方法总结，非不可能定理；Chen 原刊页码待核 |
| RH/GRH | 未核到 RH/GRH-alone 二元定理；短区间 RH 结果量词是“每区间至少一个” | 负面搜索仅代表本轮；短区间预印本证明未审计 |
| 转移原理 | Shao 的三元稀疏主化/均值/范数条件不能直接降为二元 | 读到摘要、§1/定理陈述，未读完整证明 |
| 异常集/短区间 | 次幂异常集与短区间几乎所有结果均允许例外 | Zhao 声称 $7/10$，另文有指数冲突；不判最新最优 |
| 奇异级数 | 基础模计数推出正局部因子预测；正因子不是表示数证明 | 自主推导；H–L 原式仍待直读 |
| 推导敌意审查 | 阶段 B 基础引理核心步骤通过；建议明确命题4实数误差及固定偶数量词 | 未发现漏洞不等于对未知大估计的证明审计 |
| 实验/测试 | 补上精确系数测试，脚本检查在 `-O` 下有效 | 只有限实现核验；加权部分依然浮点 |

## 8. 精确瓶颈与下一项研究任务

从上述工具箱到强猜想仍缺的不是重述主项、局部因子或扩大有限验证，而是一个无条件、逐点并对每个充分大偶数均匀的正下界（或直接构造素数对）：主项须严格压过次弧、其他误差和素数幂贡献。平均/密度一/短区间几乎处处结果都留有异常点；Chen 型 $P_2$ 分支也未被消掉；三元结果不自动给出二元表示。

短期可验证任务：
1. 对 Zhao arXiv:2511.05631v2 的 §2–4 逐步核对 Theorem 1.2 如何通过 Pintz reduction 导出 $E(X)$ 界，澄清 .709/.700 版本或定义差异；只在真实阅读后提升证据等级。
2. 获取并读 Hardy–Littlewood 1923 原文表示数段落，核对有序/无序归一化及奇异级数定义；若无法取得原文继续标待核。
3. 已给命题4添加对“固定偶数”与“所有充分大偶数统一成立”的两个明确版本；下一步是寻找实际二元 minor-arc L²/双线性估计，不要把某一种粗界失败说成方法不可能。
4. 任何新实验同时在普通 Python 与 `-O` 下运行，并报告严格算术、浮点近似与数学证明三者边界。
