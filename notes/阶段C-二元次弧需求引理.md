# 阶段 C：二元 Goldbach 次弧需求引理（工作稿）

> 日期：2026-12-17。目的：把“次弧界要多强”写成带参数的可证伪需求，供后续同已知估计逐项对照。此文只推导必要的充分条件，不声称已有任何合适的全体偶数估计，更不是强哥德巴赫证明。

## 1. 约定与精确恒等式

令 $N\ge4$ 为偶整数，令 $e(t)=e^{2\pi it}$，$\Lambda(1)=0$，并取
\[
S_N(\alpha)=\sum_{1\le n\le N}\Lambda(n)e(n\alpha).
\]
由于 $\Lambda(1)=0$，有限傅里叶正交性给出精确恒等式
\[
W(N)=\sum_{m=1}^{N-1}\Lambda(m)\Lambda(N-m)
=\int_0^1S_N(\alpha)^2e(-N\alpha)\,d\alpha.
\]
固定一组可测主弧 $\mathfrak M_N\subset[0,1)$，令 $\mathfrak m_N=[0,1)\setminus\mathfrak M_N$、$\mu_N=|\mathfrak m_N|$，并定义
\[
H_N=\sup_{\alpha\in\mathfrak m_N}|S_N(\alpha)|,\qquad
E_N=\int_0^1|S_N(\alpha)|^2d\alpha=\sum_{n\le N}\Lambda(n)^2.
\]
若 $\mu_N=0$，minor-arc 积分为零；以下界在 $\mu_N>0$ 时成立。由 $|e(-N\alpha)|=1$、$|S^2|=|S|^2$，有
\[
|I_{\mathfrak m}(N)|
\le\int_{\mathfrak m_N}|S_N(\alpha)|^2d\alpha
\le\min\{E_N,\;\mu_NH_N^2,\;H_N\sqrt{\mu_NE_N}\}.
\]
第三项由 $\int_{\mathfrak m}|S|^2\le H_N\int_{\mathfrak m}|S|\le H_N\sqrt{\mu_NE_N}$ 得出。$H_N\sqrt{\mu_NE_N}$ 合法，但若掌握同样的 $E_N,H_N,\mu_N$，直接界 $\min(E_N,\mu_NH_N^2)$ 总不大于几何平均界，往往更锋利。若能直接控制弧上能量 $E_{\mathfrak m,N}=\int_{\mathfrak m_N}|S_N|^2$，则 $|I_{\mathfrak m}|\le E_{\mathfrak m,N}$ 是更直接的输入。这些界均不利用振荡相消、弧结构或算术相关性；不声称是具体方法下的最佳估计。

## 2. 逐点充分条件（加权版本）

令 $I_{\mathfrak M}(N)$、$I_{\mathfrak m}(N)$ 为上式对两弧的积分。令 $Q(N)$ 为已证的素数幂扣除上界，例如基础推导笔记中
\[
W(N)-G(N)\le Q(N)=2\sqrt N\lfloor\log_2N\rfloor(\log N)^2,
\]
其中 $G(N)$ 是纯素数有序加权表示数。若对固定偶数 $N$ 有实数 $P_N,E_{\mathfrak M,N}\ge0$ 满足
\[
\operatorname{Re}I_{\mathfrak M}(N)\ge P_N-E_{\mathfrak M,N},
\]
则一个充分条件为
\[
P_N-E_{\mathfrak M,N}
-\min\{E_N,\mu_NH_N^2,H_N\sqrt{\mu_NE_N}\}
>Q(N).
\]
在此条件下 $W(N)>Q(N)$，所以 $G(N)>0$，进而 $N$ 有两个素数表示。这只针对该 $N$。强猜想的渐近归约还须给出一个明确阈值 $N_0$，使以上界对**每个偶数** $N\ge N_0$ 一致成立，并检查 $4\le N<N_0$ 的有限偶数。

