# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SJGT-2026-0147\_decision\_and\_report.pdf

[Open the file](inputs/SJGT-2026-0147_decision_and_report.pdf) · PDF, 25 KB

```
--- page 1 of 2 ---
Southeastern Journal of Group Theory
Editorial Office
30 July 2026
Manuscript:
SJGT-2026-0147
Title:
How often is the power map multiplicative? Finite groups with an abelian
subgroup of index 2
Authors:
C. Armstrong, R. Cruz
Decision:
Major revision
Revision due:
Monday, 31 August 2026
Dear Professor Armstrong,
We have now received one report on your manuscript, which follows below. The referee finds the
paper correct and clearly written but thinks it too slight in its present form. I agree. If you can meet
point 1 in full I would expect to accept the paper; the other points are small. The revised version will
go back to the same referee.
Please send a single PDF with the source file through the editorial office by the date above.
Yours sincerely,
Graciela Butler
Managing Editor
Report of the referee
The authors study the proportion Pm(G) of pairs (x, y) in a finite group with (xy)m = xmym, and give a
neat formula when G has an abelian subgroup of index 2. I checked the proof and it is right. The
difficulty is that index 2 is the easiest case. The element outside A acts on G′ by inversion, so G′
carries no structure beyond that of an abelian group, and one cannot tell from this case what the
general answer looks like.
Index 3. I would want to see the next case done completely: finite groups G with an abelian 
normal subgroup of index 3. (Normality must be assumed here; the symmetric group S3 has a
subgroup of order 2.) Specifically: 
(a) A formula for Pm(G), with proof, valid for every m ≥ 1 and every such G, in terms of m, G′
and the conjugation action of G on G′. Split and non-split extensions should both be covered.
(b) The analogue of Corollary 3.2. Say exactly when Pm(G) = 1, and, for each m ≥ 2, find the
largest value below 1 that Pm(G) takes on this class of groups, with a group attaining it. I
would not assume that one constant serves for all m, as 5/8 does in index 2.
(c) A short table of examples in the style of Table 1.
1. 
SJGT-2026-0147 | page 1

--- page 2 of 2 ---
In the Introduction, give page numbers for Gustafson's paper, and mention Rusin and Lescot.
Corollary 3.2 should say whether the bound 5/8 is attained for every m.
Say explicitly that P1(G) = 1, and that Theorem 3.1 includes this case.
The title should be changed if index 3 is added.
2. 
3. 
4. 
5. 
SJGT-2026-0147 | page 2
```

## index3\_counts.csv

[Open the file](inputs/index3_counts.csv) · CSV table, 7 KB

