# Zhao v1 的 \(h_0\) 与项目统一 \(\lambda\) 下界

**日期**：2026-12-25。  
**状态**：预印本与参数接口审计；v1 的定理标为 `引用定理（预印本/待审）`，本文的接口结论标为 `条件性结论`。**不证明强哥德巴赫猜想。**  
**只读依据**：

- `AGENTS.md`、`PLAN.md` 第 21 轮；
- `notes/2026-12-25-Zhao-v1路线审计.md`、`notes/2026-12-25-Zhao零和替代接口.md`、`notes/2026-12-24-共同参数依赖证书.md`；
- `notes/阶段C-四次矩与异常集链.md` §3–§5（项目 \(H_E,T_E,P\)、Part II §2 的位置）；
- [`pintz-part1-1804.05561v1.tex`](../references/sources/pintz-part1-1804.05561v1.tex) 的 Theorem 2、Lemma 4.12、§11；
- Zhao v1 的 arXiv HTML/TeX（见 §9）。

**只新增本文件**；未改动、删除或移动任何既有文件；未开子智能体。

---

## 0. 结论摘要

1. **v1 §2 的 \(h_0\) 不是一个新的零点自由区定理的数值常数。** 它来自 v1 对 Pintz Part I（`[Pintz2023]`，Acta Arith. **210 (2023)**, 53--94）Theorem 2 的引用；但只读 Theorem 2 的假设/结论，还不足以得到“所有零点都有间隙”。完整读出必须同时使用 Part I 的零自由区 Lemma 4.12。按这个结构，可取
   \[
   h_0=\min\Bigl\{h_{\mathrm{PI}}(\varepsilon_0),\ \frac{\kappa_{\mathrm{zf}}}{\theta_{\mathrm{v1}}}\Bigr\},
   \qquad \theta_{\mathrm{v1}}=\frac25-\varepsilon_0,
   \tag{0.1}
   \]
   其中 \(h_{\mathrm{PI}}(\varepsilon_0)\) 是 Part I Theorem 2 中“足够小”的 Siegel 零阈值，\(\kappa_{\mathrm{zf}}\) 是 Part I Lemma 4.12 的绝对零自由区常数。两者在 Part I 中都**没有印出数值**；v1 只断言存在 \(h_0>0\)。式 (0.1) 是审计读法，不是 v1 的印刷公式。

2. **v1 自己的 \(c_0\) 是 \((\theta_{\mathrm{v1}}/2)h_0\)，因为 v1 只知 \(q(m)\in[X^{\theta_{\mathrm{v1}}/2},X^{\theta_{\mathrm{v1}}}]\)。** 项目使用
   \[
   Q_m=q_A\Bigl\lfloor\frac{X^\delta}{q_A}\Bigr\rfloor,\qquad \delta=0.291,
   \]
   当 \(q_A\le X^\vartheta\) 且 \(\vartheta=0.281<\delta\) 时，实际上有
   \[
   X^\delta-X^\vartheta<Q_m\le X^\delta,
   \qquad
   \frac{\log Q_m}{\log X}=\delta-o(1).
   \tag{0.2}
   \]
   因此同一个 \(h_0\) 给
   \[
   c_0\ge(\delta-\eta)h_0
   \tag{0.3}
   \]
   （任意固定 \(\eta>0\)，对所有充分大的 \(X\)；若保留 \(H_E\) 截断则把 \(h_0\) 换成保守的 \(\min\{h_0,H_E,H_{\mathrm{v1}}\}\)）。这比既有《Zhao v1 路线审计》中仅用 \(Q_m>X^\delta/2\) 得到的 \((\delta/2)h_0\) 好近一倍。**仅由 v1 的 \(h_0\) 下界与权重比较，能得到的最大 \(c_0\) 的极限是 \(\delta h_0\)，不能超过它**（因为 \(Q_m\le X^\delta\)）。