此处 $P_N$ 是 major-arc 实部下界的正主项，不应先验等同于渐近主项或未经证明地假定存在。若某条主弧定理给出 $P_N\ge cN$（常数 $c>0$ 对所有目标偶数统一）、$E_{\mathfrak M,N}=o(N)$、$Q(N)=o(N)$，那么只要另证
\[
H_N\sqrt{\mu_NE_N}=o(N)
\]
即可闭合这条特定充分条件。若主项只给依 $N$ 变化的 $P_N$，正确需求应是 minor 界 $o(P_N)$ 或明确小于扣除其他误差后的正余量，而非笼统写 $o(N)$。

## 3. 代入常见能量尺度时的参数门槛

Parseval 的恒等式本身不提供渐近大小，但由素数平方和的初等 Chebyshev 型上界有 $E_N=\sum_{n\le N}\Lambda(n)^2\ll N\log N$。这里有一个可自足的上界证明：令 $\psi(y)=\sum_{p^a\le y}\log p$。对整数 $m\ge1$，阶乘中素数幂的计数给出
\[
\log {2m\choose m}=\sum_p\log p\sum_{a\ge1}\left(\left\lfloor\frac{2m}{p^a}\right\rfloor-2\left\lfloor\frac m{p^a}\right\rfloor\right).
\]
括号内每项为 0 或 1；若 $m<p^a\le2m$ 则该项为 1。因此 $\psi(2m)-\psi(m)\le\log{2m\choose m}\le2m\log2$。对 $m=1,2,4,\ldots,2^{k-1}$ 求和得 $\psi(2^k)\le(2^{k+1}-2)\log2$。取 $k=\lceil\log_2N\rceil$，由单调性与 $2^k<2N$ 得 $\psi(N)\le4N\log2$。再用 $\Lambda(n)^2\le(\log N)\Lambda(n)$，得到
\[
E_N\le (\log N)\psi(N)\le4(\log2)N\log N\qquad(N\ge2).
\]
因此 $O(N\log N)$ 不需要 PNT；若要 $E_N\sim N\log N$ 的更精细渐近，则需额外素数分布输入。本节参数计算只需上界。若不调用上述初等论证，也可暂以朴素 $E_N\le N\log^2N$ 代替，但参数对数会相应变弱。在这个已证上界可用的前提下，若暂设
\[
H_N\ll N^{1-\delta}(\log N)^a,\qquad \mu_N\ll N^{-\gamma}(\log N)^{-b}
\]
（$\delta,\gamma\ge0$；这只是待检验的参数化假设），则
\[
H_N\sqrt{\mu_NE_N}
\ll N^{3/2-\delta-\gamma/2}(\log N)^{a+(1-b)/2}.
\]
相对于 $N$，充分衰减条件是
\[
\delta+\frac\gamma2>\frac12,
\]
或在指数恰等于 $1/2$ 时另有对数衰减 $a+(1-b)/2<0$。例如 $\mu_N\le1$ 时 $\gamma=b=0$，只靠此 Cauchy 界与 $H_N\ll N^{1-\delta}$，需 $\delta>1/2$ 才给 $o(N)$；$\delta=1/2$ 仍有 $N$ 乘正的对数幂因子，不能自动闭合。若 $\mu_N$ 有幂次缩小，门槛随之改变。还需对照更直接的 $\min(E_N,\mu_NH_N^2)$；取最小值有时能改善 Cauchy 界，但也必须用实际可证的 $H_N,\mu_N$。

如假设更精确的 $E_N\asymp N\log N$，此量级依赖素数分布输入；推导参数时仅使用 $E_N\ll N\log N$ 的单侧上界即可。切勿把“全圆能量恒等式”“全圆能量上界”和某个已验证的二元 minor-arc 估计混成一个事实。

## 4. 归一化核查：为什么此处是 $N$ 而非 $N/\log^2N$

这里 $S_N$ 使用冯·曼戈尔特函数，$W(N)$ 是两个 $\Lambda$ 权重的卷积，圆法主项通常预期为常数乘 $N$（含局部因子）；随后才以素数幂扣除界 $Q(N)\ll\sqrt N\log^3N=o(N)$ 转回纯素数加权表示。若改用未加权素数指示函数，表示数主项预期是 $N/\log^2N$，但是其 Parseval 能量、主弧误差及素数幂处理均须对应重算，不能拿加权的 $E_N,H_N$ 和未加权主项混用。