| id | group | order\_G | order\_Gprime | m | pairs | P\_m |
|---|---|---|---|---|---|---|
| G01 | A4 | 12 | 4 | 2 | 48 | 1/3 |
| G01 | A4 | 12 | 4 | 3 | 72 | 1/2 |
| G01 | A4 | 12 | 4 | 4 | 72 | 1/2 |
| G01 | A4 | 12 | 4 | 5 | 48 | 1/3 |
| G01 | A4 | 12 | 4 | 6 | 144 | 1 |
| G01 | A4 | 12 | 4 | 7 | 144 | 1 |
| G01 | A4 | 12 | 4 | 8 | 48 | 1/3 |
| G01 | A4 | 12 | 4 | 9 | 72 | 1/2 |
| G01 | A4 | 12 | 4 | 10 | 72 | 1/2 |
| G01 | A4 | 12 | 4 | 11 | 48 | 1/3 |
| G01 | A4 | 12 | 4 | 12 | 144 | 1 |
| G01 | A4 | 12 | 4 | 13 | 144 | 1 |
| G01 | A4 | 12 | 4 | 14 | 48 | 1/3 |
| G01 | A4 | 12 | 4 | 15 | 72 | 1/2 |
| G01 | A4 | 12 | 4 | 16 | 72 | 1/2 |
| G01 | A4 | 12 | 4 | 17 | 48 | 1/3 |
| G01 | A4 | 12 | 4 | 18 | 144 | 1 |
| G02 | C7:C3 | 21 | 7 | 2 | 105 | 5/21 |
| G02 | C7:C3 | 21 | 7 | 3 | 189 | 3/7 |
| G02 | C7:C3 | 21 | 7 | 4 | 189 | 3/7 |
| G02 | C7:C3 | 21 | 7 | 5 | 231 | 11/21 |
| G02 | C7:C3 | 21 | 7 | 6 | 189 | 3/7 |
| G02 | C7:C3 | 21 | 7 | 7 | 189 | 3/7 |
| G02 | C7:C3 | 21 | 7 | 8 | 105 | 5/21 |
| G02 | C7:C3 | 21 | 7 | 9 | 189 | 3/7 |
| G02 | C7:C3 | 21 | 7 | 10 | 189 | 3/7 |
| G02 | C7:C3 | 21 | 7 | 11 | 105 | 5/21 |
| G02 | C7:C3 | 21 | 7 | 12 | 189 | 3/7 |
| G02 | C7:C3 | 21 | 7 | 13 | 189 | 3/7 |
| G02 | C7:C3 | 21 | 7 | 14 | 105 | 5/21 |
| G02 | C7:C3 | 21 | 7 | 15 | 189 | 3/7 |
| G02 | C7:C3 | 21 | 7 | 16 | 189 | 3/7 |
| G02 | C7:C3 | 21 | 7 | 17 | 231 | 11/21 |
| G02 | C7:C3 | 21 | 7 | 18 | 189 | 3/7 |
| G03 | He3 | 27 | 3 | 2 | 297 | 11/27 |
| G03 | He3 | 27 | 3 | 3 | 729 | 1 |
| G03 | He3 | 27 | 3 | 4 | 729 | 1 |
| G03 | He3 | 27 | 3 | 5 | 297 | 11/27 |
| G03 | He3 | 27 | 3 | 6 | 729 | 1 |
| G03 | He3 | 27 | 3 | 7 | 729 | 1 |
| G03 | He3 | 27 | 3 | 8 | 297 | 11/27 |
| G03 | He3 | 27 | 3 | 9 | 729 | 1 |
| G03 | He3 | 27 | 3 | 10 | 729 | 1 |
| G03 | He3 | 27 | 3 | 11 | 297 | 11/27 |
| G03 | He3 | 27 | 3 | 12 | 729 | 1 |
| G03 | He3 | 27 | 3 | 13 | 729 | 1 |
| G03 | He3 | 27 | 3 | 14 | 297 | 11/27 |
| G03 | He3 | 27 | 3 | 15 | 729 | 1 |
| G03 | He3 | 27 | 3 | 16 | 729 | 1 |
| G03 | He3 | 27 | 3 | 17 | 297 | 11/27 |
| G03 | He3 | 27 | 3 | 18 | 729 | 1 |
| G04 | M27 | 27 | 3 | 2 | 297 | 11/27 |
| G04 | M27 | 27 | 3 | 3 | 729 | 1 |
| G04 | M27 | 27 | 3 | 4 | 729 | 1 |
| G04 | M27 | 27 | 3 | 5 | 297 | 11/27 |
| G04 | M27 | 27 | 3 | 6 | 729 | 1 |
| G04 | M27 | 27 | 3 | 7 | 729 | 1 |
| G04 | M27 | 27 | 3 | 8 | 297 | 11/27 |
| G04 | M27 | 27 | 3 | 9 | 729 | 1 |

… (196 more rows in the original file)

## index3\_notes\_RC.txt

[Open the file](inputs/index3_notes_RC.txt) · text, 3 KB