3. **\(h_0\) 的数值没有从 v1 得到。** v1 的“存在 \(h_0>0\)”对 \(h_0\) 是向下封闭的：若 (1.2)--(1.3) 的二分以 \(h_0\) 成立，则以任何 \(0<h_0'\le h_0\) 也成立；不能反过来把 \(h_0\) 选得更大。故以下说法都只是**条件目标**，不是已达到的结果：\(h_0\ge0.04882\)、\(h_0\ge0.00293\)、\(h_0\ge0.16777\)、\(h_0\ge0.27491\)。

4. **目标换算（本笔记的主要数值修正）。** 使用 (0.3) 的尖锐因子 \(\delta\)，得到
   \[
   \begin{array}{c|c}
   \text{目标 }c_0 & \text{所需 }h_0\ge c_0/\delta\\ \hline
   0.0488198 & 0.16777\\
   0.08 & 0.27491\\
   0.00293 & 0.01007\\
   0.000293 & 0.001007
   \end{array}
   \]
   反过来，若 \(h_0\ge0.04882\)，则 \(c_0\ge0.01421\)；若 \(h_0\ge0.00293\)，则 \(c_0\ge0.000853\)。所以“\(h_0\ge0.04882\)”不等于“\(c_0\ge0.04882\)”，后者需要 \(h_0\ge0.16777\)。若仍用旧的 \(Q_m>X^\delta/2\) 粗界，上表中的 \(h_0\) 需求全部加倍。

5. **与项目参数的结构性兼容。** 项目 \(\vartheta=0.281<\delta\)；当前候选 \(P\) 在 \(X^{0.283}\) 附近，满足 \(P\le X^{\theta_{\mathrm{v1}}}\)（取 \(\theta_{\mathrm{v1}}\) 略大于 \(\delta\)）；\(Q_m\) 是 \(q_A\) 的倍数且 \(\approx X^\delta\)。就这些外围不等式而言，v1 的 \(h_0\) 路线可用。须单独核对的是：v1 的 \(h_0\) 是对 \(T(\varepsilon),H(\varepsilon)\) 印出的，项目 \(T_E,H_E\) 可能不同；以及 \(h_0\) 只在 v1 二分式的“\(E(X)\) 小”分支之外使用。这些都不是外围指数能自动解决的。

6. **最大的未核项。** 要得到任何数值 \(c_0\)，必须证明 \(h_0\ge\) 某个目标；这需要 Part I Theorem 2 的一个**定量版本**（给出 \(h_{\mathrm{PI}}\) 的数值）以及 Part I Lemma 4.12/Prachar Satz 6.2 的**显式常数**。目前两者都只能作引用输入。v1 单独只给出“存在 \(h_0>0\)”（从而可用某个 \(c_0>0\)）。此外，即使 \(h_0\) 达标，v1 印刷的 Case 1 算术还存在既有笔记所指出的 \(h(e^{-3.08})=1.012195>1\) 问题；要对 \(\varepsilon_{II}=10^{-3}\) 稳健得到 \(c_1\ge2\varepsilon_{II}\)，仅用印刷 Case 1 需要 \(c_0\ge0.0488198\)，即 \(h_0\ge0.16777\)，而不仅是 \(h_0\ge0.00293\)。

---

## 1. v1 §2 的精确陈述与 \(h_0\) 的位置

### 1.1 版本与编号

v1 为 Genheng Zhao, *The exceptional set of Goldbach problem*, arXiv:2511.05631v1（2025-11-07）。本地解压的 TeX 为 `Non-quadratic.tex`，SHA-256
```
7B5372024E58234E655AAFD2DEE956FBD35727507F27A15F3F1FDFBA8CB377B7
```
与既有笔记所记一致。v1 §2 的两处引用是

- `\cite[Theorem 2]{Pintz2023}`：(2.2)--(2.3) 的 Siegel 零二分；
- `\cite[Theorem 1]{Pintz2023}`：显式公式及 \(P,T,H\) 的选择；

其中 v1 的参考文献明确
\[
\texttt{Pintz2023}=\text{Pintz, Part I, \textit{Acta Arith.} 210 (2023), 53--94},
\]
而 `Pintz2018` 是 Part II（arXiv:1804.09084v2）。因此这里应读 **Part I**，不是项目 `pintz.html` 所对应的 Part II。项目本地可直读的是 Part I 的 arXiv 版 [`pintz-part1-1804.05561v1.tex`](../references/sources/pintz-part1-1804.05561v1.tex)；期刊版 Theorem 2 是否与 arXiv v1 逐字一致，尚未核对。

### 1.2 v1 §2 的原文逻辑

v1 先用
\[
\mathcal E=\mathcal E(X,T,H,P),\qquad
\mathcal Z=\{\rho=\beta+i\gamma\in\mathcal E:\ L(\rho,\chi)=0\}
\]
定义零集（原集还包含主极点 \(\rho_0=1\)）。随后设
\[
0<\varepsilon<\varepsilon_0,\qquad
\theta_{\mathrm{v1}}:=\frac25-\varepsilon_0,\qquad P\le X^{\theta_{\mathrm{v1}}},
\tag{1.1}
\]
并断言：由 `[Pintz2023, Theorem 2]`，存在只依赖 \(\varepsilon_0\) 的 \(X_0>0,h_0>0\)，使得当 \(X\ge X_0\) 时或者
\[
E(X)=O(X^{1-\theta_{\mathrm{v1}}}),
\tag{1.2}
\]
或者
\[
(1-\beta)\log X\ge h_0\qquad(\rho=\beta+i\gamma\in\mathcal Z).
\tag{1.3}
\]
注意这里是 **v1 的 \(\theta_{\mathrm{v1}}\)**，不是项目的 \(\vartheta=0.281\)；而且 (1.3) 只针对满足 \(\operatorname{cond}\chi\le P\)、\(|\gamma|\le T(\varepsilon)\)、\(\beta\ge1-H(\varepsilon)/\log X\) 的零点。

从 (1.1) 到 (1.3) 实际需要 Part I 的以下两条结果。

**Part I Theorem 2（Siegel 零二分，arXiv v1 版）.** 对任意 \(\varepsilon>0\)，存在（无效的）\(X(\varepsilon)\) 和“足够小”的常数 \(h=h_{\mathrm{PI}}(\varepsilon)\)，使得若 \(X>X(\varepsilon)\) 且存在实特征 \(\chi_1\) 的 Siegel 零 \(\beta_1=1-\delta_1\) 满足
\[
\beta_1>1-\frac{h_{\mathrm{PI}}}{\log X},
\qquad
\operatorname{cond}\chi_1\le X^{4/9-\varepsilon},
\tag{1.4}
\]
则
\[
E(X)<X^{3/5+\varepsilon}.
\tag{1.5}
\]
这里 \(h_{\mathrm{PI}}\) 依赖 \(\varepsilon\)；Part I §2 还说明这个 \(h\) 是“足够小”的常数，其具体数值没有印出。Part I §11 的证明把这个 \(h\) 留到末尾选取（见 §11、约 TeX 2244--2249、2518--2520），并通过 \(G(\sqrt X)\ge4h^{-1}/3\) 等条件使其足够小；证明中的常数依赖 \(\eta_0,b\) 等参数。因此 \(h_{\mathrm{PI}}\) 是一个存在性小常数，不是可直接读出的数值。

**Part I Lemma 4.12（零自由区，arXiv v1 版）.** 存在绝对常数 \(\kappa_{\mathrm{zf}}>0\)，使得对任意整数 \(q\ge1\)，除至多一个简单实例外零（属于某个实特征）外，
\[
L(s,\chi)\ne0\qquad
\text{当}\qquad
\sigma>1-\frac{\kappa_{\mathrm{zf}}}
{\max\{\log q,\ (\log(|t|+2))^{3/4}\}}.
\tag{1.6}
\]
Part I 的出处是 Prachar, *Primzahlverteilung*, Satz 6.2 of Chapter VIII；\(\kappa_{\mathrm{zf}}\) 没有给出数值。

### 1.3 从 Theorem 2 得到 (1.3) 的读出

固定 \(\varepsilon_0\)，取 \(\varepsilon=\varepsilon_0\)、\(\theta_{\mathrm{v1}}=2/5-\varepsilon_0\)。由于
\[
P\le X^{\theta_{\mathrm{v1}}}<X^{4/9-\varepsilon_0},
\]
Part I Theorem 2 的导体条件成立。现在考察 (1.3) 中任一零点 \(\rho\)：

- 若它是实例外零且 \(\delta_1\log X\le h_{\mathrm{PI}}(\varepsilon_0)\)，则 (1.4) 成立，从而 (1.5) 给出 \(E(X)<X^{3/5+\varepsilon_0}=X^{1-\theta_{\mathrm{v1}}}\)，即落入 (1.2) 分支。
- 否则，所有非例外零点由 (1.6) 得
  \[
  \delta\log X\ge\frac{\kappa_{\mathrm{zf}}\log X}
  {\max\{\log P,\ (\log(T(\varepsilon)+2))^{3/4}\}}.
  \]
  对固定的 \(T(\varepsilon)\)，当 \(X\) 足够大时 \(\log P\le\theta_{\mathrm{v1}}\log X\) 占优，故
  \[
  \delta\log X\ge\frac{\kappa_{\mathrm{zf}}}{\theta_{\mathrm{v1}}}
  \quad(\text{严格，至多差 }o(1)).
  \]
  例外实零若存在且不在上一情形，则 \(\delta_1\log X>h_{\mathrm{PI}}(\varepsilon_0)\)。

因此，在 (1.2) 不成立的分支中，所有 \(\rho\in\mathcal Z\) 都有
\[
(1-\beta)\log X\ge
\min\Bigl\{h_{\mathrm{PI}}(\varepsilon_0),\,
\frac{\kappa_{\mathrm{zf}}}{\theta_{\mathrm{v1}}}\Bigr\}.
\tag{1.7}
\]
这正是 (0.1) 的来源。**v1 只把它写成“由 Theorem 2，存在 \(h_0>0\)”；它没有写出零自由区部分和这个 min。** 若只读 Theorem 2 的 (1.4)--(1.5)，不补 (1.6)，无法排除“复零点或 \(\delta_1>h_{\mathrm{PI}}/\log X\) 的实零点仍然极小”的可能。

**依赖小结（(0.1) 的读法）**：

- \(h_{\mathrm{PI}}\) 依赖 \(\varepsilon_0\)；Part I 证明内还依赖 \(\eta_0,b\) 等辅助参数，v1 把这些吸收进“只依赖 \(\varepsilon_0\)”。
- \(\kappa_{\mathrm{zf}}\) 是 Part I Lemma 4.12 的绝对常数；无数值。
- \(\theta_{\mathrm{v1}}=2/5-\varepsilon_0\) 由 \(P\) 的上界和 \(\varepsilon_0\) 选取；\(h_0\) 通过它依赖 \(\varepsilon_0\)。
- \(h_0\) 的**值**不依赖项目的 \(Q_m\)、\(\vartheta=0.281\)、\(\eta,C(\eta)\)、\(M_0=(\eta^{-3})^{K_*-1}\)；这些只进入下文的辅助模数、分组和 \(q_{\mathrm{v1}}\) 阈值。
- \(T,H\) 主要以阈值 \(X_0(T,H)\) 和 \(q_{\mathrm{v1}}(T,H,M,c_0)\) 的形式进入；在固定的 \(T,H\) 下，\(h_0\) 的值在上面的读法中不含 \(T,H\)。
- 若用实际 \(P\) 而不是上界 \(X^{\theta_{\mathrm{v1}}}\)，零自由区部分可改进为 \(\kappa_{\mathrm{zf}}/(\log P/\log X)\)；但 \(h_{\mathrm{PI}}\) 仍依赖所选的 \(\theta_{\mathrm{v1}}\)（即 \(\varepsilon_0\)）。v1 没有做这个优化，下面只用 (0.1)。

### 1.4 分支量词

必须强调：(1.3) 只是 (1.2)--(1.3) 二分式的**第二分支**。若在某个 \(X\) 上 (1.2) 成立（例如因一个极近的 Siegel 零），(1.3) 不必成立，因为 \(E(X)\) 已经可以由 (1.5) 控制。因此：

- 若项目只需要“\(E(X)\) 小，或零点有间隙”的异常集结论，v1 的 (1.3) 足够；
- 若项目要求对**所有** \(X\) 的统一 \(\lambda\ge c_0\)，则必须另行处理 (1.2) 分支（例如把它并入项目的异常集，或证明该分支也有同一个间隙）。不能把 (1.3) 当作无条件对每个 \(X\) 成立。

这一点与下文 §3 的数值问题独立，但会直接影响“统一 \(c_0\)”的表述。

---

## 2. v1 自己使用的权重与项目辅助模数

### 2.1 v1 的 \(c_0\)：\((\theta_{\mathrm{v1}}/2)h_0\)

在 v1 §2 中，零点集的导体最小公倍数记 \(q(m)\)，且由 v1 的 (2.14)--(2.15)
\[
q(m)\in[X^{\theta_{\mathrm{v1}}/2},X^{\theta_{\mathrm{v1}}}],
\qquad
(1-\beta)\log q(m)\ge\frac{\theta_{\mathrm{v1}}}{2}h_0.
\tag{2.1}
\]
所以 v1 在应用 Theorem 1.2 时取的统一输入是
\[
c_0^{\mathrm{v1}}=\frac{\theta_{\mathrm{v1}}}{2}h_0.
\tag{2.2}
\]
这里出现 \(1/2\) 是因为 v1 只保证 \(q(m)\ge X^{\theta_{\mathrm{v1}}/2}\)，而不是 \(q(m)\approx X^{\theta_{\mathrm{v1}}}\)。

### 2.2 项目的 \(Q_m\)：可把因子提高到 \(\delta\)

项目固定 \(0<\vartheta\le\delta\)、\(q_A\le X^\vartheta\)，取
\[
Q_m:=q_A\Bigl\lfloor\frac{X^\delta}{q_A}\Bigr\rfloor.
\tag{2.3}
\]
则在 \(q_A\le X^\vartheta\) 时，写 \(X^\delta=q_A k+r\)（整数 \(k\ge1\)，\(0\le r<q_A\)），有
\[
Q_m=q_A k=X^\delta-r,
\qquad
X^\delta-X^\vartheta<Q_m\le X^\delta.
\tag{2.4}
\]
因为 \(\vartheta=0.281<\delta=0.291\)，
\[
\frac{Q_m}{X^\delta}\ge1-X^{\vartheta-\delta}=1-X^{-0.01}\to1
\tag{2.5}
\]
对 block 内所有 \(m\) 一致成立。因此对任意固定 \(\eta>0\)，当 \(X\) 足够大时
\[
Q_m>X^{\delta-\eta},\qquad
\frac{\log Q_m}{\log X}\ge\delta-\eta.
\tag{2.6}
\]
（这里 \(Q_m\) 是 \(q_A\) 的最大不超过 \(X^\delta\) 的倍数；它的相对损失至多 \(X^{-0.01}\)。）

### 2.3 从 \(h_0\) 到项目的 \(c_0\)

取项目有限零集 \(\mathcal E_T\) 中的零点 \(\rho_i\)，满足 \(r_i\le P\)、\(|\gamma_i|\le T_E\)、\(\delta_i=(1-\beta_i)\le H_E/\log X\)。在 (1.3) 适用的分支中，
\[
\lambda_i=(1-\beta_i)\log Q_m
=\bigl((1-\beta_i)\log X\bigr)\frac{\log Q_m}{\log X}
\ge h_0(\delta-\eta)
\tag{2.7}
\]
对充分大的 \(X\) 成立。对 \(\mathcal E_T\) 之外、但在 v1 的 \(\mathcal L_i\) 中满足 \(\lambda\le H\) 的零点：

- 若 \((1-\beta)\log X\le H_{\mathrm{v1}}\)（v1 的纵向截断），(1.3) 同样给下界 \(h_0\)；
- 若 \((1-\beta)\log X>H_E\)，则由 \(\lambda\ge(\delta-\eta)H_E\)；
- 更保守地，若 (1.3) 只在 v1 的 \(H_{\mathrm{v1}}\) 以下保证，则超出 \(H_{\mathrm{v1}}\) 的零点由 \(\lambda\ge(\delta-\eta)H_{\mathrm{v1}}\) 控制。

因此，按既有审计的截断约定（取 v1 Theorem 1.2 的 \(H=\max\{H_E,2\}\)），可写
\[
c_0^{\mathrm{proj}}
\ge(\delta-\eta)\min\{h_0,H_E\},
\tag{2.8}
\]
更保守地把 v1 的 \(H_{\mathrm{v1}}\) 也列入：
\[
c_0^{\mathrm{proj}}
\ge(\delta-\eta)\min\{h_0,H_E,H_{\mathrm{v1}}\}.
\tag{2.9}
\]
在通常的量级关系 \(H_E,H_{\mathrm{v1}}\gg h_0\) 下，(2.8)--(2.9) 都化为
\[
c_0^{\mathrm{proj}}\ge(\delta-\eta)h_0.
\tag{2.10}
\]
既有《Zhao v1 路线审计》的 (7.12)--(7.14) 用的是粗界 \(Q_m>X^\delta/2\)，给 \((\delta/2)h_0\)；本节 (2.4) 把它改进为 \(\delta-o(1)\)。

### 2.4 由 \(h_0\) 与权重比较能得的“最大” \(c_0\)

因为 \(Q_m\le X^\delta\)，在非 \(E\)-小分支中由 (1.3) 只能直接得到
\[
\lambda_i\le\delta\,(1-\beta_i)\log X
\]
的上界方向不用于下界；但从 \(h_0\) 这条下界推出
\[
\lambda_i\ge h_0\frac{\log Q_m}{\log X}\le\delta h_0.
\tag{2.11}
\]
故仅凭 \(h_0\) 与 \(Q_m\le X^\delta\) 的权重比较，能保证的 \(c_0\) 不超过 \(\delta h_0\)；而 (2.10) 说明对任意固定 \(\eta>0\)、充分大的 \(X\)，可取 \(c_0=(\delta-\eta)h_0\)。所以**这一路线上 \(c_0\) 的上确界是 \(\delta h_0\)，且可由 (2.3) 渐近达到**。若 \(h_0\) 本身只知“存在”，则这个“最大值”仍然没有数值。

注意：这一上界只针对“由同一个 \(h_0\) 通过 \(Q_m\) 推出的 \(c_0\)”。实际的 \(\min\lambda_i\) 可能大于 \(h_0\)，但 v1 没有给出更大的下界；要利用实际的更大下界，需要重新证明 (1.3) 的定量形式或直接把 (A1) 作为额外输入。

---

## 3. 数值目标：\(h_0\) 与 \(c_0\) 必须区分

### 3.1 换算表

由 (2.10) 及 \(\delta=0.291\)，在只取极限因子的意义下 \(c_0=\delta h_0\)。下表左列是 \(c_0\) 目标，右列是所需的 \(h_0\)（第二列是旧审计的 \(\delta/2\) 粗界需求，供对照）。

| \(c_0\) 目标 | 所需 \(h_0\ge c_0/\delta\)（本笔记） | 旧界所需 \(h_0\ge 2c_0/\delta\) | 作用 |
|---:|---:|---:|---|
| \(0.08\) | \(0.27491\) | \(0.54983\) | Cases 2--6 给 \(c_1\ge0.005\) |
| \(0.0488198\) | \(0.16777\) | \(0.33553\) | 修正 Case 1 记号后给 \(c_1\ge0.002\) |
| \(0.00293\) | \(0.01007\) | \(0.02014\) | 若仅看 \(c_1\approx6.87c_0\)，已远高于必要门槛 |
| \(0.000293\) | \(0.001007\) | \(0.002014\) | \(c_1\ge0.002\) 的必要门槛附近 |

反向（若 \(h_0\) 假设达到某值）：

| 假设 \(h_0\ge\) | 则 \(c_0\ge\delta h_0\) | 备注 |
|---:|---:|---|
| \(0.00293\) | \(0.000853\) | 高于 \(c_1\ge0.002\) 的必要门槛，但远低于稳健 Case 1 门槛 |
| \(0.04882\) | \(0.01421\) | 不等于 \(c_0\ge0.04882\) |
| \(0.16777\) | \(0.04882\) | 达稳健印刷 Case 1 门槛 |
| \(0.27491\) | \(0.08000\) | 达 Cases 2--6 门槛 |
| \(0.33553\) | \(0.09764\) | 旧审计中“\(c_0\ge0.04882\)”所需的 \(h_0\)，在本笔记因子下给更强 \(c_0\) |

因此，任务中的“\(h_0\ge0.04882\) 或 \(h_0\ge0.00293\)”与“\(c_0\ge0.04882\) 或 \(c_0\ge0.00293\)”是两组不同条件。由 v1 单独**不能证明**任一组；它们都是附加假设或待证下界。

### 3.2 与 v1 印刷 Case 1 的关系

v1 的 Case 1 写
\[
h(\lambda)=e^{-2\lambda/\delta}+134e^{-2\Lambda},
\qquad
\Lambda=\max\{3.08,\log(1/\lambda)\},
\tag{3.1}
\]
并声称 \(h(e^{-3.08})\le0.951\)，再写 \(c_1=\min\{h(c_0),0.951\}\)。既有审计已直接算出
\[
h(e^{-3.08})=1.012195\ldots>1,
\tag{3.2}
\]
且在 \((0.0442279,0.0484134)\) 上 \(h>1\)。因此：

- 仅用印刷 Case 1 要对所有 \(\lambda_{1,1}\in[c_0,0.08]\) 得到正的、且至少 \(0.002\) 的节省，稳健条件是 \(c_0\ge0.0488198\)（\(h(0.0488198)=0.998\)），即 \(h_0\ge0.16777\)；不是 \(h_0\ge0.00293\)。
- 若 \(h_0\ge0.04882\)，则 \(c_0\approx0.01421\)；此时 Case 1 的区间 \([c_0,0.08]\) 仍会碰到 \(h>1\) 的带，故仅凭 v1 印刷证明不能从 \(h_0\ge0.04882\) 直接推出 \(c_1\ge0.002\)。
- 既有审计指出：若 \(h(e^{-3.08})\le0.951\) 成立（但 (3.2) 与此矛盾，需作者核对），则小 \(c_0\) 分支可把必要门槛降到 \(c_0\gtrsim2.93\times10^{-4}\)，即 \(h_0\gtrsim0.00101\)。在这个假设下 \(h_0\ge0.00293\) 已够；但这个 \(0.951\) 仍未认证，且按 (3.1) 直接计算是错的。
- 若只用 Cases 2--6（避开 Case 1 的算术问题），则要求 \(\lambda_{1,1}\ge0.08\)，即 \(c_0\ge0.08\)，需 \(h_0\ge0.27491\)。

**结论：** 在本笔记的尖锐模数因子下，
\[
h_0\ge0.00293\ \Longrightarrow\ c_0\ge0.000853
\]
是一个正确的条件推论，但**不足以**直接给 \(c_1\ge0.002\) 的已核证书；要稳健使用 v1 的印刷 Cases，须把目标提到 \(h_0\ge0.16777\)（Case 1）或 \(h_0\ge0.27491\)（Cases 2--6）。如果只要求“存在某个正 \(c_1\)”，更小的 \(h_0\) 在原则上也可以，但 \(c_1\) 会很小。

### 3.3 一个不可避免的数值门槛

由 v1 的权重 \(e^{-\lambda/\delta}\)，若某个允许配置中存在零点使 \(\lambda_{1,1}=c_0\)，则
\[
S_1\ge e^{-c_0/\delta},\qquad
\sum_iS_i^2\ge e^{-2c_0/\delta},
\]
故任何形如 \(\sum_iS_i^2\le1-c_1(c_0)\) 的统一界必须满足**必要条件**
\[
c_1(c_0)\le1-e^{-2c_0/\delta}
=\frac{2}{\delta}c_0+O(c_0^2)
\approx6.872\,c_0+O(c_0^2).
\tag{3.3}
\]
特别地，要对 \(\varepsilon_{II}=10^{-3}\) 有 \(c_1\ge2\varepsilon_{II}=0.002\)，必要条件为
\[
1-e^{-2c_0/\delta}\ge0.002
\quad\Longrightarrow\quad
c_0\ge-\frac{\delta}{2}\log0.998
=0.0002913\ldots,
\tag{3.4}
\]
即（用 \(c_0\approx\delta h_0\)）需要
\[
h_0\ge0.001001\ldots.
\tag{3.5}
\]
因此，若 v1 的定量化最终只给 \(h_0<0.001001\)，则**无论怎样改进 Case 1--6 的算术**，都不可能在同一权重下得到 \(c_1\ge0.002\)。这把“\(h_0\) 可任意小”的风险变成了一个明确的定量门槛。注意 (3.3) 是必要条件，不是 \(c_1\) 的可达下界；\(h_0\ge0.001001\) 远不足以 certify \(c_1\ge0.002\)。

---

## 4. 与项目 \(H_E,T_E,P,\vartheta=.281\) 的兼容性

### 4.1 与 \(\vartheta=.281\) 及 \(Q_m\) 的兼容

- 项目 \(\vartheta=0.281<\delta=0.291\)。这同时用于 (2.4) 的相对误差 \(X^{\vartheta-\delta}=X^{-0.01}\to0\) 和权重比较 \(Q_m\le X^\delta\)。
- \(q_A\le X^\vartheta\) 与 \(Q_m\approx X^\delta\) 使 \(Q_m>X^\delta/2\) 且实际更强；v1 Theorem 1.2 的门槛 \(q_{\mathrm{v1}}(T,H,M,c_0)\) 是固定常数，\(Q_m\to\infty\) 后由大 \(X\) 自动越过（无效阈值，渐近）。
- 项目 \(\vartheta\) 不进入 \(h_0\) 的值；它只进入 \(Q_m\) 的构造和权重比较。不要把项目 \(\vartheta\) 与 v1 的 \(\theta_{\mathrm{v1}}=2/5-\varepsilon_0\) 混同。

### 4.2 与 \(P\) 的兼容

v1 §2 需要 \(P\le X^{\theta_{\mathrm{v1}}}\)（并附带 \(P\le X^{4/9-\varepsilon_0}\) 对 Part I Theorem 2 的导体条件；因 \(\theta_{\mathrm{v1}}<4/9\) 自动满足）。项目当前候选 \(P\) 在 \(X^{0.282}\)--\(X^{0.283}\) 附近（见 `PLAN.md` 第 21 轮），故可取例如 \(\theta_{\mathrm{v1}}=0.291+\eta\)，使得
\[
P\le X^{0.283}<X^{0.291+\eta}=X^{\theta_{\mathrm{v1}}}
\]
对充分大的 \(X\) 成立；对应的 \(\varepsilon_0=2/5-\theta_{\mathrm{v1}}\approx0.109-\eta>0\)。这与项目 \(\vartheta=0.281\) 不冲突。

需要留意：

- v1 的做法取 \(\theta_{\mathrm{v1}}\) 略大于 \(\delta\) 是为了它自己的 Theorem 1.1 归约；项目只用它来确定 \(h_0\) 的零点集，不要求完全照搬。若把 \(\theta_{\mathrm{v1}}\) 取得更大（仍 \(<2/5\)），\(h_{\mathrm{PI}}(\varepsilon_0)\) 会随 \(\varepsilon_0\) 改变，v1 没有给出单调性或比较，不能据此优化 \(h_0\)。
- 若将来项目把 \(P\) 上端推到 \(X^{4/9}\) 附近（如 \(\vartheta+2\varepsilon\approx0.44\)），则 \(\theta_{\mathrm{v1}}>0.44\) 才可能覆盖；但 \(\theta_{\mathrm{v1}}<2/5=0.4\)，此时 v1 的 (1.1) 不够。当前 \(P\) 指数为 \(0.283\)，无此问题；这是未来选参时必须重核的边界。

### 4.3 与 \(H_E,T_E\) 的兼容

- **纵向 \(H_E\)**：项目 \(\mathcal E_T\) 的零点满足 \(\delta\le H_E/\log X\)。若 \(H_E\le H_{\mathrm{v1}}\)（v1/Part I 的纵向截断），则它们全在 (1.3) 的 \(\mathcal Z\) 内，直接得 \(\lambda\ge h_0(\log Q_m/\log X)\)。若 \(H_E>H_{\mathrm{v1}}\)，则 \(\delta\log X>H_{\mathrm{v1}}\) 的零点由 \(\lambda\ge H_{\mathrm{v1}}(\log Q_m/\log X)\) 控制；若 \(H_{\mathrm{v1}}\ge h_0\)，仍得 \(\lambda\ge h_0(\log Q_m/\log X)\)。更保守的式子就是 (2.9) 的 \(\min\{h_0,H_E,H_{\mathrm{v1}}\}\)。通常 \(H_E,H_{\mathrm{v1}}\) 是“大常数”，\(h_0\) 是“小常数”，但原文没有印出比较，故不能把 \(\min\) 直接略去。
- **高度 \(T_E\)**：v1 的 (1.3) 是对 \(T=T(\varepsilon)\) 印出的；项目 \(T_E\) 是另一个“依 \(\varepsilon\) 的充分大常数”。若 \(T_E\le T(\varepsilon)\)，直接用；若 \(T_E>T(\varepsilon)\)，Part I Lemma 4.12 的高度项 \((\log(|t|+2))^{3/4}\) 需重算，但当 \(T_E\) 固定、\(X\to\infty\) 时仍由 \(\theta_{\mathrm{v1}}\log X\) 占优，\(h_0\) 的 \(h_{\mathrm{PI}},\kappa_{\mathrm{zf}}/\theta_{\mathrm{v1}}\) 值不变，只是 \(X_0\) 变大。若 \(T_E\) 随 \(X\) 增长（当前参数化不是这种情形，但必须核对），则 \(h_0\) 的零自由区部分会含 \(T_E(X)\)，可能变小。v1 没有印出对任意 \(T\) 的“统一重跑”版本；这是使用项目 \(T_E\) 时要补的接口。
- **\(T,E\) 对 \(h_0\) 值的独立性**：在固定 \(T,H\)、\(X\to\infty\) 的读法下，\(h_0\) 的值由 (0.1) 决定，不含 \(T,H\)。但 \(q_{\mathrm{v1}}\) 和 \(X_0\) 依赖它们；项目最终需要有效阈值时，这些依赖会重新出现。

### 4.4 与 \(\eta,C(\eta),K_*,M_0\) 的兼容

在 v1 的 Theorem 1.2 中，分组条件有一个**独立**的导体阈值 \(M\)，而 \(c_1\) 只依赖 \(c_0\)。这与 v2 的 \(M=c_0^{-1}\) 不同：v1 不会因为用乘积界 \(M_0=(\eta^{-3})^{K_*-1}\) 而迫使 \(c_0\le(\eta^3)^{K_*-1}\)。因此：

- \(M_0\) 只进入 \(q_{\mathrm{v1}}(T,H,M_0,c_0)\)，不进入 \(h_0\) 或 \(c_1(c_0)\)；
- \(K_*,\eta,C(\eta)\) 只进入项目零集分组和 \(M_0\)，不改变 (0.1) 的 \(h_0\)；
- 只要 \(c_0\le H\) 且所有 \(L_i\) 非空，v1 的定理就有意义；它不要求 \(c_0\le1\)（这又是与 v2 的一个差别）。
- 组内导体界 \(M_0\) 的构造和 \(\eta^{-3}\) 阈值的严格/非严格端点，仍按既有《Zhao v1 路线审计》§4.1、§7.5；它不影响本笔记的 \(h_0\) 数值问题。

---

## 5. 风险：\(h_0\) 的“无效性”与“可任意小”

### 5.1 无效性

- Part I Theorem 2 的 \(X(\varepsilon)\) 明确是**无效常数**（证明用 Siegel 定理）。因此即使 \(h_0\) 的值可以追踪，最终把 \(Q_m\) 推过 \(q_{\mathrm{v1}}\) 的 \(X\) 阈值仍可能无效。项目已经接受“只作渐近结论”的代价。
- v1 的 \(h_0\) 本身没有数值；v1 也没有声称它有效。至少其“存在”结论来自无效的二分；把 \(h_0\) 当作可计算常数是额外工作。
- v1 Theorem 1.2 的 \(q(T,H,M,c_0)\) 也可能无效（证明依赖零密度/外部表）。因此即使 \(h_0\) 达标，也不能给出有效 \(X_*\)。

### 5.2 可任意小/不可反推

- 逻辑形式是 \(\exists h_0>0\)，不是 \(\forall h_0>0\)，也不是“\(h_0\ge\) 某数值”。若 (1.3) 对 \(h_0\) 成立，对任何更小的正数也成立；所以“取 \(h_0=0.04882\)”不是由定理允许的，除非证明实际间隙不小于它。反过来，把 \(h_0\) 当作“可以任意小”是安全的（会削弱下界）；把目标的数值当作已达到则不安全。
- \(h_{\mathrm{PI}}\) 是 Part I 中“足够小”的常数；Part I §11 在末尾才选它，并用它使 \(G(\sqrt X)\ge4h^{-1}/3\) 足够大以吸收依赖 \(\eta_0,b\) 的常数。证明中这些常数没有印出，故 \(h_{\mathrm{PI}}\) 可能远小于任何给定目标。Part I 若干辅助引理还出现 \(h<1/5\)、\(h<\varepsilon^3\) 型的“小参数”条件（如 Lemma 4.19、4.20），但这些 \(h\) 是否就是 Theorem 2 的 Siegel 阈值，需逐项核对；即使只看“足够小”，也不能排除 \(h_{\mathrm{PI}}<10^{-3}\) 或更小。
- 结合 (3.3)--(3.5)：如果 \(h_0<0.001001\)，则同一权重下不可能有 \(c_1\ge0.002\)。所以“\(h_0\) 可任意小”不是无害的；它直接使项目候选 \(\varepsilon_{II}=10^{-3}\) 的节省预算失败。
- 另一方面，若 \(h_0\) 很小，v1 仍能断言某个 \(c_1(c_0)>0\)；只是这个正数可能远小于 \(2\varepsilon_{II}\)。项目需要的是**数值**节省，故不能只引用“存在正 \(c_1\)”。

### 5.3 分支风险

即使 \(h_0\) 很大，v1 的 \(h_0\) 还只在 (1.2) 不成立的 \(X\) 上保证。若对某些 \(X\) 有 \(E(X)=O(X^{1-\theta_{\mathrm{v1}}})\)，(1.3) 可能失效。因此：

- “统一 \(\lambda\ge c_0\)”若指对每个 \(X\) 都成立，则不能只由 v1 的 (1.3) 推出；(1.2) 分支必须单独处理或并入异常集。
- 如果项目采用“每个 \(X\) 的异常集可以非空，只要其大小可控”的路线，这个分支可以暂时保留；但在最终“坏集为空/每个偶数”的阶段，必须让它消失。
- 这与项目已有的“全称终点不能由正幂异常集推出”问题同型。不要因为 \(h_0>0\) 就宣称对所有 \(X\) 的统一间隙。

---

## 6. 在项目参数下可证的 \(c_0\)：只能到公式，不能到数值

把上面的结论合并：

- 从 v1 的 (1.3) 和项目 \(Q_m\) 构造，**无条件于 \(h_0\) 数值**能写的是
  \[
  c_0\ge(\delta-\eta)\min\{h_0,H_E,H_{\mathrm{v1}}\}
  \quad(\text{非 }E\text{-小分支，充分大 }X),
  \tag{6.1}
  \]
  其中 \(\eta\) 任意固定正数。若接受 \(H_E,H_{\mathrm{v1}}\ge h_0\) 的自然量级，则为 \((\delta-\eta)h_0\)。其数值由
  \[
  h_0=\min\{h_{\mathrm{PI}}(\varepsilon_0),\kappa_{\mathrm{zf}}/\theta_{\mathrm{v1}}\},
  \quad \theta_{\mathrm{v1}}=2/5-\varepsilon_0
  \tag{6.2}
  \]
  决定，而 \(h_{\mathrm{PI}}\) 与 \(\kappa_{\mathrm{zf}}\) 均无印出数值。
- **仅由 v1 能断言的最大 \(c_0\)**：上确界 \(\delta h_0\)，但没有数值；若把 \(h_0\) 只当作“存在”，则只能写“存在 \(c_0>0\)”。
- **若使用 v1 自己的 \(q(m)\) 因子**：\(c_0\le(\theta_{\mathrm{v1}}/2)h_0\le(\delta/2)h_0\)（取 \(\theta_{\mathrm{v1}}\) 略大于 \(\delta\)），比项目的 \(Q_m\) 路线弱；这也说明既有审计用 \(\delta/2\) 恰好落回 v1 自身的损失，而 (2.4) 是项目的实际改进。
- **能否给出数值最大 \(c_0\)**：
  - 若有人能证明 \(h_{\mathrm{PI}}(\varepsilon_0)\ge H_*\) 且 \(\kappa_{\mathrm{zf}}/\theta_{\mathrm{v1}}\ge H_*\)，则 \(h_0\ge H_*\)，从而 \(c_0\ge(\delta-\eta)H_*\)。这是目前需要的两个外部数值输入。
  - 只给 \(\kappa_{\mathrm{zf}}\) 的数值还不够，因为 \(h_{\mathrm{PI}}\) 可能更小；只给 \(h_{\mathrm{PI}}\) 也不够，因为零自由区部分可能更小。两者必须同时达标。
  - 也可以完全绕过 (6.2)，直接把 (A1)（对所有零点 \(\lambda\ge c_0\)）作为引用/工作假设；这正是既有审计的路线，但不再是 v1 的推论。
- **替代来源**：项目 Part II (2.18) / Landau--Page 路线也给出同型的“Siegel 零小常数 + 标准零自由区”结构（见 `notes/阶段C-四次矩与异常集链.md` §3、§5）；它同样没有给出数值 \(h\) 和显式零自由区常数，故不能自动把 \(h_0\) 变成数值。若要用现代显式零自由区（例如 Dirichlet \(L\)-函数的显式区域）替换 \(\kappa_{\mathrm{zf}}\)，仍需单独审计其定理形式、高度项和适用范围；本笔记未做。

---

## 7. 下一步的单项可核任务（建议，均未完成）

1. **只核 Part I Theorem 2 的 \(h_{\mathrm{PI}}\)**：在期刊版/arXiv 源码的证明中追踪到“足够小”常数的所有条件，判断是否能取
   \[
   h_{\mathrm{PI}}(\varepsilon_0)\ge0.04882,\quad0.00293,\quad0.16777,\quad0.27491
   \]
   中的任一个；若不能，给出最大可证下界或明确只可引用。
2. **只核 Part I Lemma 4.12 的 \(\kappa_{\mathrm{zf}}\)**：查 Prachar, *Primzahlverteilung*, Satz 6.2 及证明，取得显式数值和高度项；并分别算 \(\kappa_{\mathrm{zf}}/\theta_{\mathrm{v1}}\) 对候选 \(\theta_{\mathrm{v1}}\) 的数值。
3. **核 \(T_E,H_E\) 与 v1 \(T(\varepsilon),H(\varepsilon)\) 的包含/重跑**：确定是否 \(T_E\le T(\varepsilon)\)、\(H_E\le H_{\mathrm{v1}}\)；若不是，按 (2.9) 和 §4.3 给出统一的 \(\min\) 版本。
4. **分支处理**：决定是否把 (1.2) 的 \(E(X)=O(X^{1-\theta_{\mathrm{v1}}})\) 分支并入异常集，或证明该分支也有同一间隙；否则“统一 \(\lambda\ge c_0\)”不能写成对所有 \(X\) 成立。
5. **选择目标 \(c_0\)**：
   - 若坚持印刷 Cases 2--6，目标 \(h_0\ge0.27491\)（\(c_0\ge0.08\)）；
   - 若修好/核对 Case 1，目标 \(h_0\ge0.16777\)（\(c_0\ge0.0488198\)）；
   - 若只要求必要条件，至少 \(h_0\ge0.001001\)（\(c_0\ge0.0002913\)）；但这远不足以保证 \(c_1\ge0.002\)。
6. **最后**才把 (6.1)/(6.2) 接入项目主弧的正性；非星号系数、公式误差、minor 坏集、高 LCM 删除、端点和低端仍未由 v1 解决。**强哥德巴赫猜想未证明。**

---

## 8. 状态汇总

| 内容 | 状态 |
|---|---|
| v1 Theorem 1.2 的陈述、\(M,T,H\) 独立、\(c_1\) 只依赖 \(c_0\) | `引用定理（预印本/待审）`；已直读 v1 TeX |
| v1 的 [9] = Pintz 2023（Part I, Acta Arith. 210） | `已核（v1 参考文献）`；期刊版与 arXiv 的逐字一致性待核 |
| Part I Theorem 2 的 Siegel 零二分 | `引用定理`；本地 arXiv:1804.05561v1，TeX 516--593、§11 |
| Part I Lemma 4.12 的零自由区 | `引用定理`；\(\kappa_{\mathrm{zf}}\) 无数值 |
| \(h_0\) 的 (0.1) 读出 | `条件性结论/审计重建`；依赖 Part I Theorem 2 + Lemma 4.12；v1 只写存在 |
| v1 自己的 \(c_0=(\theta_{\mathrm{v1}}/2)h_0\) | `已证明（初等）`，由 \(q(m)\ge X^{\theta_{\mathrm{v1}}/2}\) 与 (1.3) |
| \(Q_m\) 的 (2.2)--(2.6) | `已证明（初等算术）`；需 \(q_A\le X^\vartheta,\ \vartheta<\delta\) |
| 项目 \(c_0\ge(\delta-\eta)h_0\)（或 (2.9) 的 min 版） | `条件性结论`；需 (1.3) 的非 \(E\)-小分支、\(H_E/T_E\) 兼容 |
| 由 \(h_0\) 得的最大极限 \(\delta h_0\) | `已证明（上界）+ 渐近可达`（在 (1.3) 与 \(Q_m\) 构造下） |
| \(h_0\) 的数值下界（\(\ge0.04882\) 等） | **未证明/未核**；v1 只给存在 |
| \(h_0\ge0.00293\Rightarrow c_0\ge0.000853\) | `条件性初等推论` |
| \(h_0\ge0.16777\Rightarrow c_0\ge0.04882\) | `条件性初等推论` |
| \(c_1(c_0)\le1-e^{-2c_0/\delta}\) | `已证明（初等；在允许 \(\lambda_{1,1}=c_0\) 的配置下）` |
| 对 \(\varepsilon_{II}=10^{-3}\)，\(c_1\ge0.002\) 的必要 \(c_0\ge0.0002913\) | `已证明（必要）` |
| v1 印刷 Case 1 的 \(h(e^{-3.08})\) | `计算核对`：\(=1.012195\ldots>1\)，与原文 \(0.951\) 矛盾；既有审计已记 |
| \(E(X)\)-小分支下的统一间隙 | **未处理** |
| 项目 \(T_E,H_E\) 与 v1 \(T(\varepsilon),H(\varepsilon)\) | **待核** |
| 主弧其余输入、minor、高 LCM、端点、低端 | 未由 v1 解决 |
| 强哥德巴赫猜想 | **未证明** |

---

## 9. 来源

- **Genheng Zhao**, *The exceptional set of Goldbach problem*, arXiv:2511.05631v1，2025-11-07。  
  <https://arxiv.org/abs/2511.05631v1>，<https://arxiv.org/html/2511.05631v1>，<https://arxiv.org/e-print/2511.05631v1>。  
  TeX 源 `Non-quadratic.tex`，SHA-256 `7B5372024E58234E655AAFD2DEE956FBD35727507F27A15F3F1FDFBA8CB377B7`（本次下载到系统临时目录，未写入仓库）。
- **Pintz**, *A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach problem and the generalized twin prime problem*, Acta Arith. **210** (2023), 53--94；v1 的 `[Pintz2023]`。本地可直读的 arXiv 版为 [`pintz-part1-1804.05561v1.tex`](../references/sources/pintz-part1-1804.05561v1.tex)，<https://arxiv.org/abs/1804.05561v1>。本笔记引用其 Theorem 2、Lemma 4.12、§2、§11。
- **Pintz**, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084v2；v1 的 `[Pintz2018]`；项目本地 `pintz.html`。
- **K. Prachar**, *Primzahlverteilung*, Springer-Verlag, 1957，Chapter VIII, Satz 6.2；Part I Lemma 4.12 的出处。项目未取得该书的数值常数。
- 项目内部只读依据：`AGENTS.md`、`PLAN.md` 第 21 轮、`notes/2026-12-25-Zhao-v1路线审计.md`、`notes/2026-12-25-Zhao零和替代接口.md`、`notes/2026-12-24-共同参数依赖证书.md`、`notes/阶段C-四次矩与异常集链.md` §3--§5。