局部乘积本身有简单统一下界：$C_2=\prod_{p>2}(1-(p-1)^{-2})$ 是 $\prod_{n=2}^{\infty}(1-n^{-2})=1/2$ 的子乘积，故 $2C_2\ge1$；对偶数 $N$ 的附加局部因子 $(p-1)/(p-2)>1$，所以形式上 $\mathfrak S(N)\ge2C_2\ge1$。但这仅是乘积的正性和下界。若要支撑一个统一 $cN$ 主项下界，必须证明适用主弧定理确实给出该形式及其对所有偶数的余项；仅有形式上的奇异级数正值不是主弧下界。主弧定义如何随 $N$ 变动、有效阈值和低端处理均需逐项写出。

## 5. 目前已核与未核

- 已核：有限 Fourier 系数提取恒等式；$|I_{\mathfrak m}|\le\min(E,\mu H^2,H\sqrt{\mu E})$ 的测度论推导；素数幂扣除充分条件的逻辑结构；$E_N\ll N\log N$ 的初等证明；形式局部乘积 $2C_2\ge1$。
- 初等能量界可复核：Parseval 精确给 $E_N=\sum_{n\le N}\Lambda(n)^2$。若 $\psi(y)=\sum_{p^a\le y}\log p$，则由二项系数恒等式 $\psi(2m)-\psi(m)\le\log{2m\choose m}\le2m\log2$；在 $m=1,2,4,\dots,2^{k-1}$ 求和并取 $2^k\in[N,2N)$，得 $\psi(N)\le4N\log2$。于是 $E_N\le(\log N)\psi(N)\le4N\log N\log2$。所以 $O(N\log N)$ 不需 PNT；能量渐近等价才需要额外素数分布输入。
- **直接文献比较**：Pintz, arXiv:1804.09084v2 §2，官方 HTML [来源](https://arxiv.org/html/1804.09084v2)，式 (2.1)–(2.6) 定义一个截去 $p\le X_1=X^{1-\varepsilon_0}$ 的二元加权素数和与 $[X/2,X]$ 偶数上的 major/minor 分解。原文陈述：参数 $(\log X)^C\le P\le X^{4/9-\varepsilon}$、$Q=X/P$ 且 $P\le X^{2/5}$ 时，除至多 $C(X/P)\log^{10}X$ 个例外偶数 $m$ 外，minor 项满足 $|R_2(m)|\le X/\sqrt{\log X}$。这是一条“几乎所有目标”的非平凡二元结果，不是全体偶数逐点估计；本项目只直读该结果与定义，未重审其证明或引用的 part I §5。参数、截断和加权均与本稿的完整 $S_N$ 不同，不能直接代入本稿条件。
- 尚无本项目证明的二元 major-arc 正下界或对每个充分大偶数均够强的 minor-arc 上界；不把 Pintz 的几乎所有结果升级为逐点结果。
- **参数优化的直接推论**：在上述异常数上界中，令 $P$ 尽可能接近允许的 $X^{2/5}$（并取足够小的固定 $\varepsilon$ 以兼容 $P\le X^{4/9-\varepsilon}$），则该估计至多给出异常项 $O(X^{3/5}\log^{10}X)$。这比 $X$ 小，但仍随 $X$ 增长；显示的上界本身不能把异常数压成 0。它只是该项估计的量级推论，不排除论文其他论证进一步处理，也不代表任何方法上的下界或不可能性。
- 参数 $H_N,\mu_N,E_N$ 的不等式若只在平均 $N$、大多数 $N$ 或选定子序列成立，不能替代所有充分大偶数的一致控制。

## 6. 停止标准与下一步

对具体已选的弧参数，制作一张表：每个输入界标注来源/定理、变量范围、是否有效、是否对每个偶数一致、量级和异常集控制；将其代入第 2 节严格不等式。若总界不能过线，结论只写“此组输入不足”，指出缺的是上确界节省、次弧测度、弧上均方/双线性抵消、异常值清零/处理还是主弧下界，不写成方法不可能定理。有限计算可检验选定 $N$ 的和式与程序，但不能验证这些无穷估计。