```
INDEX 3 -- what we have so far                         R. Cruz, 14 Aug 2026
===========================================================================

Data: index3_counts.csv. Straight count over all pairs (x,y) in G x G, no
theory used. 15 groups, m = 2..18. "pairs" = number of (x,y) with
(xy)^m = x^m y^m, "P_m" = pairs/|G|^2 in lowest terms.

Every group is G = <A, t>, A abelian and normal, |G/A| = 3,
action s(a) = t a t^-1. A written additively below. e1, e2, ... are the
standard generators of the cyclic factors. t^3 = 1 unless stated.

id    name            |G|   A              action s                        t^3
G01   A4               12   C2^2           e1->e2, e2->-e1-e2              1
G02   C7:C3            21   C7             x->2x                           1
G03   He3              27   C3^2           e1->e1, e2->e1+e2               1
G04   M27              27   C9             x->4x                           1
G05   C2^2:C9          36   C2^2 x C3      as A4 on C2^2, trivial on C3    gen of C3
G06   C13:C3           39   C13            x->3x                           1
G07   C4^2:C3          48   C4^2           e1->e2, e2->-e1-e2              1
G08   C19:C3           57   C19            x->7x                           1
G09   C7:C9            63   C7 x C3        x->2x on C7, trivial on C3      gen of C3
G10   C5^2:C3          75   C5^2           e1->e2, e2->-e1-e2              1
G11   C3wrC3           81   C3^3           e1->e2->e3->e1                  1
G12   (C2^2xC7):C3     84   C2^2 x C7      as A4 on C2^2, x->2x on C7      1
G13   C7^2:C3 (a)     147   C7^2           e1->2e1, e2->2e2                1
G14   C7^2:C3 (b)     147   C7^2           e1->2e1, e2->4e2                1
G15   C9^2:C3         243   C9^2           e1->e2, e2->-e1-e2              1

Things I noticed
----------------
* First guess, copying Theorem 3.1 with k = floor(m/3):
      P_m = 1/9 + 8/(9 |(G')^k|).
  Wrong already for A4, m = 3: predicts 1/3, true value is 1/2.

* m = 2 is fine, it is just 1/9 + 8/(9|G'|).

* m = 3k and m = 3k+1 agree for every group in the table. In those columns
  nothing is ever below 1/3.

* m = 3k+2 is the strange one. Mostly it is the m = 2 value again, but it
  jumps, e.g. C7:C3 at m = 5 and 17, C19:C3 at m = 8, C13:C3 at m = 17.
  No pattern that I can see.

* C7^2:C3 (a) and (b) have isomorphic G' and agree everywhere except m = 5
  and m = 17 (67/147 against 31/147). So |G'|, or even G' as an abstract
  group, is not enough. The action of t on G' has to come into the formula.

* t^3 does not seem to matter (compare G01/G05 and G02/G09).

Nothing here is proved. I have not tried m > 18 or anything bigger than 243.
```

## power\_maps\_v3.pdf

[Open the file](inputs/power_maps_v3.pdf) · PDF, 172 KB

