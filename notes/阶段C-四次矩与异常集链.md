# 阶段 C：二元次弧四次矩—异常集推导链

> 日期：2026-12-17。状态：四次矩—Markov 链及 Pintz Part I §5 (5.1)–(5.3) 的文字推导已直读；Vaughan Lemma 4.10 的证明仍是引用输入，未独立审计。主弧异常零技术链只重建到文章陈述的坏集与条件，本文不是强哥德巴赫证明。

## 1. 共同函数下的精确 Fourier–Parseval 恒等式

设圆周 $\mathbb T=\mathbb R/\mathbb Z$ 配归一化 Lebesgue 测度，$e(t)=e^{2\pi it}$。固定一个尺度 $X$、一个有限三角多项式
\[
S_X(\alpha)=\sum_{n\in A_X}a_{n,X}e(n\alpha),\qquad A_X\subset\mathbb Z\text{ 有限},
\]
以及一个在目标频率 $k$ 变化时保持不变的可测次弧集合 $\mathfrak m_X\subset\mathbb T$。定义
\[
f_X(\alpha)=1_{\mathfrak m_X}(\alpha)S_X(\alpha)^2,\qquad
c_X(k)=\int_{\mathfrak m_X}S_X(\alpha)^2e(-k\alpha)\,d\alpha.
\]
因 $S_X$ 有界且 $1_{\mathfrak m_X}$ 可测，$f_X\in L^2(\mathbb T)$。以 $\widehat f(k)=\int_{\mathbb T}f(\alpha)e(-k\alpha)d\alpha$ 为 Fourier 系数约定，$c_X(k)=\widehat f_X(k)$。Parseval 给出精确等式
\[
\boxed{\sum_{k\in\mathbb Z}|c_X(k)|^2
=\int_{\mathbb T}|f_X(\alpha)|^2d\alpha
=\int_{\mathfrak m_X}|S_X(\alpha)|^4d\alpha.}
\]
这里无共轭问题，因为 $|S_X^2|^2=|S_X|^4$；频率和是所有整数。尽管 $S_X$ 是有限三角多项式，乘以一般弧指示函数后 $f_X$ 通常不是三角多项式，故 Fourier 系数可有无限多个非零项，左侧通常是无限级数。若取 $\mathfrak m_X=\mathbb T$，则 $S_X^2$ 是有限三角多项式，回到普通卷积系数 Parseval。

**关键量词限制**：若每个目标 $k$ 都另选不同的 $\mathfrak m_k$ 或不同 cutoff $S_k$，所得 $c_k$ 不是同一个函数的 Fourier 系数，不能直接把其平方和等同某个共同四次矩。对固定 $P$，Pintz 的 (2.6)/Part I §5 例外集可按一个 block 共同计数。Part II Theorem A 字面为“对每个 $m$ 存在 $P$”，但现已直读 Part I §2 Theorem 1：它对预设 $P_0$ 选一个共同 $P\in[P_0X^{-\epsilon_I},P_0]$，并明言显式公式对所有 $m\le X$ 成立。因此有一条可能直接协调统一 $P$ 与 minor 坏集的原文路径；尚须核对它与 Part II 参数窗、零高度截断和 (2.21) 的逐项兼容，完成映射前仍不能把主次弧合并视为已闭合。

## 2. Chebyshev/Markov 异常数界

令 $B_X$ 为一组目标整数（例如 $B_X=\mathbb Z\cap[X/2,X]$ 中的偶数），令阈值 $T_X>0$。对异常集合
\[
\mathcal E_X(T_X)=\{k\in B_X:|c_X(k)|>T_X\},
\]
直接由子集平方和不超过全体平方和得
\[
\boxed{\#\mathcal E_X(T_X)\le
T_X^{-2}\int_{\mathfrak m_X}|S_X(\alpha)|^4d\alpha.}
\]
若严格使用 $>$，可写严格上界再取整数部分；通常弱不等式足够。这个步骤是标准 Chebyshev/Markov 不等式，不会给每个系数的逐点小界，除非右端小于 1；“右端为 $o(|B_X|)$”只给相对密度趋零。

若已知 $H_X=\operatorname*{ess\,sup}_{\mathfrak m_X}|S_X|$、$E_X=\int_{\mathbb T}|S_X|^2$，则
\[
\int_{\mathfrak m_X}|S_X|^4\le H_X^2\int_{\mathbb T}|S_X|^2=H_X^2E_X,
\quad
\#\mathcal E_X(T_X)\le H_X^2E_X/T_X^2.
\]
这只是可用上界之一；$H_X^2E_X$ 的输入必须单独证明，Parseval 本身只把 $E_X$ 精确化，不提供次弧上确界。

## 3. 对照 Pintz 2018 §2 的精确陈述