```
--- page 1 of 3 ---
□
How often is the power map multiplicative? Finite groups with a
large abelian subgroup
CHRISTINE ARMSTRONG AND RANDY CRUZ
Department of Mathematics, Red Hills College
Draft v3, 16 August 2026
Abstract. For a finite group 
 and an integer 
 let 
 be the probability that
 for 
 chosen independently and uniformly from 
. For 
 this is the
commuting probability of 
. We compute 
 for every finite group with an abelian
subgroup of index , and find that it depends only on 
 and the derived subgroup. 
1. Introduction
The probability that two random elements of a finite group 
 commute has been studied since the
work of Gustafson [3], who showed that it is at most 
 when 
 is not abelian. It equals 
,
where 
 is the number of conjugacy classes, and it is invariant under isoclinism; see Rusin [5] and
Lescot [4]. 
Two elements 
 commute exactly when 
. This suggests replacing the exponent  by an
arbitrary exponent. 
Definition 1.1. Let 
 be a finite group and 
 an integer. We write 
Thus 
 for every 
, and 
 is the commuting probability. Groups with 
 are the
-abelian groups studied by Baer [2] and classified by Alperin [1]. So 
 measures how close 
is to being 
-abelian. 
Our first result treats groups with an abelian subgroup of index . The answer is uniform: if 
then 
where 
. This is Theorem 3.1. 
2. Notation and preliminaries
All groups are finite. We write 
, and 
 for the derived subgroup of 
. For an abelian
group  and 
 we put 
, which is a subgroup of .
Lemma 2.1. For finite groups 
 and 
 we have 
. In particular
 if 
 is abelian. 
Proof. The equation 
 holds in 
 if and only if it holds in both coordinates. If 
 is
abelian then 
.
(1)
(2)
1

--- page 2 of 3 ---
□
□
□
Lemma 2.2. Let  be an abelian normal subgroup of 
 with 
 cyclic, and let 
 be such that 
generates 
. Then the map 
,
, is a homomorphism with image 
.
Proof. Since  is abelian and normal, 
 is a homomorphism from  to . Its image
 is invariant under conjugation by , because 
, and under conjugation by ; hence
 is normal in 
. In 
 the image of  commutes with the image of , so 
 is abelian and
. The reverse inclusion is clear. 
3. Abelian subgroups of index 2
Theorem 3.1. Let 
 be a finite group with an abelian subgroup  of index , let 
, and put
. Then 
Proof. Fix 
, put 
, and write 
 for 
. Then 
 and 
. Let
, a homomorphism with image 
 by Lemma 2.2. For 
 we have
, and therefore 
We go through the four cosets of 
 in 
. If 
 then 
 always. Let 
.
Case 1: 
,
. By (4) applied to 
, if 
 the equation reads
, that is, 
. If 
 both sides acquire the same further
factor 
, and the condition is the same. 
Case 2: 
,
. Here 
. If 
 the equation reads 
,
that is, 
. If 
, then 
, and comparison with
 again gives 
.
Case 3: 
,
. Here 
 lies in . If 
 the equation reads
, that is, 
. If 
 both sides acquire the same
further factor 
, and the condition is the same. 
The map 
 is a homomorphism from  onto 
, so its kernel has order 
. In each
of the three cases the number of pairs 
 satisfying the condition is therefore 
. Adding
the 
 pairs in 
 and dividing by 
 gives (3). 
Corollary 3.2. Let 
 have an abelian subgroup of index , let 
 and 
. Then 
if and only if 
. Otherwise 
, and for every 
 this bound is attained by the
dihedral group of order 
.
Proof. The first statement is immediate from (3). If 
 then 
 and
. In the dihedral group of order 
 the derived subgroup is cyclic of order 
,
so 
 has order .
(3)
(4)
2

--- page 3 of 3 ---
Example 3.3. Table 1 lists 
 for some small groups. Here 
,
 and 
 are the dihedral,
generalised quaternion and semidihedral groups of order . All entries were confirmed by counting
pairs directly. 
Table 1. Values of 
 for groups with an abelian subgroup of index .
4. Abelian normal subgroups of index 3
[To be written.] 
5. Concluding remarks
For 
, Theorem 3.1 is the well-known formula for the commuting probability of a group with an
abelian subgroup of index . For every 
 the function 
 is invariant under isoclinism, because
 can be written as a product of commutators of words in  and . We do not know how far
 is governed by 
 alone outside the groups considered here. 
We have not looked at abelian normal subgroups of prime index 
.
References
[1] J. L. Alperin, A classification of -abelian groups, Canad. J. Math. 21 (1969), 1238–1244. 
[2] R. Baer, Factorization of -soluble and -nilpotent groups, Proc. Amer. Math. Soc. 4 (1953), 15–26. 
[3] W. H. Gustafson, What is the probability that two group elements commute?, Amer. Math. Monthly 80
(1973), 1031–1034. 
[4] P. Lescot, Isoclinism classes and commutativity degrees of finite groups, J. Algebra 177 (1995), 847–869. 
[5] D. J. Rusin, What is the probability that two elements of a finite group commute?, Pacific J. Math. 82
(1979), 237–247. 
3
```

## power\_maps\_v3.tex

[Open the file](inputs/power_maps_v3.tex) · LaTeX, 9 KB

```
% power_maps_v3.tex   -- revision for SJGT-2026-0147
% v3  CA 16 Aug 2026: referee points 2-5 done. Section 4 still a stub.
\documentclass[11pt]{amsart}
\usepackage{amssymb,amsmath,amsthm,booktabs}
\usepackage[margin=1.15in]{geometry}

\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{example}[theorem]{Example}
\newtheorem{remark}[theorem]{Remark}

\newcommand{\Pm}{P_m}
\newcommand{\ZZ}{\mathbb{Z}}
\newcommand{\abs}[1]{|#1|}
\newcommand{\floor}[1]{\lfloor #1\rfloor}

\title[How often is the power map multiplicative?]{How often is the power map multiplicative? Finite groups with a large abelian subgroup}
\author{Christine Armstrong}
\address{Department of Mathematics, Red Hills College}
\author{Randy Cruz}
\address{Department of Mathematics, Red Hills College}
\date{Draft v3, 16 August 2026}

\begin{document}

\begin{abstract}
For a finite group $G$ and an integer $m\geq 1$ let $\Pm(G)$ be the probability that $(xy)^m=x^my^m$ for $x,y$ chosen independently and uniformly from $G$. For $m=2$ this is the commuting probability of $G$. We compute $\Pm(G)$ for every finite group with an abelian subgroup of index $2$, and find that it depends only on $m$ and the derived subgroup.
% TODO CA: add sentence on index 3 once Section 4 is in
\end{abstract}

\maketitle

\section{Introduction}\label{sec:intro}

The probability that two random elements of a finite group $G$ commute has been studied since the work of Gustafson \cite{Gus}, who showed that it is at most $5/8$ when $G$ is not abelian. It equals $k(G)/\abs{G}$, where $k(G)$ is the number of conjugacy classes, and it is invariant under isoclinism; see Rusin \cite{Rus} and Lescot \cite{Les}.

Two elements $x,y$ commute exactly when $(xy)^2=x^2y^2$. This suggests replacing the exponent $2$ by an arbitrary exponent.

\begin{definition}\label{def:pm}
Let $G$ be a finite group and $m\geq 1$ an integer. We write
\begin{equation}\label{eq:def}
\Pm(G)=\frac{\abs{\{(x,y)\in G\times G : (xy)^m=x^my^m\}}}{\abs{G}^2}.
\end{equation}
\end{definition}

Thus $P_1(G)=1$ for every $G$, and $P_2(G)$ is the commuting probability. Groups with $\Pm(G)=1$ are the \emph{$m$-abelian} groups studied by Baer \cite{Bae} and classified by Alperin \cite{Alp}. So $\Pm(G)$ measures how close $G$ is to being $m$-abelian.

Our first result treats groups with an abelian subgroup of index $2$. The answer is uniform: if $h=\floor{m/2}$ then
\begin{equation}\label{eq:thmA}
\Pm(G)=\frac{1}{4}+\frac{3}{4\,\abs{(G')^{h}}},
\end{equation}
where $(G')^{h}=\{c^h : c\in G'\}$. This is Theorem \ref{thm:index2}.

% TODO CA: state the index 3 theorem here once Section 4 is settled

\section{Notation and preliminaries}\label{sec:prelim}

All groups are finite. We write $[x,y]=xyx^{-1}y^{-1}$, and $G'$ for the derived subgroup of $G$. For an abelian group $B$ and $k\geq 0$ we put $B^k=\{b^k : b\in B\}$, which is a subgroup of $B$.

\begin{lemma}\label{lem:product}
For finite groups $G$ and $H$ we have $\Pm(G\times H)=\Pm(G)\,\Pm(H)$. In particular $\Pm(G\times H)=\Pm(G)$ if $H$ is abelian.
\end{lemma}

\begin{proof}
The equation $(xy)^m=x^my^m$ holds in $G\times H$ if and only if it holds in both coordinates. If $H$ is abelian then $\Pm(H)=1$.
\end{proof}

\begin{lemma}\label{lem:derived}
Let $A$ be an abelian normal subgroup of $G$ with $G/A$ cyclic, and let $t\in G$ be such that $tA$ generates $G/A$. Then the map $\gamma: A\to A$, $\gamma(a)=[a,t]$, is a homomorphism with image $G'$.
\end{lemma}

\begin{proof}
Since $A$ is abelian and normal, $\gamma(a)=a\cdot(tat^{-1})^{-1}$ is a homomorphism from $A$ to $A$. Its image $C$ is invariant under conjugation by $t$, because $t\gamma(a)t^{-1}=\gamma(tat^{-1})$, and under conjugation by $A$; hence $C$ is normal in $G$. In $G/C$ the image of $t$ commutes with the image of $A$, so $G/C$ is abelian and $G'\leq C$. The reverse inclusion is clear.
\end{proof}

\section{Abelian subgroups of index 2}\label{sec:index2}

\begin{theorem}\label{thm:index2}
Let $G$ be a finite group with an abelian subgroup $A$ of index $2$, let $m\geq 1$, and put $h=\floor{m/2}$. Then
\begin{equation}\label{eq:index2}
\Pm(G)=\frac{1}{4}+\frac{3}{4\,\abs{(G')^{h}}}.
\end{equation}
\end{theorem}

\begin{proof}
Fix $t\in G\setminus A$, put $z=t^2\in A$, and write $\varphi(a)=tat^{-1}$ for $a\in A$. Then $\varphi^2=1$ and $\varphi(z)=z$. Let $\gamma(a)=[a,t]=a\varphi(a)^{-1}$, a homomorphism with image $G'$ by Lemma \ref{lem:derived}. For $b\in A$ we have $(bt)^2=b\varphi(b)z\in A$, and therefore
\begin{equation}\label{eq:pow}
(bt)^{2h}=(b\varphi(b)z)^h,\quad (bt)^{2h+1}=(b\varphi(b)z)^h\,bt.
\end{equation}
We go through the four cosets of $A\times A$ in $G\times G$. If $x,y\in A$ then $(xy)^m=x^my^m$ always. Let $a,b\in A$.

\emph{Case 1: $x=a$, $y=bt$.} By \eqref{eq:pow} applied to $xy=abt$, if $m=2h$ the equation reads $(a\varphi(a))^h(b\varphi(b)z)^h=a^{2h}(b\varphi(b)z)^h$, that is, $\gamma(a)^h=1$. If $m=2h+1$ both sides acquire the same further factor $abt$, and the condition is the same.

\emph{Case 2: $x=at$, $y=b$.} Here $xy=a\varphi(b)t$. If $m=2h$ the equation reads $(a\varphi(a)b\varphi(b)z)^h=(a\varphi(a)z)^hb^{2h}$, that is, $\gamma(b)^h=1$. If $m=2h+1$, then $x^my^m=(a\varphi(a)z)^h\,a\,\varphi(b)^{2h+1}t$, and comparison with $(a\varphi(a)b\varphi(b)z)^h\,a\varphi(b)t$ again gives $\gamma(b)^h=1$.

\emph{Case 3: $x=at$, $y=bt$.} Here $xy=a\varphi(b)z$ lies in $A$. If $m=2h$ the equation reads $(a\varphi(b)z)^{2h}=(a\varphi(a)z)^h(b\varphi(b)z)^h$, that is, $\gamma(ab^{-1})^h=1$. If $m=2h+1$ both sides acquire the same further factor $a\varphi(b)z$, and the condition is the same.

The map $c\mapsto\gamma(c)^h$ is a homomorphism from $A$ onto $(G')^h$, so its kernel has order $\abs{A}/\abs{(G')^h}$. In each of the three cases the number of pairs $(a,b)$ satisfying the condition is therefore $\abs{A}^2/\abs{(G')^h}$. Adding the $\abs{A}^2$ pairs in $A\times A$ and dividing by $\abs{G}^2=4\abs{A}^2$ gives \eqref{eq:index2}.
\end{proof}

\begin{corollary}\label{cor:index2}
Let $G$ have an abelian subgroup of index $2$, let $m\geq 2$ and $h=\floor{m/2}$. Then $\Pm(G)=1$ if and only if $(G')^h=1$. Otherwise $\Pm(G)\leq 5/8$, and for every $m\geq 2$ this bound is attained by the dihedral group of order $8h$.
\end{corollary}

\begin{proof}
The first statement is immediate from \eqref{eq:index2}. If $(G')^h\neq 1$ then $\abs{(G')^h}\geq 2$ and $\Pm(G)\leq 1/4+3/8=5/8$. In the dihedral group of order $8h$ the derived subgroup is cyclic of order $2h$, so $(G')^h$ has order $2$.
\end{proof}

\begin{example}\label{ex:index2}
Table \ref{tab:index2} lists $\Pm(G)$ for some small groups. Here $D_n$, $Q_n$ and $SD_n$ are the dihedral, generalised quaternion and semidihedral groups of order $n$. All entries were confirmed by counting pairs directly.
\end{example}

\begin{table}[ht]
\caption{Values of $\Pm(G)$ for groups with an abelian subgroup of index $2$.}\label{tab:index2}
\begin{tabular}{lccccc}
\toprule
$G$ & $\abs{G'}$ & $m=2,3$ & $m=4,5$ & $m=6,7$ & $m=8,9$ \\
\midrule
$D_8$ & $2$ & $5/8$ & $1$ & $5/8$ & $1$ \\
$D_{10}$ & $5$ & $2/5$ & $2/5$ & $2/5$ & $2/5$ \\
$Q_{16}$ & $4$ & $7/16$ & $5/8$ & $7/16$ & $1$ \\
$SD_{16}$ & $4$ & $7/16$ & $5/8$ & $7/16$ & $1$ \\
$C_3\times D_6$ & $3$ & $1/2$ & $1/2$ & $1$ & $1/2$ \\
$D_{24}$ & $6$ & $3/8$ & $1/2$ & $5/8$ & $1/2$ \\
\bottomrule
\end{tabular}
\end{table}

\section{Abelian normal subgroups of index 3}\label{sec:index3}

% *** STUB -- Section 4 goes here ***
[To be written.]

\section{Concluding remarks}\label{sec:remarks}

For $m=2$, Theorem \ref{thm:index2} is the well-known formula for the commuting probability of a group with an abelian subgroup of index $2$. For every $m$ the function $\Pm$ is invariant under isoclinism, because $(xy)^my^{-m}x^{-m}$ can be written as a product of commutators of words in $x$ and $y$. We do not know how far $\Pm(G)$ is governed by $G'$ alone outside the groups considered here.

We have not looked at abelian normal subgroups of prime index $p\geq 5$.

\begin{thebibliography}{9}

\bibitem{Alp} J. L. Alperin, A classification of $n$-abelian groups, \emph{Canad. J. Math.} 21 (1969), 1238--1244.

\bibitem{Bae} R. Baer, Factorization of $n$-soluble and $n$-nilpotent groups, \emph{Proc. Amer. Math. Soc.} 4 (1953), 15--26.

\bibitem{Gus} W. H. Gustafson, What is the probability that two group elements commute?, \emph{Amer. Math. Monthly} 80 (1973), 1031--1034.

\bibitem{Les} P. Lescot, Isoclinism classes and commutativity degrees of finite groups, \emph{J. Algebra} 177 (1995), 847--869.

\bibitem{Rus} D. J. Rusin, What is the probability that two elements of a finite group commute?, \emph{Pacific J. Math.} 82 (1979), 237--247.

\end{thebibliography}

\end{document}
```