Pintz, “A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach’s problem,” arXiv:1804.09084v2，[官方 HTML](https://arxiv.org/html/1804.09084v2)。主代理直读 §2 式 (2.1)–(2.6)。注意原文 $E(X)$ 按正整数语境计数 $n\le X$ 的偶数 Goldbach 例外；若原文约定确实把低端 $N=2$ 纳入，则与本项目只计 $N\ge4$ 的异常数仅差该低端项，但该边界需先按原文定义确认。以下文献陈述沿用原文定义；勿把 block 内 minor 坏系数数直接等同全局 Goldbach 异常数：

- **Pintz II §2 的精确设定**：$X_1=X^{1-\varepsilon_0}$，$S_X(\alpha)=\sum_{X_1<p\le X}\log p\,e(p\alpha)$；$(\log X)^C\le P\le X^{4/9-\varepsilon}$，$Q=X/P$，主弧由 $q\le P$ 的约化有理数邻域定义；目标为偶数 $m\in[X/2,X]$，次弧系数 $R_2(m)=\int_{\mathfrak m_X}S_X(\alpha)^2e(-m\alpha)d\alpha$。Part II §2 (2.6) 陈述：若 $P\le X^{2/5}$，则 $|R_2(m)|\le X/\sqrt{\log X}$，除至多 $C(X/P)\log^{10}X$ 个目标 $m$ 外成立。
- **Part I §4 Lemma 4.10 (4.11) 与 §5 (5.1)–(5.3) 已直读**（通过 [Jina Reader 对官方 arXiv HTML 的文本转录](https://r.jina.ai/https://arxiv.org/html/1804.05561v1)，再对照 §1 官方 HTML）：Lemma 4.10 对 $(a,q)=1$、$|\alpha-a/q|\le q^{-2}$ 给
  \[
  \sum_{p\le N}(\log p)e(p\alpha)\ll(Nq^{-1/2}+N^{4/5}+(Nq)^{1/2})\log^4N.
  \]
  文中将 Vaughan 对该估计的简化证明指向 Davenport《Multiplicative Number Theory》第 2 版第 25 章；我们未审计该书证明。对截断和 $S_X$，写成两个前缀素数和之差分别应用引理，至多损失常数因子（并需一致处理 $X_1$ 端点）。minor arcs 上 Dirichlet 逼近给 $P<q\le Q=X/P$、$|\alpha-a/q|\le1/(qQ)\le q^{-2}$，故 $\sup_{\mathfrak m_X}|S_X|\ll(XP^{-1/2}+X^{4/5})\log^4X$。Parseval 能量 $\int_0^1|S_X|^2=\sum_{X_1<p\le X}(\log p)^2\ll X\log X$。据此 §5 (5.1) 得
  \[
  \sum_{m\in\mathbb Z}|R_2(m)|^2=\int_{\mathfrak m_X}|S_X|^4\ll\max(X^2/P,X^{8/5})X(\log X)^9.
  \]
  取 $T=X/\sqrt{\log X}$ 用 Chebyshev/Markov 得 §5 (5.2)：$|R_2(m)|\le T$，除至多 $\ll(\log X)^{10}\max(X/P,X^{3/5})$ 个频率外；当 $P\le X^{2/5}$ 时即 $\ll(X/P)(\log X)^{10}$，与 Part II (2.6) 相符。存在 Siegel 零时 §5 (5.3) 改用 $T=X^{1-\varepsilon}$，坏频率数 $\ll_\varepsilon\max(X^{1+3\varepsilon}/P,X^{3/5+3\varepsilon})$。这些是一个 block 内的异常频率估计，不是对每个目标频率的逐点界。
- Part I §1 (1.12)–(1.19) 是**另一组参数区间的引言路线说明**：小 $P=(\log X)^A$ 时主弧期望项写为 $\mathfrak S(m)I(m)$、$I(m)=m-2X_1+O(1)$；在较大 $P=X^\delta$、无 Siegel 零分支引用 Gallagher prime number theorem 得 $R_1(m)\gg\mathfrak S(m)m$。有近 Siegel 零时引言称结合 Deuring–Heilbronn 得依赖零偏移量 $\delta_1$ 的下界 $R_1(m)\gg\delta_1\mathfrak S(m)m\log m$；此余量非统一常数，且这些引言文字不等于完整证明已审。
- Part II §2 的标签是 **Theorem B**（不是 Theorem 2）：(2.16)–(2.17) 陈述若近 Siegel 零满足 $\beta_1>1-h/\log X$、$\operatorname{cond}\chi_1\le X^{4/9-\varepsilon'}$，则引用 Part I **Theorem 2** 得 $E(X)<X^{3/5+\varepsilon'}$，阈值 ineffective；(2.18) 是随后对剩余分支的零自由区说明。这个全局异常集结论不等于 $E(X)=0$，也不应和 (5.3) 次弧预算作为独立集合简单相加。

式 (5.1)–(5.2) 的推导与参数核算：
\[
\int_{\mathfrak m_X}|S_X|^4\ll \max(X^2/P,X^{8/5})X(\log X)^9
=\max(X^3/P,X^{13/5})(\log X)^9.
\]
令 $T=X/\sqrt{\log X}$，Markov 给异常预算
\[
\ll (\log X)^{10}\max(X/P,X^{3/5}),
\]
正是 §5 (5.2)。当 $P\le X^{2/5}$，$X/P\ge X^{3/5}$，因此为 $\ll(X/P)(\log X)^{10}$；取固定 $\varepsilon<2/45$ 并令 $P\asymp X^{2/5}$ 与 II §2 上限兼容，得到 $O(X^{3/5}(\log X)^{10})$ 的**允许异常上界**，仍增长，不说明实际异常一定存在，也不清零。等价地，若仅使用 $H_X^2E_X$ 且 $E_X\ll X\log X$，足够上确界条件为 $H_X\ll XP^{-1/2}(\log X)^4$；Lemma 4.10 给出的 $H_X\ll(XP^{-1/2}+X^{4/5}+(X/P)^{1/2})(\log X)^4$ 在 $P\le X^{2/5}$ 时相容。该路线是 Pintz §5 实际写出的证明链，不是仅从结果反推；Lemma 4.10 的外引 Vaughan/Davenport 证明仍未独立核查。

在有 Siegel 零的次弧估计 (5.3) 中，阈值 $X^{1-\varepsilon}$ 对应异常预算 $\ll_\varepsilon\max(X^{1+3\varepsilon}/P,X^{3/5+3\varepsilon})$。同一个 block 上主弧坏集还须另算；两个异常集只能取并集上界，不能由“各自稀疏”推出空集。

## 4. 截断素数和到完整 $\Lambda$ 和：可转移的部分与限制

令 $b(n)=\log n\,1_{n\text{ prime},\ X_1<n\le X}$ 为 Pintz 指数和的系数，$a(n)=\Lambda(n)1_{n\le X}$，并令 $d=a-b$。则 $d\ge0$，支持在低素数 $n\le X_1$ 与严格素数幂 $p^r\le X$（$r\ge2$）；若 cutoff 恰为素数，端点仍在 $d$ 中，不能丢掉。令 $S_c(\alpha)=\sum_n c(n)e(n\alpha)$，同一可测弧集 $\mathfrak m_X$ 下有
\[
S_a=S_b+S_d,\qquad S_a^2-S_b^2=2S_bS_d+S_d^2.
\]
对任意整数 $k$，Cauchy–Schwarz 与 Parseval 给出弧积分转移界
\[
\left|\int_{\mathfrak m_X}(S_a^2-S_b^2)e(-k\alpha)d\alpha\right|
\le2\sqrt{E_bE_d}+E_d,
\qquad E_c=\int_{\mathbb T}|S_c|^2=\sum_n|c(n)|^2.
\]
由初等 $\psi(y)\ll y$ 上界，$E_b\ll X\log X$；低素数部分满足 $\sum_{p\le X_1}(\log p)^2\le\log X\,\psi(X_1)\ll X_1\log X$，严格素数幂数不超过 $\sqrt X\lfloor\log_2X\rfloor$，故其平方权重和为 $O(\sqrt X\log^3X)$。因此
\[
E_d\ll X_1\log X+\sqrt X\log^3X,
\]
并进而
\[
2\sqrt{E_bE_d}+E_d
\ll X^{1-\varepsilon_0/2}\log X+X^{3/4}(\log X)^2
+X^{1-\varepsilon_0}\log X+\sqrt X(\log X)^3
=o\!\left(\frac{X}{\sqrt{\log X}}\right)
\]
（固定 $\varepsilon_0>0$）。故对**同一 cutoff、同一弧集、同一 $X$ block 和同一频率**，Pintz 的 $|R_2(k)|\le X/\sqrt{\log X}$ 可转成完整 $\Lambda$ 和的 $X/\sqrt{\log X}+o(X/\sqrt{\log X})$ 界，保持同一异常频率集合。这里证明的是误差转移，不是消除异常集合或给主弧正下界。

要区分这项弧积分论证与整圆卷积系数比较：固定 $k$ 时，低素数/严格幂支持直接给 $|(a*a-b*b)(k)|\ll (X_1+\sqrt X\log X)\log^2X$，但全圆系数接近本身不能推出次弧系数接近；转移次弧界需要上面的同弧 integrand 能量估计。

Pintz (2.1) 的和取 $p>X_1$，而 (2.4) 的表示条件排印为 $p,p'\ge X_1$；若 $X_1$ 恰为素数，最多两个有序对受端点影响，可另加 $O((\log X)^2)$。严谨转录时应保留并解释此端点约定。

## 5. 主弧依赖：异常零的分支与坏集

Part I §1 (1.12)–(1.19) 是方法路线说明：$P=(\log X)^A$ 时 Siegel–Walfisz 作为主弧输入，预期主项 $\mathfrak S(m)I(m)$，$I(m)=m-2X_1+O(1)$；采用较大 $P=X^\delta$ 时，无 Siegel 零分支引用 Gallagher prime number theorem 给 $R_1(m)\gg\mathfrak S(m)m$。有近 Siegel 零时可能有次级项近抵主项，但 Part I 引言 (1.17)–(1.19) 借 Deuring–Heilbronn 给出依赖偏移量的下界 $R_1(m)\gg\delta_1\mathfrak S(m)m\log m$。这是特定零点分支的引言陈述，不是对 $m$ 的统一常数 $cX$ 余量；$\delta_1$ 很小时仍须和实际次弧误差比较。

Part I §5 式 (5.3) 对应 Siegel 零存在的另一种次弧阈值：$|R_2(m)|\le X^{1-\varepsilon}$，除 $\ll_\varepsilon\max(X^{1+3\varepsilon}/P,X^{3/5+3\varepsilon})$ 个 $m$ 外成立。Part II §2 **Theorem B** / (2.16)–(2.18) 单独处理更近零分支：若 $\beta_1>1-h/\log X$ 且 $\operatorname{cond}\chi_1\le X^{4/9-\varepsilon'}$，作者引用 Part I **Theorem 2** 得 $E(X)<X^{3/5+\varepsilon'}$，阈值 ineffective；(2.18) 描述在余下分支可用的实轴零自由区。其分支完备性可由标准 Landau–Page 定理补齐，但不是 (2.16)–(2.18) 字面自动推出：若实际 $P\le X^a$，取 $a=\vartheta+2\varepsilon\le .44$，Landau–Page 对 primitive conductor $q\le P$ 给至多一个异常实简单零 $\beta>1-c_L/\log P$。选 $0<c_0<\min(h,c_L/a)$，则闭带 $[1-c_0/\log X,1]$ 严格落在异常带内；唯一异常零若落入该闭带，因 $c_0<h$ 即满足 (2.16) 的严格近零阈值，且 $q\le P\le X^{.44}<X^{4/9-\varepsilon'}$（取 $\varepsilon'=10^{-3}$）；否则余支满足 (2.18)。Imprimitive 模数 $r\le P$ 的零由 primitive inducing character 继承。此处标准 Landau–Page 输入及零继承需明确列为引用事实，本项目未审其教材证明；参数条件 $a\le.44$ 亦须对实际 $P$ 上端点检查。这是一条独立异常集结论，不应和无近零分支的坏集简单相加。

在非 Theorem 2 分支，Part II §2 Theorem A / (2.10) 的主弧公式含主角色项 $\mathfrak S(m)m$ 及异常零对次级项；(2.15) 附近明确指出某些 Siegel 零情形下广义奇异级数可为 $-\mathfrak S(m)$，故不能只看主项符号。**以下是引用原文的允许预算，未由本项目逐行复证**：正常分支在 (2.18) 后以 Theorem A 与 (2.21)–(2.46) 处理；(2.21) 是主弧正性的充分条件，(2.22) 选 $P\in[X^{\vartheta+\varepsilon},X^{\vartheta+2\varepsilon}]$ 后，minor 坏集来自 (2.6)，而 (2.26)–(2.30) 丢弃 $q(\mathcal R')>X^\vartheta$ 的主弧类，给出 $O_\varepsilon(X^{1-\vartheta})$ 预算；要把 (2.22) 与 (2.6) 合并，至少需显式满足 $\vartheta+2\varepsilon\le2/5$。若由 Theorem A 产生 (2.22) 的区间，应将 Theorem A 自身参数记为 $\vartheta_A=\vartheta+2\varepsilon$、$\varepsilon_A=\varepsilon$，使其区间 $(X^{\vartheta_A-\varepsilon_A},X^{\vartheta_A})$ 变为 $(X^{\vartheta+\varepsilon},X^{\vartheta+2\varepsilon})$，并核对更强条件 $\vartheta+2\varepsilon<4/9-\varepsilon$；若还要把 (2.18) 用到实际所有 $r\le P$，则另需 $\vartheta+2\varepsilon\le4/9-\varepsilon'$（以及相应的 $\vartheta+2\varepsilon\le.44$ 约束）。不能把两处 $\vartheta$ 直接当作同一参数而省略量词。剩余类在 (2.33)–(2.46) 归约，§3–§8 的输入与 §9 的 (9.1) 完成 $S_0\le1-c_0$ 型估计。Part I §11 (11.13) 是 Siegel-zero 分支中控制 (11.12) 的初步主弧例外界 $O(X^{1+\varepsilon}/P)$，不是正常分支的通用结论。近 Siegel 零分支的主弧坏集应引用 Part I §11 (11.48) 的 $|\mathcal M|\le X^{1+9b}/P$；(11.49) 控制补集上的 $S_2^2$，(11.30)/(11.32) 控制交叉项，合成到 (11.50) 的主弧正下界（(11.50a) 才是相应的 $R_1$ 下界），而 minor 使用 (5.3)。正常分支与近零分支的预算不可机械相加；这些预算依赖的零密度定理、参数闭合和证明常数未由本项目逐步重证。

**坏集合并的严格逻辑与原文架构**：固定 block $[X/2,X]$。Part II §2 (2.21) 把非主零次级项控制归结为一个加权零和 $<1-2\varepsilon$；(2.22) 选 $P\in[X^{\vartheta+\varepsilon},X^{\vartheta+2\varepsilon}]$，并称 minor 坏集大小为 $o(X^{1-\vartheta})$。之后按异常特征导体是否整除 $C_1(\varepsilon)m$ 将 $m$ 分至多 $2^{K(\varepsilon)}$ 类；导体最小公倍数超过 $X^\vartheta$ 的类，每类至多 $O_\varepsilon(X^{1-\vartheta})$ 个目标 (2.26)–(2.30)。剩余类转成同导体范围内的准对角零和 (2.33)–(2.46)。论文 §3–§9 的依赖分层是：§4 的 Theorems E–G 明确引用 Heath–Brown/Xylouris 结果；§2 (2.14)、§5 (5.27)、§7 (7.11) 引用 Jutila/未具名的 log-free zero-density 输入；Theorems C,D,H,I,J,K,L 则是 Pintz 本文内的推导但依赖这些外部结果及 Part I。当前项目未核验上述原始结果、表格、高度延拓条件，也未逐行复核 Pintz §5–§9 的零密度、零自由区、Deuring–Heilbronn 参数和常数闭合。因此这里仅能说论文给出该参数架构，不能把它当作本项目已证明输入。上述正常分支的分类与坏集并集叙述是以同一 $P$、同一 $\mathcal R$ 对 block 内所有 $m$ 可用为前提的条件性模板；Part II Theorem A 的 $\forall m\exists P_m$ 表述本身未给固定选择，但 Part I §2 Theorem 1 存在对所有 $m\le X$ 的共同 $P$ 公式，可作为衔接候选；该定理向 Part II 当前参数窗、零高度截断和 (2.21) 的转移尚未在本项目中闭合，故目前仍不能据该模板直接声称已经得到正常分支全局坏集预算。在统一参数问题解决后，正常分支主弧 divisibility/零和坏类预算与 minor 坏集预算才可取并；其量级仍可为正幂，不代表坏集为空。近 Siegel 零分支则由 Theorem B 单独控制 $E(X)$，不能再机械叠加到另一分支。

一般而言，若 $A_X$ 是主弧控制失败集、$B_X$ 是次弧失败集、$C_X$ 是端点约定另需处理集，且在补集上同一加权表示满足 $R_1(m)+R_2(m)>0$，则该 block 中 Goldbach 异常集包含于 $A_X\cup B_X\cup C_X$，所以 $|E_X|\le |A_X|+|B_X|+|C_X|$。但具体把 (2.21) 的零和失败类转为上述 $A_X$ 时，必须沿用原文 (2.26)–(2.46) 及其零密度输入，不能只凭局部因子正性推断。

就异常量级而言，(5.2) 在 $P\asymp X^{2/5}$ 时允许 $O(X^{3/5}\log^{10}X)$ 个 minor 坏频率；close-zero 分支的 (5.3) 和主弧坏集 (11.48) 也都是异常数上界，(11.50) 则是补集上的主弧正下界而非坏集计数。Part II §2 声明总体 Theorem 1 为 $E(X)<X^{0.72}$（阈值 ineffective）；本笔记未独立重算其全部参数选择与 (2.21) 零和常数闭合，且正指数上界即使正确也不蕴含 $E(X)=0$。此外，分区计数中出现的 $O_\varepsilon(X^{0.72})$ 不能在本项目内自动改写成系数为 $1$ 的严格不等式 $E(X)<X^{0.72}$；后者应只作为 Pintz 原文 Theorem 1 的陈述引用，除非逐项核清常数、阈值和有限低端处理。因此不能把本轮文献链称作强哥德巴赫证明。

若每个 dyadic block 只有 $E_{\mathrm{block}}(Y)\le C Y^{0.72}$，则求和至多给出
\[
E(X)\le C\sum_{j\ge0}(X/2^j)^{0.72}+\text{低端项}
=\frac{C}{1-2^{-0.72}}X^{0.72}+\text{低端项},
\]
仍只是带隐常数的 $O(X^{0.72})$。只有统一的 $o(Y^{0.72})$ 或 $O(Y^{0.72-\delta})$ 才能进一步吸收常数，不能把单块 $O$ 界直接升级为全局严格系数 $1$ 的不等式。

证明全体偶数还需：把主弧正下界、次弧界、截断尾项和其他例外统一在同一 $m$ 集合上；若保留无效阈值，有限剩余范围不能自动由有限验证接上。

## 6. 精确有限循环群测试与边界

新增测试文件 `tests/test_cyclic_minor_arc.py` 使用 $\mathbb Z/4\mathbb Z$、Gaussian 整数/有理数，对 $S(z)=1+2z$ 的精确 DFT、非平凡网格子集上的平方系数与离散 CS 界进行无浮点核验；并展示频率跨度超过模数时发生混叠。该程序只核查有限循环群版本的代数/归一化，不能等同连续弧积分 $\int_{\mathfrak m_X}$，也不能验证素数指数和估计。

复现：

```text
python -m unittest discover -s tests -v
python -O -m unittest discover -s tests -v
```

已在 Python 3.11.15 下普通与 `-O` 模式各运行，两个测试模块共 10 项均通过。它们只核验有限 Q=4 循环群及系数级代数，不验证连续 minor-arc 积分或任何无穷数论估计。

## 7. 依赖表与停止条件

| 环节 | 结论/输入 | 状态 | 不能跳过的检查 |
|---|---|---|---|
| A. 固定 block | 同一 $S_X,\mathfrak m_X$ 对一个 block 内所有目标频率 | 定义要求 | 弧/权不能依目标频率分别改变后再求平方和 |
| B. Fourier 四次矩 | $\sum_{k\in\mathbb Z}|R_{2,X}(k)|^2=\int_{\mathfrak m_X}|S_X|^4$ | 已证明 | 归一化测度、频率符号、无限 Fourier 系数和 |
| C. 异常数 | $\#\{|R_2|>T\}\le T^{-2}\int_{\mathfrak m_X}|S_X|^4$ | 已证明 | 必须实际给四次矩上界；不能把目标异常预算反推当成已有估计 |
| D. 次弧输入 | Part I §5 (5.1)–(5.3) 与 II §2 (2.6) | Jina 对官方 arXiv HTML 的转录中直读定义/推导；Vaughan Lemma proof 未审 | 同 block/截断/端点；区分有无 Siegel 零两阈值 |
| D0. 零密度/零自由区输入 | II §4 Theorems E–G；Corollary 1/2；§2(2.14)、§5(5.27)、§7(7.11) 的 Jutila/零密度引用；II §5–§8 的 C,D,H,I,J,K,L | E–G 明确引用 Xylouris Thm 1 与 Heath–Brown Thm 2/4（Lemma 8.8），并要求 $q>q_0(T,\varepsilon)$；C,D,H,I,J,K,L 是依赖外引的论文内证明；Corollary 1/2 是文内数值/代数推论。§2(2.14)、§7、§8 引 Jutila 型 log-free 密度。项目未核验 HB/Xylouris/Jutila 原文、表格、高度条件及隐藏常数；[17]/[18] 证明链亦未逐行审计 | 不把论文内证明或外部结果改写成本项目已证明；逐项核对 $q,T,\varepsilon$、$q_0(T,\varepsilon)$ 和无效阈值 |
| E. 截断桥 | 同弧下积分差由 $2\sqrt{E_bE_d}+E_d=o(X/\sqrt{\log X})$ 控制 | 自主推导；常数未优化 | 需固定 $\varepsilon_0>0$，同一弧、block 和 cutoff；异常集仍保留 |
| F. 主弧正性 | 主项 $\mathfrak S(m)m$ 加异常零次级项；另有 zero-free/Siegel 分支 | 依赖 Part I Theorem 2、Theorem A 及 II §3–§9；论文链直读，项目未逐行审计 | $\delta_1$ 依赖、Theorem 2 ineffective阈值、坏集精确计数 |
| G. 全体偶数 | 主、次弧的所有坏集合并集为空 + 小范围闭合 | 未达到 | Part I Theorem 1 提供共同 $P$ 公式，但到 Part II (2.21) 零和正性、零高度截断及固定 $P$ minor 界的映射尚未核完；异常界仍增长、无效阈值不能直接闭合计算范围 |

此轮停止标准：若 Part I Theorem 1 的共同 $P$ 公式不能映射至 Part II 所需的零和正性、同弧 (2.6) 与高度/误差参数，主弧统一下界仍未证明，或主/次弧坏集并合只给 $O(X^\theta)$ 个异常（$\theta>0$），则本路线只建立异常集分析，不报告为全称结论。下一步若继续，应分别核对正常分支 §9 (9.1) 的 $S_0$ 闭合、近零分支 §11 (11.48)–(11.50) 的坏集/正下界，以及 $\vartheta+2\varepsilon\le2/5$ 等参数约束；Part I 的 Vaughan Lemma 4.10 外引证明仍待核。

## 8. §9 印刷小数的独立算术复核（非区间认证）

本节只复算 Pintz II §9 的印刷小数，未核实这些小数由 §§4–8 的零密度/导体估计推出，也不替代原文证明。

- **Case 7（(9.27)–(9.30)）**：取 $c=25/7$、$\Lambda_1=2.421$、$\lambda_1\ge .04$。由印刷值可取 $A<.86671$、$B\le1.74516$、$C=.0715$，于是
  $$A^2+C(2A+B)\le .86671^2+.0715(2\cdot.86671+1.74516)=.9999046941<.99991<1.$$
  按这些数值作为向外舍入上界，距阈值 $1$ 至少约 $9.53\times10^{-5}$；但上游 $c_i^*$、$\widetilde c_\nu$ 的定义和舍入方向尚未认证，故这里只能标为“印刷小数算术核验”。Case 7 本身也不能推出全体异常集结论。

- **Case 8 的 $\varepsilon$ 注意事项（官方 HTML §9 (9.31)–(9.37)）**：若 Theorem G 的参数确实带有固定正 $\varepsilon$，则 (9.33) 的指数应为 $\alpha=(19/21)(12/11-\varepsilon)=76/77-19\varepsilon/21$，不能无条件把它写成 $76/77$；(9.34) 相应指数也含 $\varepsilon$。因此原文打印的无 $\varepsilon$ 幂次存在“省略参数/需解释”的表述风险，仅复算 $76/77$ 与 $11/7$ 不足以认证原链。Theorem G 的陈述允许固定正 $\varepsilon$，但要求 $q>q_0(T,\varepsilon)$，且相关 Corollary 1 适用条件继承 Theorem C/D 的导体阈值和字符乘积限制。取 $\varepsilon=10^{-4}$ 时 $\alpha=2279791/2310000$、$\beta=(11/7)(12/11-\varepsilon)=119989/70000$；若将 $10.4$、$2.87$（故 $29.848=2.87\cdot10.4$）视为仍有效的上界，则 $10.4\lambda_1^\alpha<.435$ 与 $29.848\lambda_1^\beta<5\lambda_1$ 可化为整数幂比较，已有任意精度整数计算通过。但 Theorem C (4.3) 仍有 $1+C\varepsilon$ 型因子，文中未给足够信息证明该微小 $\varepsilon$ 下原印刷 $10.4$ 仍是外向上界；$q_0(T(\varepsilon),\varepsilon)$、导体高度条件和参数兼容也未被项目核实。因此这是条件性算术修补，不是原链的严格认证。
  在 $0<\lambda_1\le .04$ 下，解析部分可独立验证：$g(y)=(1-e^{-y})/y=\int_0^1e^{-ty}dt$ 递减，且 $e^{.28}>1.28>1.25$，故 $(1-e^{-7\lambda_1})/\lambda_1>5$；再结合 $e^{-50\lambda_1/7}\le e^{-7\lambda_1}$ 得 $e^{-7\lambda_1}+5\lambda_1<1$。所以 Case 8 的小数/指数算术可在保留正 $\varepsilon$ 后作条件性修补，但这不是对上游输入的区间认证。

- **Cases 1–6 汇总**：按印刷值，基值为 $0.96802180$，两项修正分别为 $0.01465568$ 与 $0.00043558$，总和 $0.98311306<.9832<.9903$。该算术与原文汇总相容，但存在一个需回查的排印/下标问题：原文 (9.25) 的数值使用 $0.0751-0.0722$，而 Lemma 6 (9.5) 的 $c_i^*$ 列表下标似不完全一致。另需核对 Lemma 6/7、Theorem I 及表格是否确实给出所需异常类数量和外向上界；当前组合只是条件性印刷算术，不是独立区间认证。

因此，Case 7 的薄余量不能单凭连续性推出严格更优的指数 $\vartheta>7/25$；要做这种改进，必须先对所有上游输入做定向区间认证并重新闭合整个 Case 1–8 参数链。当前可复核结论仍是：原文陈述 $E(X)<X^{.72}$（阈值 ineffective），本项目只完成其部分印刷数值的算术复核，未独立证明该指数闭合，更未得到 $E(X)=0$ 或强哥德巴赫猜想。

## 9. 五项未决点的并行攻克结果（2026-12-17）

本节汇总对 Theorem A 量词、Siegel 分支、Case 8 参数、严格指数和外引依赖的并行审查。状态分为“补链成立/条件性算术成立/文献未提供/项目未独立验证”；发现缺口不等于判定原论文错误。

1. **统一 $P$（未解决的文本量词卡点）**：官方 II §2 Theorem A (2.10) 原文按字面为给定每个 $m$ 后“there exists $P$”，即 $\forall m\,\exists P_m$；$\mathcal E(H,P,T,X)$ 与其中零集 $\mathcal R$ 也依赖 $P$。令 $A(P,m)$ 表示 (2.10) 适用且主弧正性成立，$B(P,m)$ 表示 $|R_{2,P}(m)|>T$。Theorem A 给 $\forall m\,\exists P\in I:A(P,m)$，而 (2.6) 只给每个固定 $P$ 的 $\#\{m:B(P,m)\}\le C(X/P)\log^{10}X$；目标却是 $\forall m\,\exists P\in I:[A(P,m)\land\neg B(P,m)]$。这两个前提逻辑上不足以推出目标：即使每个固定 $P$ 的坏目标数很少，也可能对不同 $m$ 恰好覆盖其各自的候选参数集。有限网格/取最小系数的 Parseval 只给平均平方和，连续参数积分也只给平均坏比例，未产生逐 $m$ 参数集交集。原文 (2.22) 将该 $P$ 放入指定区间并声称异常数为 $o(X^{1-\vartheta})$。本轮新直读 Part I §2 Theorem 1，发现其提供对所有 $m\le X$ 的共同 $P$ 显式公式，且 §10 对全局选择 $P$ 的论证不依赖单个 $m$；这可能正是缺失的协调机制。仍须核实 Part I 的 $P_0,\epsilon_I,\epsilon_0,H,U$ 与 Part II 的 $\vartheta,\epsilon,T$、同一素数 cutoff/弧划分及 (2.21) 之间的严格映射。因此现阶段不应再称“原文未提供统一 $P$ 机制”，而应称“已找到候选原文统一定理，项目尚未完成参数/截断转移”；既不能据此判论文错，也尚不能登记正常分支合并已完成。

2. **Theorem B/零自由区分支（标准输入可补足）**：II §2 (2.16)–(2.18) 字面没有展开 Landau–Page 论证。设实际 $P\le X^a$、$a=\vartheta+2\varepsilon\le.44$；用标准 Landau–Page 结论：对 primitive conductor $q\le P$，至多一个简单实异常零落在 $\beta>1-c_L/\log P$ 中。取 $0<c_0<\min(h,c_L/a)$，则闭区间 $[1-c_0/\log X,1]$ 严格落在该异常带内；非异常分支无实零，若异常零落入此闭区间则它满足 $\beta>1-h/\log X$，且 $q\le P\le X^{.44}<X^{4/9-10^{-3}}$，故由 Theorem B 处理。Imprimitive 特征的零继承其 primitive inducing character，故覆盖所有模数 $r\le P$。所以分支完备性可由引用 Landau–Page 补链，但需列为外部输入，并在 (2.22) 的实际上端点验证 $\vartheta+2\varepsilon\le.44$；本项目未审该定理证明，也未核实能支持此统一 $q\le P$ 形式的具体原始/教材页码。正式依赖应明列 Landau–Page 统一 conductor 版本并补确切来源；不要把未核的 Davenport Ch.14 / Iwaniec–Kowalski Ch.5 页码或定理号列为证据。Pintz II (2.18) 是其文内零自由区结论，不是 Landau–Page 的完整展开。

3. **Case 8 正 $\varepsilon$（条件性数值修补，尚非完整认证）**：Theorem G 允许固定正 $\varepsilon$，但要求 $q>q_0(T,\varepsilon)$；Corollary 1 的 $E_2=10.4$ 继承 Theorem C/D 条件，包括随 $\varepsilon$ 变化的导体阈值和字符乘积限制。且 Theorem C 的误差形式有 $(1+C\varepsilon)$，文中未给足够的 $C$ 或原始舍入余量来证明 $\varepsilon=10^{-4}$ 时 $10.4$ 仍是外向上界。若暂以 $10.4$、$2.87$ 为有效上界，则 $29.848=2.87\cdot10.4$，上述整数幂比较和单调性证明 Case 8 解析尾部成立；但这仍是条件性算术验证，不认证从零密度定理到这些常数的推导。定向计算给出的两支严格阈值为 $E_2<\min\{(87/200)25^\alpha,(500/287)25^{\beta-1}\}$，其中 $\beta-1=49989/70000$；两支数值分别约为 $10.426720220274$ 与 $17.353896738981$，故共同上限由第一支决定。尤其 α 支路为 $E_2<.435\cdot25^\alpha\approx10.42672022$；若实际误差可写成 $E_2=10.4(1+C\varepsilon)+\delta$，则还需 $10.4C\cdot10^{-4}+\delta<.435\cdot25^\alpha-10.4\approx0.02672022$，目前 $C,\delta$ 均未核实；若仅作代数阈值说明，需 $\delta<0.02672022027405142$ 且 $C<(0.02672022027405142-\delta)/0.00104$，特别在 $\delta=0$ 时 $C<25.69251949$，但原文未提供足以认证该条件的数值 $C$ 或舍入余量。可复核的有向幂次证书为：$\alpha>9869/10000$ 且 $25^{9869}87^{10000}>2080^{10000}$；$\beta>5/3$ 且 $25^8-3731^3=100651023734>0$，从而 $25^{\beta-1}>3731/625=29.848/5$。另有一个需单列的原文接口问题：官方 HTML 原始 MathML 中 Theorem G (4.15) 的零自由阈值明确为 $\Lambda(\lambda)=\min\{A=(12/11-\varepsilon)\log(1/\lambda),B=(1/3)\log\log\log q\}$，而 Case 8 (9.31) 使用 $\Lambda^*=\max\{A,3.96\}$。由 (4.15) 的 min 阈值与 Table 5 的 $3.96$ 下界，直接合并通常只给 $\lambda\ge\max\{\min(A,B),3.96\}$，不自动是 $\max\{A,3.96\}$；要推出印刷式，需例如证明 cap 不活跃 $A\le B$（等价要求 $\lambda_1\ge(\log\log q)^{-1/[3(12/11-\varepsilon)]}$）或给独立更强零自由估计。当前 §9 相邻文字仅写“by Theorem G and Table 5”，尚未找到此条件/补充界。此为精确的引用接口待核，不据此判原文错误，但 Case 8 对 θ 参数的余量使用不能视作项目已认证。相关源为官方 II §4 (4.8)–(4.15)、§9 (9.31)–(9.37)。

4. **严格 $0.72$（原文定理成立与项目独立推出须区分）**：II §1 Theorem 1 (1.9) 明确声称存在 ineffective $X_2$，当 $X>X_2$ 时 $E(X)<X^{.72}$。但 (2.26)–(2.30) 的删类计数以 $O_\varepsilon(X^{1-\vartheta})$ 逐类给出，乘有限类数后仍是 $O_\varepsilon(X^{1-\vartheta})$，不能凭隐常数推出严格系数 $1$。§9 的 $S_0<1$ 解决零和的正性，不会自动压低该计数常数；Case 7 的余量也不能不重算其余 Cases 和上游表格而推出 $\vartheta>7/25$。因此 $E(X)<X^{.72}$ 应作为 Pintz 引用定理；本项目尚未独立重建其严格系数/指数闭合。dyadic 对统一 $CY^{.72}$ 仍只给带常数的 $O(X^{.72})$。

5. **外引依赖（层级已厘清，原始核验有进展但仍不完整）**：E–G 是 II §4 明确引用的 Xylouris 与 Heath–Brown 结果/表格，要求 $q>q_0(T,\varepsilon)$；F 中 .696 到 .702 的改进归于 Xylouris。此次已读 Heath–Brown 1992 Oxford 存档 PDF 的 Theorem 2 和 Lemma 8.8：前者包含 $|t|\le1$ 下 .696 两零界及 .702 单异常特征界，Lemma 8.8 给 $(12/11-\varepsilon)\log(1/\lambda)$ 型第二零点距离，并有 $q\ge q(\varepsilon)$；但尚未复核 Heath–Brown 全部 Tables 与 Pintz 把高度扩到 $T$ 的证明。Xylouris 官方 arXiv 原文 Theorem 1.2/表格可追溯 .440 改进，但该项完整表格计算仍未重做。C,D,H,I,J,K,L 是 Pintz II 文内证明，但依赖 [17]、Heath–Brown/Graham/Halász 等；Corollary 1/2 是文内直接数值/代数推论。Jutila 型 log-free 零密度用于 (2.14)、(7.11) 等处，Pintz 未每次给出精确定理号；Jutila 期刊 PDF 为扫描版，原式尚未逐字核对，Pintz 的使用只能记为“论文转述”。Heath–Brown 1992 导言 (1.4) 转引 Jutila 的一种 log-free 估计为 $\sum_{\chi\bmod q}N(\sigma,T,\chi)\ll_\varepsilon(qT)^{(12/5+\varepsilon)(1-\sigma)}$（$T\ge1,4/5\le\sigma\le1$）；这与 Pintz (7.11) 的 $N(1-\Lambda/\mathcal L,\mathcal L,q)\ll(q\mathcal L)^{(2+\varepsilon)\Lambda/\mathcal L}$ 不可未经对照定义和参数就视为同一陈述。Jutila 原论文的该估计证明及 Pintz 从中导出 (7.11) 的具体条件仍未核。[18] Part I 的 Theorem 1/Main Lemma 1/Theorem 2 是 II Theorem A/B 的直接引用输入；Part I Lemma 4.10 的 Vaughan/Davenport ch.25 证明另未审。需避免混淆：II 文中 Davenport ch.14 是 (2.42) 的零偏移下界 $\delta\gg1/(\sqrt q\log^2q)$，不同于 Part I Lemma 4.10 所引 Davenport ch.25。稳定入口：[II](https://arxiv.org/abs/1804.09084)、[Part I](https://arxiv.org/abs/1804.05561)、[准备工作](https://arxiv.org/abs/1804.05552)、[Xylouris](https://arxiv.org/abs/0906.2749)、[Heath–Brown论文记录](https://ora.ox.ac.uk/objects/uuid:b63b8b4f-ad21-4de4-a86b-c82fdfc87997)、[Heath–Brown DOI](https://doi.org/10.1112/plms/s3-64.2.265)、[Jutila期刊页](https://journals.msp.org/mscand/article/view/1943)、[Jutila DOI](https://doi.org/10.7146/math.scand.a-11701)。特别是 Pintz II 书目把 Jutila 卷年记为 1975，而期刊正式页面和 Heath–Brown 1992 参考文献均记 Vol. 41 (1977), 45–62，且期刊页 DOI 为 10.7146/math.scand.a-11701；这是可核实的书目误记，应在项目记录中注明原文误记及更正，不应默默替换原文引文。

**本轮总体状态**：第 2 项的逻辑分支可在明列 Landau–Page 外部定理和兼容参数后补足；第 3 项只有条件性印刷算术修补；第 1、4 项仍未由本文本审计闭合；第 5 项依赖层级已查清，但原始证明与常数仍未核。整个研究记录仍不构成强哥德巴赫证明。

## 10. 可独立证明的后续局部引理：统一 dyadic 小 $o$ 求和

**命题 [已证明]**：设 $A\subset\mathbb N$，固定 $\alpha>0$，定义 $B(Y)=\#\{n\in A:Y/2<n\le Y\}$。若存在函数 $\eta(Y)\to0$（$Y\to\infty$）使对每个实 $Y\ge Y_0$ 一致有 $B(Y)\le\eta(Y)Y^\alpha$，则 $A(X):=\#\{n\in A:n\le X\}=o(X^\alpha)$。

**证明**：给任意 $\delta>0$，取 $Y_\delta$ 使 $\eta(Y)\le\delta$ 对所有 $Y\ge Y_\delta$ 成立。令 $Y_j=X/2^j$，取 $J$ 使 $Y_{J-1}\ge Y_\delta>Y_J$。半开块 $(Y_j/2,Y_j]$ 两两不交；对 $j<J$，$B(Y_j)\le\delta(X/2^j)^\alpha$。余下低端至多 $O(Y_\delta)$ 个整数，故
\[
A(X)\le\frac{\delta}{1-2^{-\alpha}}X^\alpha+O(Y_\delta).
\]
除以 $X^\alpha$ 令 $X\to\infty$，再令 $\delta\to0$，得 $A(X)=o(X^\alpha)$。\(\square\)

**关系与限制**：该引理是可独立完成的计数/分块结果，要求同一个集合 $A$ 对所有充分大尺度满足统一小 $o$。若每块只有 $CY^{.72}$，只能得 $O(X^{.72})$；Pintz (2.22) 的 minor 小 $o$ 不能在统一 $P$ 缺口未补前视为 Goldbach 全局异常集的统一 block 小 $o$。此引理不消灭异常数，也不解决 Theorem A 的 $P$ 量词。

**条件性参数压力测试 [待验证]**：候选取 $\vartheta=.281,\varepsilon=.001,\varepsilon'=.001$，则 (2.22) 的 $P$ 区间为 $[X^{.282},X^{.283}]$；外围约束 $P\le X^{2/5}$、平移后的 Theorem A 上界、$P\le X^{.44}$ 及 Theorem B conductor 上限均有指数余量。若能在此参数下重证正常分支 Cases 1–8 和统一坏集计数，使每个 block 有 $O(Y^{.719})$ 异常，再用上面的 dyadic 引理可得 $E(X)=O(X^{.719})$，进而对充分大 $X$ 有 $E(X)<X^{.72}$。目前仅外围幂次相容；统一 $P$、Case 7 薄余量和上游常数都未闭合，因此这只是下一轮的可证伪压力测试，不是指数改进。

## 11. 新增的局部协调与正余量结果（2026-12-17）

### 11.1 (2.21) 的零和判据对 $P$ 单调，但不自动延伸 (2.10)

Pintz II §2 Theorem A (官方 HTML [arXiv:1804.09084v2](https://arxiv.org/html/1804.09084v2)) 先要求 $0<\varepsilon<\varepsilon_0$、$\varepsilon<\vartheta<4/9-\varepsilon$；原句量词是：对每个偶数 $m\in[X/2,X]$，分别存在 $P\in(X^{\vartheta-\varepsilon},X^\vartheta)$ 使 (2.10) 成立；其误差印为 $O(Xe^{-cH}+X/\sqrt T+X^{1-\varepsilon})$，异常零集合依赖 conductor 截断 $r\le P$。同节 (2.6) 则固定 $P\le X^{2/5}$ 后控制 minor 坏目标数。下述单调性仅研究零和条件，不改变这些不同量词。固定 $X,H,T,\eta,C(\eta)$。令 $\mathcal E_P$ 为 (2.7) 中 conductor $r\le P$ 的广义异常零集合；对每个目标偶数 $m$，令 $D_m$ 为满足 (2.13) 的有序零对。因 (2.13) 的整除及 conductor 乘积条件对 $P$ 不变，若 $P\le P'$ 则 $\mathcal E_P\subseteq\mathcal E_{P'}$，并有
\[
W_m(P):=\sum_{(\rho_i,\rho_j)\in D_m\cap(\mathcal E_P^2\setminus\{(1,1)\})}
X^{-\delta_i-\delta_j}
\le W_m(P').
\]
权重非负，故单调性严格成立。于是若对每个 $m$ 已知存在 $P_m\in(P_-,P_+)$ 使 $W_m(P_m)<1-2\varepsilon$，则共同较小端点 $P_-$ 也满足所有 $m$ 的该**零和不等式**。这局部消除了“仅 (2.21) 是否可固定到 $P_-$”的疑问。

**限制及新来源候选**：单凭 $W_m(P)$ 单调性，不能推出 Part II 显式公式 (2.10) 在 $P_-$ 对所有 $m$ 成立；公式及误差依赖 $\mathcal E(H,P,T,X)$，且不能仅凭 Part II Theorem A 的存在性句法默认其正性前提与 $W_m(P_m)<1-2\varepsilon$ 完全相同。不过 Part I §2 Theorem 1 是更强的原文候选：给定 $P_0\le X^{4/9-\eta_0}$，选共同 $P\in[P_0X^{-\epsilon_I},P_0]$，显式公式对所有 $m\le X$ 同时成立。其 §10 证明通过统一选 $P$ 控制异常零对的导体最小公倍数及高度，而非逐目标择参。故后续最小任务转为核实该定理的共同 $P$ 能否嵌入目标 Part II 参数窗、以及将全高度公式截到 $|\gamma|\le T$ 后的统一误差和零和正性条件；若映射成立，固定该 $P$ 后可用 (2.6) 计数。

### 11.2 Case 7 在冻结印刷 $B,C$ 时不支持 $\vartheta=.281$

设 $w=1/\vartheta$。Case 7 的主项上界为
\[
A(w)=e^{-.04w}-e^{-2.421w},\qquad S\le A(w)^2+C(w)(2A(w)+B(w)),
\]
其中 $B(w)=\sum b_i(w)$、$C(w)=\max_i b_i(w)$，依赖权重及上游零计数。原文在 $w_0=25/7$ 给 $B(w_0)<1.74516$、$C(w_0)<.0715$、$A(w_0)<.86671$。候选 $\vartheta=.281$ 对应 $w=1/.281\approx3.5587188612<w_0$，$A(w)\approx.867137477$。把原印刷 $B,C$ 冻结不变是诊断，得 $S\approx1.000707>1$，不能沿用原数字；但本轮已从官方 II §9 (9.6)、Corollary 1 的 $E_1=15.6$ 取得一个可迁移的**总和界**：因 $b_i(w)=w\int_{\Lambda_1}^H N_i(\lambda)e^{-w\lambda}d\lambda$，对 $w\ge8/3$ 可将核拆成 $e^{-(w-8/3)\lambda}e^{-(8/3)\lambda}$，并用 $\lambda\ge\Lambda_1$ 提出 $e^{-(w-8/3)\Lambda_1}$；配合 (9.6) 对余下的 $8/3$ 权重和界，得到
\[
B(w)\le15.6e^{-(w-8/3)\Lambda_1}.
\]
在 $w=1/.281,\Lambda_1=2.421$ 时，右侧约为 $1.799686623$。这是对 $B$ 的可迁移上界，不是对 $C$ 的界。以 $\bar B=1.799686623$ 代入 (9.4)，在 $A=.867137477020$ 下需逐类上界 $C(1/.281)<(1-A^2)/(2A+\bar B)\approx.07019674395$；若错误冻结 $C=.0715$ 而用此 $\bar B$，则 $S\approx1.004605657>1$。因此新界量化了总和项，但尚未打通 Case 7，瓶颈集中到 $\max_i b_i(w)$ 的逐类认证。

严格可代入的通过条件是给出认证上界 $\bar B_\vartheta\ge B(1/\vartheta)$、$\bar C_\vartheta\ge C(1/\vartheta)$ 并证明
\[
\bar C_\vartheta(2\bar A_\vartheta+\bar B_\vartheta)<1-\bar A_\vartheta^2,
\quad \bar A_\vartheta=e^{-.04/\vartheta}-e^{-2.421/\vartheta}.
\]
等价地 $\bar C_\vartheta<(1-\bar A_\vartheta^2)/(2\bar A_\vartheta+\bar B_\vartheta)$。目前缺的正是扰动后 $B,C$ 的上游统一界；故 .281 路径尚未通过 Case 7。

作为**仅冻结 $B=1.74516$ 的诊断**，把 $A(1/.281)\approx .867137477020$ 代入阈值，需 $C<(1-A^2)/(2A+B)\approx .071296805149$；而冻结 $C=.0715$ 高出约 $.000203194851$。这量化了在错误沿用原 $B$ 时需要的 $C$ 改善幅度。反向地，若只冻结 $C=.0715$，通过条件要求 $B<(1-A^2)/.0715-2A\approx1.73527184242$，相对印刷 $1.74516$ 约需收紧 $.00988815758$。两种计算均只冻结另一项作诊断，不是对真实 $B(1/.281),C(1/.281)$ 的上界或证明。

### 11.3 同 block 加权余量推出纯素数表示的代数桥

令 $Y\ge2$ 为整数，$N\in[Y,2Y]$ 为偶数，$\Lambda(1)=0$，定义 $S_Y(\alpha)=\sum_{n\le2Y}\Lambda(n)e(n\alpha)$，并取对该整个区间共同固定的可测划分 $[0,1)=\mathfrak M_Y\sqcup\mathfrak m_Y$。令
\[
I_M(N)=\int_{\mathfrak M_Y}S_Y(\alpha)^2e(-N\alpha)d\alpha,\quad
I_m(N)=\int_{\mathfrak m_Y}S_Y(\alpha)^2e(-N\alpha)d\alpha.
\]
令 $K(Y)=\lfloor\sqrt{2Y}\rfloor\lfloor\log_2(2Y)\rfloor$，$Q(Y)=2K(Y)(\log(2Y))^2$，其中未标底数的 $\log$ 均为自然对数。素数幂 $p^k\le2Y$、$k\ge2$ 的个数至多 $K(Y)$：指数 $2\le k\le\lfloor\log_2(2Y)\rfloor$，每个 $k$ 的底数不超过 $\sqrt{2Y}$。完整加权卷积
\[
W(N)=\sum_{n=1}^{N-1}\Lambda(n)\Lambda(N-n)
=\int_0^1S_Y(\alpha)^2e(-N\alpha)d\alpha
=I_M(N)+I_m(N)
\]
为实非负。纯素数有序表示和 $G(N)=\sum_{p+q=N}\log p\log q$ 满足 $0\le W(N)-G(N)\le Q(Y)$：被删项至少一端是严格素数幂；两端的候选位置总数不超过 $2K(Y)$，每项权重不超过 $\log^2(2Y)$。因此若对 block 内每个偶数 $N$ 有共同的主/次弧界
\[
\operatorname{Re}I_M(N)\ge B_Y(N),\qquad |I_m(N)|\le U_Y(N),\qquad
B_Y(N)-U_Y(N)>Q(Y),
\]
则 $W(N)>Q(Y)\ge W(N)-G(N)$，从而 $G(N)>0$，即 $N$ 有素数表示。这是**已证明的代数桥**，输入的逐点弧估计未由本引理提供。

若使用截断 $S_{Y_1,2Y}=\sum_{Y_1<n\le2Y}\Lambda(n)e(n\alpha)$，则遗漏的低端卷积非负且不超过 $2\lfloor Y_1\rfloor\log^2(2Y)$；当 $Y_1$ 恰为整数，端点 $n=Y_1$ 因 strict $>$ 也应计入遗漏。故截断版充分条件必须把该尾项加入正余量需求。若使用的是纯素数截断和，则还需另证明它与完整 $\Lambda$ 卷积的差，不能直接套用此结论。

**与 Pintz 链的差距**：本桥要求对 block 内每个 $N$ 的同一弧划分、主弧统一正余量、minor 绝对界，并超出素数幂扣除量；Pintz (2.6) 是“大多数目标”的 minor 界，Theorem A 存在参数且异常零输入仍需核验。因此该代数引理没有单独证明任何新偶数表示。

### 11.4 存在参数到固定参数的条件性 Fubini 桥

以下给出一个**新的条件性替代方案**，只解决“逐目标选择参数”与“固定参数异常集”之间的抽象计数协调，不自动满足 Pintz 链的主弧公式假设。固定一个给定 block 内的有限目标集 $M$；对每个参数 $t$，minor 界和主弧公式必须使用对该整个 $M$ 共同的弧划分与完整 $\Lambda$ 权。再固定 $0<P_0\le P_1$ 的参数区间 $J=[\log P_0,\log P_1]$，其测度指 $t=\log P$ 上的 Lebesgue 长度。令可测集 $A_m\subset J$ 表示目标 $m$ 的主弧公式/正余量确实有效的参数，令 $B(t)=\{m\in M:|R_{2,e^t}(m)|>T\}$ 为固定 $P=e^t$ 时的 minor 坏目标。假设：

1. 所有 $A_m$ 可测，且对每个 $m$ 有 $|A_m|\ge\delta_X>0$；
2. $B(t)$ 联合可测，并对几乎处处 $t\in J$ 有统一固定参数估计 $|B(t)|\le C(X/e^t)(\log X)^{10}$，常数 $C$ 不依赖 $t$；
3. 对 $t\in A_m$ 且 $m\notin B(t)$，在同一 cutoff、该 $t$ 下对 block 共同固定的弧划分和完整 $\Lambda$ 权中，主弧下界减去由 $m\notin B(t)$ 保证的 minor 绝对值上界，严格超过素数幂尾项 $Q(Y)$（若用截断和，还须超过 §11.3 的低端遗漏尾项）；并且 $m$ 满足 §11.3 的目标范围，于是可由该引理推出**纯素数表示**。仅推出完整 $\Lambda$ 加权卷积正不够。

定义全坏目标集 $F=\{m\in M:|\{t\in A_m:m\notin B(t)\}|=0\}$，即主弧候选参数中几乎处处都落入 minor 坏集的目标。联合可测性与 $M$ 有限保证以下积分可用。由 Tonelli/Fubini 与指示函数双计数，
\[
|F|\delta_X\le\sum_{m\in F}|A_m|\le\int_J|B(t)|\,dt
\le C X(\log X)^{10}\left(\frac1{P_0}-\frac1{P_1}\right)
\le \frac{CX}{P_0}(\log X)^{10}.
\]
特别地，若 $P_0\ge X^{\vartheta+\varepsilon}$，则
\[
|F|\ll \frac{X^{1-\vartheta-\varepsilon}(\log X)^{10}}{\delta_X}.
\]
要得到 $|F|=o(X^{1-\vartheta})$，一个充分条件是 $\delta_X/(X^{-\varepsilon}(\log X)^{10})\to\infty$；常数宽候选集只是此条件的强特例。参数试点 $\vartheta=.281,\varepsilon=.001$ 时，(2.22) 窗口为 $[X^{.282},X^{.283}]$；对应 Theorem A 参数平移 $\vartheta_A=.283,\varepsilon_A=.001$，确有 $\varepsilon_A<\vartheta_A<4/9-\varepsilon_A$，而 minor 约束 $P\le X^{2/5}$ 也有余量。取 $P_0=X^{.282}$ 后，Fubini 界为 $|F|\ll X^{.718}(\log X)^{10}/\delta_X$；为 $o(X^{.719})$ 仍需 $\delta_X/(X^{-.001}(\log X)^{10})\to\infty$。候选窗宽虽为 $.001\log X$，Theorem A 仅给区间内存在一个 $P_m$，且 $W_m(P)$ 单调最多将零和条件延展至 $P_m$ 以下；$\log(P_m/P_0)$ 可任意小，显式公式/误差是否在低端仍有效也未得证。故外围指数相容不能提供 Fubini 所需宽度。对任意 $m\notin F$，good 参数集合 $\{t\in A_m:m\notin B(t)\}$ 有正测度，特别非空；由假设 3，该目标有纯素数表示。因此 block 内 Goldbach 异常目标包含于 $F$。这是计数上的严格条件性充分结论，但核心的统一候选集宽度、可测性、(2.6) 对连续参数的统一常数以及主弧公式对所有 $A_m$ 内点有效，均尚未从 Theorem A 推出。

**为何单点存在性不够**：在纯抽象集合模型中 $J$ 分成 $|M|$ 个互不相交半开小区间 $J_m$（端点归属任取，不影响测度），令 $A_m=J_m$，且每个 $t\in J_m$ 只把目标 $m$ 放入 $B(t)$。每个固定 $t$ 仅有一个 minor 坏目标，但每个目标的所有主弧候选参数仍全是 minor 坏点，故 $F=M$。该反例只是抽象集合模型，不是对 Pintz Theorem A 或 (2.6) 的反例。因而单点 $\forall m\,\exists t\in A_m$，即使结合很小的逐 slice 坏集，也不能替代正测度/统一宽度假设。有限网格/对参数求并也同样需要候选集稳定半径或显式有限覆盖；连续 P 集合的可数性并不能提供这种鲁棒性。

因此下一步首先核验 Part I §2 Theorem 1 是否能提供路径 (i) 所需的共同 $P$ 公式；若参数/截断映射失败，仍可尝试 (ii) 主弧候选集有统一 $\log P$ 测度下界并验证上述三项假设，或 (iii) 直接证明“对所有主弧合格参数 minor 都失败”的目标集合很小（比固定 $P$ 的 (2.6) 更强）。当前 §11.4 仅给条件桥，尚无可用的候选集宽度，故没有由此得到新的 Goldbach 异常集界。

### 11.5 Part I 的共同参数定理：统一 $P$ 缺口的原文候选修补

直接核对 Pintz Part I 官方 HTML [arXiv:1804.05561v1, §2](https://arxiv.org/html/1804.05561v1#S2)。在其 (2.8)–(2.9) 后，Theorem 1 的陈述为：对其参数 $\epsilon_I>0$，若 $P_0\le X^{4/9-\epsilon_I}$，可选一个共同 $P\in[P_0X^{-\epsilon_I},P_0]$；接着明确说对**所有** $m\le X$ 有 (2.10)–(2.11) 显式公式。该定理前文另说明其余常数及 $\epsilon_0$ 可依一个正的上端余量参数 $\eta_0$ 选取；参数命名与依赖应以原文定理句为准，不能把窗口宽度和上界条件视为两个任意独立参数。公式异常零集合按 (2.8) 由 conductor $r\le P$、$\beta\ge1-H/\log X$、$|\gamma|\le\sqrt X$ 定义，误差为 $O_{\epsilon_I}(\mathfrak S(m)Xe^{-c_{\epsilon_I}H})+O_{\epsilon_I}(X^{1-\epsilon_0})$（Twin-prime公式类似）。这不是“Part II 的逐 $m$ 存在 $P$ 被误读为对任意 $P$ 成立”；而是 Part I 另有一个确实统一于 $m$ 的共同参数定理。

Part I §10 (10.5)–(10.6) 构造同一个 $P$，其选择条件涉及异常零对导体最小公倍数、零高度等，不含目标 $m$；异常零的起始高度上限由 §2 (2.8) 给为 $|\gamma|\le\sqrt X$。§10 (10.22)–(10.24) 扩展积分并写出主弧公式；(10.25) 给伽马商界，(10.26)–(10.27) 进一步截到 $|\gamma|\le T_0$、$[r_\nu,r_\mu]\le P$ 的零对，余项为 $O(\mathfrak S(m)X/\sqrt{T_0})+O(X^{1-\epsilon_0/2})$。§10 末称 (10.24),(10.27) 推出 Theorem 1。原文入口可追溯，上述量词为已直读；本项目尚未独立复核 §10 的全部技术证明。

对本项目目标窗有一个指数层面的兼容试构造。设 Part II 参数为 $\vartheta_{II},\epsilon_{II}$，取
\[
P_0=(1-1/\log X)X^{\vartheta_{II}+2\epsilon_{II}},\qquad 0<\epsilon_I<\epsilon_{II}.
\]
当 $X$ 充分大，Part I 所选 $P\le P_0<X^{\vartheta_{II}+2\epsilon_{II}}$，且
\[
P\ge P_0X^{-\epsilon_I}
>(1-o(1))X^{\vartheta_{II}+2\epsilon_{II}-\epsilon_I}
>X^{\vartheta_{II}+\epsilon_{II}},
\]
所以其共同 $P$ 落在 Part II (2.22) 需要的开区间内。以 $\vartheta_{II}=.281,\epsilon_{II}=.001$ 为例，可取任意固定 $0<\epsilon_I<.001$；$P_0$ 的指数约为 $.283$，且当 $X$ 充分大时满足 Part I Theorem 1 的 $P_0\le X^{4/9-\epsilon_I}$，并满足 minor 条件 $P\le X^{2/5}$。这只证明 $P$ 的外围指数/区间包含，不完成 cutoff 兼容。更具体地，Part I §10 (10.6) 为该共同选参取 $\epsilon_0=\epsilon_I/[10(M+1)^2]$。若把 II (2.22) 的窗口宽度记为 $\epsilon_{\rm out}$，完整嵌入要求 $\epsilon_I<\epsilon_{\rm out}$，于是此选参给 $\epsilon_0<\epsilon_{\rm out}$；而若再直接套 Part II Theorem A 并将其公式参数同设为 $\epsilon_{\rm out}$，Theorem A 要求 $\epsilon_{\rm out}<\epsilon_0$，二者冲突。这否定的是“同一 $\epsilon$、同一 cutoff、直接援引 Theorem A”的简单参数映射，不是否定共同 $P$ 本身或另行重证的可能。

仍须逐项核验的实质点：

1. Part I theorem 的 $X_1=X^{1-\epsilon_0}$、素数和、主弧/次弧划分与 Part II (2.6)/(2.10)/(2.21) 是否完全同约定，尤其端点和 $m$ 范围；若定理实际沿用 $m\ge\mathcal L X_1$，需检查固定 $\epsilon_0>0$ 时该下端最终低于 $X/2$；
2. Part I §10 (10.25)–(10.27) 的直接截断式只保留 $|\gamma_\nu|,|\gamma_\mu|\le T_0$ 且 $[r_\nu,r_\mu]\le P$ 的零对，且尾项带 $\mathfrak S(m)X/\sqrt{T_0}$，所以不能直接等同 II 的全 $\mathcal E_T^2$ 和或绝对误差。但 §11.6 已从 Part I Theorem 1 的全 $\mathcal E^2$ 公式另行证明：直接删去高零对可得完整 $\mathcal E_T^2$ 的统一相对公式，无 LCM 限制，尾项 $O_H(\mathfrak S(m)X/\sqrt T)$ 经 $\mathfrak S(m)m$ 归一化后为 $O_H(T^{-1/2})$。故 LCM 集合差异不再是不可避免的障碍；剩余是将该相对公式接入后续正性/异常集估计。
3. §11.6 已直接处理 Part I 全公式余项的相对主尺度归一化：偶数 $m$ 时 $\mathfrak S(m)\ge2C_2$，因此归一化误差为 $O(e^{-c_{\epsilon_I}H})+O_H(T^{-1/2})+O(X^{-\epsilon_0})$，不必把它逐项强行写成 Part II 印出的绝对误差。HTML 原始 MathML 已确认全高度公式原式是 $X^{1-\epsilon_0}$，而非线性转录易误读的 $X_1^{1-\epsilon_0}$。仍须验证该相对误差足以驱动后续同一零集上的 (2.21) 与坏类计数；若坚持原样引用 Part II Theorem A，则还会遇到其 $\varepsilon<\epsilon_0$ 与 Part I §10 选参之间的冲突。
4. Part II §2 在 (2.10)–(2.13) 后明言该显式公式“follows from Theorem 1 and Main Lemma 1 in part I”；(2.10) 印刷误差为 $O(Xe^{-cH}+X/\sqrt T+X^{1-\varepsilon})$，(2.11) 给 $|\mathfrak S(\chi_i,\chi_j,m)|\le\mathfrak S(m)$，(2.12)–(2.13) 筛选小奇异级数和导体/字符乘积条件。§11.6 现在给出不经过 (10.27)、直接由 Part I 全公式推出全 $\mathcal E_T^2$ 共同相对公式的局部证明，故 $[r_i,r_j]>P$ 集合差已处理到相对误差层面。剩余关键核验转为：Part II 正常分支以 $\mathcal E_T\times\mathcal E_T$ 定义的星号零和及 (2.23)–(2.46)，以及 Case 1–8 的零密度界，能否在该共同 $P$ 与相对误差下成立，且不暗中要求对每个 $m$ 重新选 $P$。

若上述转移成立，则可先由 Part I 选择一个对 block 所有 $m$ 通用的 $P$，再对同一弧集应用 Part II (2.6) 的固定参数 minor 坏集计数；Part II 自己指出 (2.10) 源自 Part I Theorem 1 与 Main Lemma 1，故这条转移路线并非纯猜测。但共同公式并不自动给出 Part II 所需的 $W_m(P)<1-2\varepsilon$ 零和正性，也不自动使误差/零集和参数对上。在逐项映射完成以前，只应标记为**有强原文候选、参数兼容待核**，不能宣告统一 $P$ 问题或正常分支主次弧并集已经解决。

### 11.6 从 Part I 全公式截取无 LCM 限制的有限高度和

**条件性局部引理 [已证明，依赖 Part I 明确引用输入]**。固定 Part I Theorem 1 所选的共同 $P$、$H$ 及其它参数。令 $\mathcal E$ 为 Part I (2.8) 的全异常零集合（$r\le P,\ 1-\beta\le H/\log X,\ |\gamma|\le\sqrt X$），令 $\mathcal E_T=\{\rho\in\mathcal E:|\gamma|\le T\}$，其中 $1\le T\le\sqrt X$。则 Part I Theorem 1 的公式可改写为对所有目标 $m$ 同时成立的有限高度式
\[
R_1(m)=\sum_{(\rho_i,\chi_i)\in\mathcal E_T}\sum_{(\rho_j,\chi_j)\in\mathcal E_T}
A(\rho_i)A(\rho_j)\mathfrak S(\chi_i,\chi_j,m)
\frac{\Gamma(\rho_i)\Gamma(\rho_j)}{\Gamma(\rho_i+\rho_j)}m^{\rho_i+\rho_j-1}
+O_{H,\epsilon_I,\eta_0}\!\left(\mathfrak S(m)\frac{X}{\sqrt T}\right)
+O_{\epsilon_I}\!\left(\mathfrak S(m)Xe^{-c_{\epsilon_I}H}+X^{1-\epsilon_0}\right).
\]
这里 $\mathcal E_T^2$ **没有** $[r_i,r_j]\le P$ 附加条件；这与直接使用 Part I §10 (10.27) 不同。

**证明**：Part I Theorem 1 全公式的双和本来遍历 $\mathcal E^2$。Part I §10 (10.3) 给异常零个数 $K_H\ll e^{3H}$（$H$ 固定时不依赖 $X,m$）；Main Lemma (1.20) 给 $|\mathfrak S(\chi_i,\chi_j,m)|\le\mathfrak S(m)$；(10.25) 给伽马商 $\ll(\max(|\gamma_i|,|\gamma_j|))^{-1/2}$。在删去至少一个高度 $>T$ 的零对上，该因子 $\ll T^{-1/2}$；又 $\beta_i,\beta_j\le1$，故 $m^{\beta_i+\beta_j-1}\le m\le X$。零对数至多 $K_H^2$，于是全删项绝对值总和 $\ll_{H,\epsilon_I,\eta_0}\mathfrak S(m)X/\sqrt T$，界对所有 $m$ 一致。再加 Theorem 1 原有误差即得。注意 (10.25)–(10.27) 直接截尾时出现 $[r_i,r_j]\le P$，本引理绕开它是因为从 Theorem 1 的**全 $\mathcal E^2$ 公式**删高零，而非把 (10.27) 的受限求和误当成全求和。\(\square\)

若 $m$ 是偶数，则由 (2.9) 的 Euler 乘积
\[
\mathfrak S(m)=2C_2\prod_{\substack{p\mid m\\p>2}}\frac{p-1}{p-2}\ge2C_2>0,
\]
故将上式除以 $\mathfrak S(m)m$ 后，余项归一化为
\[
O_H(T^{-1/2})+O_{\epsilon_I}(e^{-c_{\epsilon_I}H})+O_{\epsilon_I,C_2}(X^{-\epsilon_0}).
\]
先取 $H$ 大，再取 $T$ 大（固定 $T$ 后令 $X$ 足够大使 $T\le\sqrt X$），可以把这些误差压到任意预先指定的小常数。此为相对主尺度的全 $\mathcal E_T^2$ 公式，故原则上可供应 Part II (2.21) 的零对求和入口，不要求误差逐字匹配 Part II 印出的无 $\mathfrak S(m)$ 绝对误差。

**尚未闭合的接口**：此局部引理修复了 LCM>$P$ 项“无法截取”的集合障碍，但不等于 Part II 全链证明。还须确认 (i) Part II 的 $\mathcal E_T$、截断素数和、弧集及端点与这里一致；(ii) §3–§9 的坏类零密度界/Case 1–8 可用此共同 $P$ 和相对误差，并不使用 Theorem A 某个目标专属的额外条件；(iii) 若坚持直接应用 Part II Theorem A，Part I §10 的 $\epsilon_0=\epsilon_I/[10(M+1)^2]$ 与嵌入外层宽度 $\epsilon_{\rm out}$ 窗所需 $\epsilon_I<\epsilon_{\rm out}$，会和 Theorem A 的 $\epsilon_{\rm out}<\epsilon_0$ 冲突。§11.6 的相对公式可避开“误差必须有 II 指定绝对幂次”的要求，但不能自行解除该参数冲突；替代路线是不用 Theorem A 的该参数化，直接用相对误差重建 (2.21) 的零和正性和后续 Case 估计，并核定这些估计在共同 $P$ 与 Part I cutoff 下成立。故本引理只把 LCM 截断这一项从未解列表中移除，参数与正性全链仍未完成。

### 11.7 星号零和到统一主弧正下界的归一化引理

给定一个 block $m\in[X/2,X]$ 内共同固定的 $P,H,T$ 和 $\mathcal E_T$，设 $K_*$ 是该共同异常集的统一零数上界，即 $K_*\ge|\mathcal E_T|$。定义 Part II (2.21) 的星号和
\[
W_m=\sum_{\substack{(\rho_i,\rho_j)\in\mathcal E_T^2\setminus\{(1,1)\}\\(2.13)\text{ 成立}}}X^{-\delta_i-\delta_j}.
\]
设 Main Lemma 的系数界对所有该共同集合中的字符对成立：除去主极点对 $(1,1)$ 后的非星号对有 $|\mathfrak S(\chi_i,\chi_j,m)|\le\eta_*$，全部对有 $|\mathfrak S(\chi_i,\chi_j,m)|\le\mathfrak S(m)$。令 $s_*=2C_2$，并取 $0<\kappa<1/8$。如果统一于 block 全体 $m$ 有
\[
W_m\le1-4\kappa,\qquad \frac{K_*^2\eta_*}{s_*}\le\frac{\kappa}{2},
\]
且 §11.6 的有限高度主弧公式余项满足
\[
|\mathrm{Err}(m)|\le\kappa\,\mathfrak S(m)m\quad\text{对 block 内所有 }m\text{ 一致},
\]
则当 $X$ 足够大（固定 $H$）时，对 block 内所有偶数 $m$ 同时有
\[
\operatorname{Re}R_1(m)\ge\kappa\,\mathfrak S(m)m>0.
\]

**证明**：$(1,1)$ 主极点项恰为 $\mathfrak S(m)m$。其余星号项除以 $\mathfrak S(m)m$ 后的绝对值不超过
\[
\left(1+O\!\left(\frac H{\log X}\right)\right)
\sum_{\text{star}}X^{-\delta_i-\delta_j}
=\left(1+O\!\left(\frac H{\log X}\right)\right)W_m.
\]
这里用 Beta 积分给 $|\Gamma(\rho_i)\Gamma(\rho_j)/\Gamma(\rho_i+\rho_j)|\le B(\beta_i,\beta_j)=1+O(H/\log X)$，以及 $m^{-D}\le(1+O(H/\log X))X^{-D}$，$D=\delta_i+\delta_j\le2H/\log X$。$X$ 大到使总因子至多 $1+\kappa$ 后，星号贡献至多 $(1+\kappa)(1-4\kappa)\le1-3\kappa$。非星号项至多 $K_T^2$ 个，归一化后每项不超过 $(1+O(H/\log X))\eta_*/s_*$；再取 $X$ 大，使其总和至多 $\kappa$。最后扣除公式余项 $\kappa$，得到下界 $1-(1-3\kappa)-\kappa-\kappa=\kappa$。全程常数与条件对 $m$ 一致。\(\square\)

与 Part II 原文参数接轨时固定其选择 $\eta=\varepsilon/K^2$（$K$ 是该证明对同一共同零集使用的有效统一零数上界），并且 $W_m$ 必须按该同一 $\eta$ 定义和验证，不能事后改阈值。此时非星号归一化总和 $\nu\le K^2\eta/s_*=\varepsilon/s_*<\varepsilon$，因为 Euler 乘积 $C_2=\prod_{p>2}(1-(p-1)^{-2})>1/2$（它是 $\prod_{n=2}^\infty(1-n^{-2})=1/2$ 的子乘积），所以 $s_*=2C_2>1$。若同一星号和满足 $W_m\le1-2\varepsilon$，取 $X$ 大使 Beta 与 $m/X$ 的合并膨胀因子至多 $1+\varepsilon/4$，则全部次级项归一化不超过 $(1+\varepsilon/4)(1-\varepsilon)\le1-3\varepsilon/4$。若再使 §11.6 公式误差至多 $(\varepsilon/4)\mathfrak S(m)m$，主极点扣除这些误差后仍有 $\operatorname{Re}R_1(m)\ge(\varepsilon/2)\mathfrak S(m)m$。这给出与 II 标准阈值匹配的明确充分条件，而不改变 $\eta$。§11.6 的相对误差允许先固定 $H$ 大、再取固定 $T$ 足够大、最后令 $X$ 充分大以满足该余项前提。因此本引理给出一条**不必直接援引 Part II Theorem A 的 $\varepsilon<\epsilon_0$ 参数化**的条件性桥：若能够在该共同 $P$ 上证明 (2.21) 的星号和界及非星号系数界，就得到 block 统一主弧正性。但它不估计 $W_m$，不提供 (2.23)–(2.46) 的零密度/异常类预算，也不控制 minor 坏集；这些仍须独立核验和证明。新增 `tests/test_conditional_bridges.py` 仅用有理数检查此余量预算、有限 toy 零对截断的集合逻辑和 cutoff 参数冲突；这不是对 Gamma 界、零密度输入或 Goldbach 表示的验证。

### 11.8 Part II 正常分支零集分组不重新择取 $P$

本轮对 Pintz II 官方 HTML v2 §2 (2.23)–(2.46) 作结构核查。给定一个共同固定的有限异常零集合 $\mathcal R\subseteq\mathcal E_T$ 后：

1. (2.23) 以零点总数上界固定 $K(\varepsilon)$；若沿用 Part I 全高度起始集合，可用 §10 (10.3) 的 $K_H\ll e^{3H}$ 作为统一上界，而不只引用 II (2.14) 的 $K\ll e^{2H}$ 转述。
2. (2.24)–(2.25) 固定 $\eta=\varepsilon/K^2(\varepsilon)$ 和 $C(\eta)=C_1(\varepsilon)$；不满足 (2.13) 的对由每项 $\le\eta$ 和总对数 $\le K^2$ 控制。这些都是对固定集合 $\mathcal R$ 的计数。
3. (2.26) 按每个整数 $m$ 的导体可整除模式，将目标分至多 $2^K$ 个 pattern。(2.27)–(2.30) 对固定 pattern 取导体最小公倍数 $q(\mathcal R')$，删除 $q>X^\vartheta$ 的类并计数。这是对 $m$ 分组，不是对 $m$ 重新选择 $P$。
4. 剩余 $q\le X^\vartheta$ 时，(2.31)–(2.35) 将星号和控制转成同一固定 $\mathcal R$ 上的 $S_0$ 界；(2.36)–(2.46) 再做共轭准对角等价类、Davenport 实零下界和各类零密度计数。逐式结构中未发现“对目标 $m$ 重新选 $P$”的步骤。

**可确认的最大结论**：一旦有共同固定的 $P,\mathcal E_T$，(2.23)–(2.46) 的有限分组/条件计数框架本身可在该集合上运行；它没有字面上的逐目标重选 $P$。这使 §11.6–§11.7 的共同零集桥与后续框架在量词结构上相容。但这不是正常分支已闭合：必须对该实际共同 $\mathcal E_T$、Part I cutoff 和目标参数证明 (2.21) 的星号和及所有 $S_0$/Case 1–8 界，并核对 §3–§9 零密度与外部输入没有依赖不同的 $P,H,T,\epsilon_0$；Davenport 与 Jutila/HB/Xylouris 输入也仍须核条件。故仅把“后续按 $m$ 重选 $P$”从未解项移除，实际均匀估计仍待完成。

### 11.9 固定有限零集的 divisibility-pattern 计数引理（有限自足版本）

本小节只形式化固定有限零集上的整除模式，不复现 Pintz 的常数、零密度估计或 $S_0$ 界。设
\[
 \mathcal R=\{(\rho_i,\chi_i):1\le i\le K\}
\]
是一个已经固定的有限集合；记 $r_i=\cond(\chi_i)\in\mathbb N$。对有限整数目标集
$\mathcal M\subseteq[X/2,X]\cap\mathbb Z$，定义
\[
 I(m):=\{i\in\{1,\ldots,K\}:r_i\mid m\},\qquad m\in\mathcal M.
\]

**引理（固定零集 pattern 分组；有限组合事实）。**

1. 每个 $m\in\mathcal M$ 有唯一模式 $I(m)$，因而
   \[
   \mathcal M=\bigsqcup_{A\subseteq\{1,\ldots,K\}}\mathcal M_A,
   \qquad \mathcal M_A:=\{m\in\mathcal M:I(m)=A\},
   \]
   是至多 $2^K$ 个互不相交类的并。某些模式可以为空；导体重复也不破坏按索引定义的唯一模式。
2. 对 $A\subseteq\{1,\ldots,K\}$ 令
   \[
   q_A:=\operatorname{lcm}\{r_i:i\in A\},\qquad q_\varnothing:=1.
   \]
   则 $m\in\mathcal M_A$ 必满足 $q_A\mid m$，并且还必须满足 $r_j\nmid m$（$j\notin A$）。所以 $q_A\mid m$ 是必要条件而一般不是充分条件。
3. 若 $\mathcal M\subseteq[X/2,X]$，则
   \[
   |\mathcal M_A|\le\#\{n\in[X/2,X]\cap\mathbb Z:q_A\mid n\}
   \le \frac{X}{2q_A}+2.
   \]
   对所有 $A$ 求和只给出粗略的 $O(2^KX)$ 上界；带 $q_A$、对数因子或零密度指数的更强估计必须另行输入解析数论结果。

**证明。** 对固定 $m$，每个条件 $r_i\mid m$ 或 $r_i\nmid m$ 恰有一个真值，故 $I(m)$ 唯一，并立即给出互不相交并集及模式数至多 $2^K$。若 $m\in\mathcal M_A$，则所有 $i\in A$ 的导体整除 $m$，故其最小公倍数 $q_A$ 整除 $m$；而 $j\notin A$ 的否定条件正是 $r_j\nmid m$。最后，区间 $[X/2,X]$ 中的 $q_A$ 倍数数目不超过区间长度除以 $q_A$ 再加端点余量，即不超过 $X/(2q_A)+2$。证毕。

这里的 $r_i\mid m$ 只是原型模式。若实际使用 (2.13) 中的 $r_i\mid C(\eta)m$，应改定义为 $I_C(m)=\{i:r_i\mid C(\eta)m\}$，并重新写出相应最小公倍数及非整除条件；不能把本引理的 $q_A\mid m$ 无条件替换过去。本引理没有证明实际共同零集满足星号和界，也没有证明 Pintz (2.26)--(2.30) 的删类、零密度或 $S_0$ 估计；它只确认固定有限 $\mathcal R$ 后的模式唯一性、模式数和整除必要条件。

### 11.10 固定有限导体模式的精确容斥计数

沿用 §11.9 的有限导体索引 $I=\{1,\ldots,K\}$，取整数区间 $[L,U]$，其中 $1\le L\le U$。对 $d\ge1$ 定义
\[
 M_{L,U}(d)=\left\lfloor\frac Ud\right\rfloor-\left\lfloor\frac{L-1}{d}\right\rfloor,
\]
这是该区间内 $d$ 的倍数个数。对 $A\subseteq I$，令 $q_A=\operatorname{lcm}(r_i:i\in A)$，并约定 $q_\varnothing=1$。则恰好模式为 $A$ 的目标数有精确公式
\[
 \boxed{\quad \#\{m\in\mathbb Z:L\le m\le U,\ I(m)=A\}=
 \sum_{J\subseteq A^c}(-1)^{|J|}
 M_{L,U}\!\left(\operatorname{lcm}(q_A,r_j:j\in J)\right).\quad}
\]

**证明。** 对每个整数 $m$，模式指示函数满足
\[
 \mathbf 1_{I(m)=A}=\mathbf 1_{q_A\mid m}\prod_{j\in A^c}
 (1-\mathbf 1_{r_j\mid m}).
\]
展开乘积并在区间上求和。给定 $J\subseteq A^c$，交事件等价于 $\operatorname{lcm}(q_A,r_j:j\in J)\mid m$；其计数正是相应的 $M_{L,U}$，故得公式。

重复导体和导体 $1$ 不影响公式，因为容斥按索引标签而非不同数值进行；不可实现的模式由交错项抵消为零。此为标准有限容斥/整除计数恒等式在本问题记号下的形式化，不是新的解析数论定理，也不提供零密度增益。`tests/test_divisibility_patterns.py` 对小区间、重复导体、导体 $1$、空索引集与不可实现模式作直接穷举核验。

若乘数确实是固定正整数 $C$，则可进一步约化 (2.13) 型条件：
\[
 r_i\mid Cm\quad\Longleftrightarrow\quad
 s_i\mid m,
 \qquad s_i:=\frac{r_i}{\gcd(r_i,C)}.
\]
这是因为写 $r_i=gs_i$、$C=gC'$ 后有 $(s_i,C')=1$。因此固定 $C$ 时，$I_C(m)=\{i:r_i\mid Cm\}$ 恰等于由约化导体 $s_i$ 定义的普通模式，§11.10 的容斥公式可直接迁移，只需将 $q_A$ 换成 $\operatorname{lcm}_{i\in A}s_i$。若 $C(\eta)$ 不是固定正整数，或其整性/参数依赖未核实，则不能使用此约化；这正是后续 R4-F 的待核条件。

### 11.11 工作猜想：共同参数下的主弧均匀性（未证）

作为可证伪的研究目标，猜想存在 $\varepsilon>0$、$\vartheta\in(0,4/9)$、$H,T>0$ 与 $X_0$，使对每个 $X\ge X_0$ 都存在依赖于 $X$ 的共同 $P=P(X)$（满足 Part I 窗口），令 $R=\mathcal E_T(H,P(X),X)$，并可选定随共同 $R$ 和 $\varepsilon$ 重定的 $K\ge|R|$、$\eta=\varepsilon/K^2$、$C(\eta)$，使整个 block 的所有偶数 $m\in[X/2,X]$ 满足
\[
 W_{X,P,R,\eta}(m)\le1-2\varepsilon,
 \qquad |\operatorname{Err}_{X,P,R}(m)|\le(\varepsilon/4)\mathfrak S(m)m.
\]
这里“共同”只指固定 $X$ 时同一 block 使用同一个 $P(X)$ 与 $R$，不指跨所有 $X$ 固定。此处“存在参数”必须包含所有引用估计的高度、导体、端点与误差条件；只证明零和部分本身不足以闭合证明链。该工作猜想目前没有由测试支持，也没有完整上游条件；即使成立，仍需与 minor 坏集、素数幂尾项及低端范围闭合才能推出逐点表示。不得将其误述为强哥德巴赫猜想已证或本项目成果。`tests/test_working_conjecture.py` 只对有限 toy 零集执行共同 block 的阈值/反例回归测试；它不是解析证据。

### 11.12 固定导体列的周期密度推论

固定有限正整数导体列，令其全局周期为
\[
 \ell=\operatorname{lcm}(r_1,\ldots,r_K),
 \qquad C_A=\{a\in\{0,\ldots,\ell-1\}:I(a)=A\},
 \qquad c_A=|C_A|.
\]
空导体列 $K=0$ 时约定 $\ell=1$，此时只有空模式。
模式只依赖于 $m\pmod\ell$。因此任意整数区间 $[L,U]$ 内，若 $N=U-L+1=q\ell+s$、$0\le s<\ell$，则
\[
 \#\{L\le m\le U:I(m)=A\}
 =q c_A+\#\{0\le t<s:(L+t)\bmod\ell\in C_A\}.
\]
从而
\[
 \#\{L\le m\le U:I(m)=A\}=N\frac{c_A}{\ell}+O(\ell).
\]
若记 §11.10 的容斥系数
\[
 \delta_A=\sum_{J\subseteq A^c}\frac{(-1)^{|J|}}
 {\operatorname{lcm}(q_A,r_j:j\in J)},
\]
 则完整周期内的容斥展开给出 $c_A/\ell=\delta_A$。这是 §11.10 的周期化重述；对固定导体列误差是常数级，但若导体列或 $\ell$ 随 $X$ 增长，不能把 $O(\ell)$ 当作统一零密度估计。重复导体和导体 $1$ 按索引标签参与模式定义；只有不可实现的模式自动满足 $c_A=\delta_A=0$。

### 11.13 固定乘数条件下的缩放周期

若 $C\in\mathbb N_{>0}$ 固定，令
\[
 s_i=\frac{r_i}{\gcd(r_i,C)},
 \qquad \ell_C=\operatorname{lcm}(s_1,\ldots,s_K).
\]
由 §11.10 的约化导体等价，条件模式
\[
 I_C(m)=\{i:r_i\mid Cm\}
\]
只依赖于 $m\pmod{\ell_C}$，而其一个完整周期内的模式密度正是约化导体列 $(s_i)$ 在 §11.12 中的密度。这里 $C$ 必须固定且为正整数；若 $C=C(X)$ 或 $C(\eta)$ 的整性未核实，则该周期长度和密度不能直接当作统一输入。新增测试只核有限缩放周期，不构成零密度或 Goldbach 结论。

### 11.14 非均匀候选宽度的加权 Fubini 引理

§11.4 的统一宽度假设可以放宽为逐目标宽度。设有限目标集 $M$、参数区间 $J$，每个目标有可测候选集 $A_m\subseteq J$，记 $\delta_m=|A_m|$；并假设每个
\[
 D_m=\{t\in J:m\in B(t)\}
\]
可测（有限 $M$ 时这就是所需的联合可测性）；令 $B(t)$ 为参数 $t$ 下 minor 估计失败的目标集。
若 $F=\{m\in M:|A_m\setminus D_m|=0\}$ 是全坏目标，则
\[
 \sum_{m\in F}\delta_m
 \le \sum_{m\in M}|A_m\cap D_m|
 =\int_J\sum_{m\in M}\mathbf1_{A_m}(t)\mathbf1_{D_m}(t)\,dt
 \le\int_J|B(t)|\,dt.
\]
所以对任意 $\delta_*>0$，
\[
 \#\{m\in F:\delta_m\ge\delta_*\}
 \le \delta_*^{-1}\int_J|B(t)|\,dt.
\]
更强地，若某个目标满足 $|A_m\cap D_m|<\delta_m$，则它存在 good 参数；若 $|A_m\cap D_m|\le\eta_m\delta_m$ 且 $\eta_m<1$，同样得到 good 参数。证明只用有限指标函数的 Tonelli/Fubini 和非负性。

这是对 §11.4 条件桥的加权推广，不提供 $A_m$ 宽度、$B(t)$ 统一上界或主弧条件；因此不能单独产生无条件 Goldbach 异常集界。`test_working_conjecture.py` 的 toy 测试只核这些有限加权不等式和边界，不是解析证据。

离散版本也成立：设有限参数集 $T$ 带权 $\omega_t\ge0$，有限目标集 $M$ 的候选集和坏集为 $A_m,D_m\subseteq T$，令
\[
 \delta_m=\sum_{t\in A_m}\omega_t,
 \qquad
 \mathcal B=\sum_{t\in T}\omega_t\,|\{m\in M:t\in D_m\}|.
\]
若 $F=\{m:\sum_{t\in A_m\setminus D_m}\omega_t=0\}$，则有限双计数给出
\[
 \sum_{m\in F}\delta_m
 \le\mathcal B,
 \qquad
 \#\{m\in F:\delta_m\ge\delta_*\}\le\mathcal B/\delta_*.
\]
可按 $2^j\delta_0\le\delta_m<2^{j+1}\delta_0$ 作几何分层。该版本只是一项有限加权组合事实；零权参数会使“全坏”按加权意义定义，不能未经说明替换为集合包含关系。

若目标另带权重 $\nu_m\ge0$，令
\[
 \mathcal B_\nu=
 \sum_{t\in T}\omega_t\sum_{m\in M:t\in D_m}\nu_m,
\]
则同一有限双计数给出更强的加权不等式
\[
 \sum_{m\in F}\nu_m\delta_m\le\mathcal B_\nu.
\]
因而对任意 $\delta_*>0$，
\[
 \sum_{m\in F:\delta_m\ge\delta_*}\nu_m
 \le\frac{\mathcal B_\nu}{\delta_*};
\]
若所有相关 $\nu_m\ge\nu_*>0$，则相应基数不超过 $\mathcal B_\nu/(\nu_*\delta_*)$。若某个目标的坏候选权严格小于 $\delta_m$，则存在正权 good 参数；零权参数不保证集合意义的 good 点。这仍是有限组合事实，不是零密度或 Goldbach 结论。

### 11.15 Part I/Part II 参数窗口交集的端点引理

令 $X>1$，Part I 闭窗口为
\[
 I=[P_0X^{-\epsilon_I},P_0],
\]
Part II 开窗口为
\[
 J=(X^{\vartheta-\varepsilon},X^\vartheta).
\]
在 $P_0>0$、$\epsilon_I,\varepsilon>0$ 时，$I\cap J\ne\varnothing$ 当且仅当
\[
 X^{\vartheta-\varepsilon}<P_0<X^{\vartheta+\epsilon_I},
\]
等价于
\[
 (\vartheta-\varepsilon)\log X<\log P_0
 <(\vartheta+\epsilon_I)\log X.
\]
端点等号因 $J$ 开而不产生交集。若使用 (2.22) 的平移参数 $\vartheta_A=\vartheta+2\varepsilon$、$\epsilon_A=\varepsilon$，交集条件改为
\[
 X^{\vartheta+\varepsilon}<P_0<X^{\vartheta+2\varepsilon+\epsilon_I}.
\]
这只是窗口量词的静态必要充分条件；minor 上端仍需独立核验 $\vartheta+2\varepsilon\le2/5$，Theorem A 的适用范围也需独立核验，不能从窗口非空推出这些解析估计。

若同时把 minor 可用上端写成 $P\le X^{\lambda}$，则平移窗口与 Part I 窗口存在满足该上端的 $P$ 的严格内部可行条件为
\[
 \max\{P_0X^{-\epsilon_I},X^{\vartheta+\varepsilon}\}
 <
 \min\{P_0,X^{\vartheta+2\varepsilon},X^{\lambda}\}.
\]
在 $\lambda=2/5$ 时，这只是把 minor 的独立上端加入端点交集；它不替代 Theorem A 的 $\vartheta+3\varepsilon<4/9$ 或 zero-free 约束，也不证明窗口内的任何弧估计。`test_working_conjecture.py` 的 joint-window toy 检查验证严格内部情形并覆盖闭端退化单点。

证明只用实数区间的端点逻辑：Part I 的下端和上端均可取，平移后的
Part II 下端严格不可取而上端也严格不可取；附加的 minor cap
$P\le X^\lambda$ 只再缩短可取的上端。于是严格正长度交集当且仅当所有下端的
最大值严格小于所有上端的最小值。但若二者相等，还可能有唯一闭端点：令
$A=P_0X^{-\epsilon_I}$、$B=P_0$、$C=X^{\vartheta+\varepsilon}$、
$D=X^{\vartheta+2\varepsilon}$、$L=X^\lambda$，当
$A=L$ 且 $C<A<\min(B,D)$ 时，交集含有单点 $A=L$。若等号来自
Part II 的开端或上端，则该单点仍被排除。该说明不使用任何弧估计、零密度
输入或 $S_0$ 界；它只是参数区间的静态端点分类。
