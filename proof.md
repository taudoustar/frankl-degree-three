# A pairing argument for generator degree at most three

*Research draft. The argument awaits independent review. No priority claim is made.*

## 1. Statement

Let $\mathcal G$ be a finite nonempty family of distinct nonempty finite sets, called edges. Let $\mathcal F$ consist of the distinct unions of subfamilies of $\mathcal G$, including the empty union. We call the members of $\mathcal F$ rows.

**Claim.** Suppose every point belongs to at most three edges. For every positive weight $w$ on the rows satisfying $w(X)\le w(Y)$ whenever $X\subseteq Y$, we have

$$
\max_v\ \frac{\sum_{X\ni v}w(X)}{\sum_{X\in\mathcal F}w(X)}\ \ge\ \frac12.
$$

No restriction is imposed on inclusions between edges. Taking all weights equal gives the usual half-frequency assertion. If the empty set was omitted, give it the minimum weight of the other rows, apply the claim, and then remove it. This strictly increases the positive frequency obtained.

The proof transfers score from a row to its subsets. A parent edge is handled through the score of a child. The last two sections on accounting explain how to adjust a previous transfer when two parents become full together.

## 2. Reduction and notation

Identify points with identical membership in the generators. This preserves the order on rows and edges and the frequency of each retained point. Now three distinct edges have at most one common point. Otherwise two such points would belong to exactly the same three edges.

If an edge $e$ has size one or two, give a row $X$ score $2|X\cap e|-|e|$. Match each row disjoint from $e$ to $X\cup e$. This is injective, the image has at least the same weight, and all other scores are nonnegative. Summing proves the claim. Assume henceforth that all edges have size at least three.

Call an edge properly contained in another edge a **child**. Each child $c$ has exactly one **parent** $p(c)$, since three edges cannot share three points. There is no chain of three edges. Denote the disjoint classes of children, parents, and remaining **ordinary** edges by $C,P,N$. For each parent $p$, fix one child $d(p)$.

A point in a child is **special**. All other points are **regular**. Write $T_g,L_g$ for the special and regular points of an ordinary edge $g$. If $x\in T_g$, exactly three edges contain $x$, namely $g$, one child $c$, and its parent.

## 3. Score

For each $e\in C\cup N$ choose nonnegative point weights on $e$. Write $\alpha_e(S)$ for their sum on $S\cap e$, and $a_e=\alpha_e(e)>0$. The cell $(X,e)$ starts with score

$$
s_e(X)=2\alpha_e(X)-a_e.
$$

Parents have no cells. We transfer nonnegative amounts between cells in the same row or from a row $B$ to a row $X\subseteq B$. A transfer of size $t$ changes the weighted total by $t(w(X)-w(B))\le0$. Transfers are settled simultaneously. It suffices to make every final balance nonnegative, since the initial weighted total equals

$$
\sum_v \left(2\sum_{X\ni v}w(X)-\sum_{X\in\mathcal F}w(X)\right)
\sum_{e\in C\cup N}\alpha_e(\{v\}),
$$

and the point weights have positive total.

At a fixed row $X$, an edge $e$ is **full** if $e\subseteq X$. For every other edge define

$$
R_e=e\setminus X,\qquad D_e=\{f\ne e: f\text{ is not full and }R_f\subseteq R_e\}.
$$

The edges that become full upon adding $e$ are precisely $e$ and the members of $D_e$. Every row is the union of its full edges. Write $R_e(X),D_e(X)$ where necessary.

## 4. Point weights and reserved amounts

On a child distribute total weight $2$ uniformly. For an ordinary edge $g$ we also choose nonnegative numbers $b_{g,x}$ with sum at most $a_g$. These partition part of a full cell's initial score into amounts that can be spent separately. Write $b_g(S)$ for their sum on $S\cap g$. Unspecified entries are zero. Let $a_g=1+\delta_g$ and $r=|L_g|$.

* **No special points.** Set $\delta_g=0$. Choose three points of $g$ contained together in no other edge. To do this, first choose any point. For each of the at most two other edges through it, choose a point of $g$ outside that edge. This is possible since $g$ has no parent. Extend to three distinct points as needed. On each chosen point set $\alpha=b=1/3$.
* **Special points and $r\ge2$.** Set

$$
\delta=\delta_g=\frac{1}{2(r+1)},\qquad
t=\frac14+\frac{\delta}{2},\qquad
u=\frac{1+\delta-t}{r}.
$$

On every regular point set $\alpha=u$ and $b=u-\delta/2$. On one special point set $\alpha=t$ and $b=1/2$. We have $u\ge\delta$, $u-\delta/2=(1/2+\delta)/r\le1/3$, and $\sum b=1+\delta$.

* **One regular point.** Set $\delta_g=1/2$. Put weight $1/2$ on the regular point and on each of two special points. Set $b=1/4$ only on the regular point.
* **All points special.** Set $\delta_g=1/2$. Put weight $1/2$ on each of three points. Set all $b$ to zero.

## 5. First matching

For an ordinary edge $g$ not full at $X$, if $D_g$ is empty, transfer $a_g$ from $(X\cup g,g)$ to $(X,g)$. For a child $c$ not full at $X$, make the analogous transfer of $2$ if $D_c\setminus\{p(c)\}$ is empty. This allows the parent to become full as well. Section 12 will reduce certain child transfers.

For a fixed full cell $(B,e)$, the source row of the match is reconstructed by taking the union of all full edges of $B$ except $e$ and, in the child case, its parent. Indeed, the parent could not already be full when the child was missing. Thus each full cell is used at most once. A full cell not used in this matching is called **free**.

After this step a nonfull cell has available score $2\alpha_e(X)$ and a fee of zero if matched or $a_e$ otherwise. To assign a fee to a cell means that the cell transfers that amount to the cell incurring the fee. Self-payment means the fee is simply deducted locally.

If $B=X\cup f$ also makes an ordinary edge $g\ne f$ full, then $(B,g)$ is free. Indeed a first match there would come from a row containing $f$ and all full edges of $X$, hence already containing $B$.

## 6. Fees of children

If $E_c=D_c\setminus\{p(c)\}$ is nonempty, split the child's fee of $2$ equally among its members. For each $f\in E_c$, $R_f$ is a singleton $\{x\}$ since it is contained in $c,p(c),f$. These are all the edges through $x$.

* If $f$ is a child, its parent is $p(c)$. It can pay the share of at most $2$ since it has available score $4(1-1/|f|)\ge8/3$ and only $c$ can charge it.
* If $f$ is a parent $q$ and $R_c=\{x\}$, let $c$ pay its own fee instead. It has at least $8/3$ available, $E_c=\{q\}$ and no other fee can be assigned to it. If $|R_c|>1$, then $D_q$ is empty since $c,p(c)$ both lack more than $x$. Use Section 11.
* If $f$ is ordinary, the only fee it can be assigned here is from $c$. When $E_c=\{f\}$, transfer $b_{f,x}$ from the free cell $(X\cup c,f)$ to $(X,f)$. When $|E_c|\ge2$ the charge is at most $1$ and we take no such transfer. Sections 8 and 10–11 justify this accounting.

An ordinary edge $g$ can charge a child $c$ in Section 7 only if $R_c\subseteq g$. Again $R_c$ is a singleton and its carriers are $c,p(c),g$. The only possible charge to the child is then at most $3/2$, covered by the same $8/3$ bound.

## 7. Fees of ordinary edges

Suppose $D_g$ is nonempty for an ordinary edge $g$. If it contains a child, assign the entire fee $a_g\le3/2$ to one such child. Otherwise handle $\delta_g$ by Section 10 and distribute the remaining unit as follows.

Call a nonfull parent $p$ **terminal** if every member of $D_p$ is a parent with residual equal to $R_p$. This includes the empty $D_p$. Make a list of targets.

1. Each ordinary edge in $D_g$ is one target.
2. Group the terminal parents in $D_g$ by equal residual. Each group is one target.

If the list is nonempty, split the unit equally among the targets. Each charge is either $1$ or at most $1/2$. Sections 11–13 pay the charges to parent groups.

If there is no target, all members of $D_g$ are parents tied with $g$, meaning their residuals equal $R_g$. Indeed, if there were a strictly smaller residual, a minimal one among these would yield a terminal group. In this case charge the unit to $g$ itself. When $D_g=\{p\}$, transfer $b_g(R_g)$ from $(X\cup p,g)$ to $(X,g)$. Only $p,g$ become full, and $X\cup p=X\cup g$.

**Sole ordinary target.** If the list consists only of $e\in N$, every other member of $D_g$ is a parent whose residual contains $R_e$. Otherwise a minimal residual inside one failing that condition gives another target. Consequently there can be at most one such omitted parent, since $R_e$ is nonempty and already contained in $e,g$.

## 8. Disjoint use of ordinary full cells

If $g$ assigns a charge to $e\in N$ in Section 7, transfer $b_e(R_e)$ from $(B,e)$ to $(X,e)$, with $B=X\cup g$, in either of the following cases.

1. $D_g=\{e\}$.
2. $D_g=\{e,p\}$ with $p\in P$, $D_e=\{p\}$ and $R_e=R_p$.

In the second case $R_e$ is a singleton carried by $e,p,g$. Both full cells are free by Section 5.

Fix $(B,e)$ and a point $x$ of $e$. Consider all the withdrawals from this cell in Sections 6–8 that use the portion $b_{e,x}$. In each such withdrawal $x$ is absent from the requesting row $X$.

* If $x$ is special, only Section 6 can use it. The child $c$ and its parent $p$ are determined by $x,e$. Since $E_c=\{e\}$ and $p$ was not full at $X$, the row $X$ is the union of the full edges of $B$ other than $e,c,p$.
* If $x$ is regular, look at the full edges of $B$ other than $e$ containing $x$. All of them became full in this move. If there is exactly one, an ordinary one determines case 1 and a parent determines the self-payment withdrawal of Section 7. Omit this edge and $e$ to recover $X$. If there are two, only case 2 applies. They are the parent $p$ and the ordinary edge $g$. Omit $e,p,g$ to recover $X$.

Thus the residuals used for any one full cell are pairwise disjoint. All withdrawals together cost at most $\sum_x b_{e,x}\le a_e$.

## 9. Ordinary cells with only regular points missing

Fix an ordinary edge $e$ with $\varnothing\ne R=R_e\subseteq L_e$. After setting aside $\delta_e$, the available amount is

$$
Q=2\alpha_e(X)-\delta_e=2+\delta_e-2\alpha_e(R).
$$

Each charge coming from another ordinary edge corresponds to an edge containing $R$. A self-charge corresponds to at least one parent containing $R$. Thus there are at most two charges.

**Singleton.** If $R=\{x\}$, Section 4 gives $Q\ge 2-2b_{e,x}$ and $b_{e,x}\le1/3$. One charge is always covered. For two charges, each charge of size $1$ obtains a withdrawal of $b_{e,x}$.

Indeed, if both come from ordinary edges, all three incidences at $x$ are used. A unit charge has only one target, and no parent can be omitted by the sole-target observation in Section 7. This gives case 1 of Section 8. If one charge is a self-charge, exactly one parent $p$ is tied with $e$, providing the Section 7 withdrawal. The other source $g$ has $e,p\in D_g$ and, if its charge is $1$, those are all the members of $D_g$ by the same observation. This gives case 2 of Section 8. Each charge therefore costs at most $1-b_{e,x}$ net.

**Two or more missing points.** There is at most one charge. If it is $1$, it gets a withdrawal $b_e(R)$ as above, since only one other edge can contain $R$. It suffices that $Q\ge1/2$ and $Q+b_e(R)\ge1$. When $e$ has no special point, the existence of a charge implies $\alpha_e(R)\le2/3$ by the choice of the triple, and $b_e(R)=\alpha_e(R)$. Otherwise $r\ge2$. Both quantities are minimized at $R=L_e$, where $Q=2t-\delta_e=1/2$ and $Q+b_e(R)=1+\delta_e$.

## 10. Supplements and missing special points

Consider a row $X$ at which Section 7 requires a separate payment of $\delta_g$. If $2\alpha_g(X)\ge\delta_g$, reserve it locally. Otherwise every positive-weight point is missing, as each positive point weight is at least $\delta_g/2$. In particular $X$ contains no regular point of $g$, and all its selected special points are missing.

Take any $f\in D_g$. Then $\varnothing\ne R_f\subseteq L_g$. Indeed, any special point in $R_f$ would force $f$ to be the corresponding child or its parent, putting the child in $D_g$, contrary to this branch of Section 7. Set

$$
Y=X\cup f=X\cup R_f.
$$

Transfer $\delta_g$ from $(Y,g)$ to $(X,g)$. This can happen at most once per supplying cell, because $X=Y\setminus L_g$. The supplying cell still lacks every selected special point, so it was not used in Section 9.

Now check every ordinary cell missing a special point. No other ordinary edge can contain its residual. It cannot have a Section 7 self-charge either, since a parent tied with it would put the corresponding child in its dependency set.

* If it also lacks regular points, it cannot be charged by a child. If it supplies a supplement, it contains at least one regular point of weight at least $\delta_g$. Thus it has at least $2\delta_g$, enough for both its own supplement and one sent to another row. A cell that needs a supplement and cannot pay locally has already received one by the preceding construction.
* If it lacks only special points, it has no local supplement to pay. Any edge in its dependency set forces a child into that set. With at least two missing points, no child can charge this cell. Any supplement sent is covered as above.
* If it lacks just one special point $x$, a child may charge it up to $2$. When $r=0$ or $1$, the cell has at least $2$ available and cannot supply a supplement, which would require at least two selected special points to remain missing. For $r\ge2$ an unselected $x$ also leaves at least $2$ and cannot occur at a supplement source. For the selected point, even after sending a supplement there remains

$$
2(1+\delta_g-t)-\delta_g=3/2.
$$

A full charge of $2$ obtains $b_{g,x}=1/2$ from Section 6, and any smaller charge is at most $1$.

## 11. One parent becomes full

Suppose $D_p(X)$ is empty for a nonfull parent $p$. Put $B=X\cup p$ and $c=d(p)$. Then $c$ is full at $X$, and $(B,c)$ is free. Indeed the only possible first match comes from the union of all full edges of $B$ except $c,p$. This is contained in $X$, and adding $c\subseteq X$ cannot give $B$. Also $X$ can be recovered from $B,p$ by omitting $p$ from the full edges and taking the union. Hence $2$ is available at $(B,c)$ for payments at $X$. Distinct parents use distinct chosen children.

If Section 6 charges this parent, $R_p$ is a special singleton carried by $p$, the charging child, and that child's parent. There is no ordinary charge, so the cost is at most $2$. If Section 7 charges this parent, $R_p$ consists of regular points only. At most two ordinary edges can charge it, each at most $1$.

There is an additional use in the next section. It occurs at most once and only where the usual cost is at most $1$.

## 12. Adjusting the matching for two tied parents

Suppose an ordinary edge $g$ assigns $s\le1$ to a group of more than one terminal parent in Section 7. The group consists of exactly two parents $p,q$ and

$$
R_p(X)=R_q(X)=\{z\},\qquad z\in g\cap p\cap q.
$$

Here $z$ is regular. Choose one parent $p$ of the two and put $c=d(p)$. At $X$, $c$ is full and $p$ is not. Pay $s$ from $(X,c)$. This happens at most once for the cell since $p$ and $X$ determine $z$, hence $q,g$. This is separate from Section 11, where the parent at the paying full cell is full.

If $(X,c)$ was free there is enough score. Otherwise let $A$ be its first-match partner, so $X=A\cup c$. Write $H=X\setminus A$. Reduce the original transfer from $(X,c)$ to $(A,c)$ from $2$ to $2-s$. It remains to cover the reduction at $(A,c)$.

**If $H\subseteq q$**, then $H$ is a singleton carried by $c,p,q$. Thus $(A,c)$ had at least $8/3$ available after the original matching and no charge from an ordinary edge or another child. It can absorb the reduction.

**If $H\not\subseteq q$**, then

$$
R_q(A)=\{z\}\cup(H\cap q),\qquad D_q(A)=\varnothing .
$$

To see the second fact, going from $X$ back to $A$ loses only the full edge $c$ because $p$ was already nonfull at $X$. Adding $q$ at $X$ makes only $p,q$ full. As $A\cup q\subseteq X\cup q$, the only candidates besides $q$ at $A$ are $p,c$. A point of $H\setminus q$ prevents both from becoming full.

Use Section 11 to transfer $s$ from $(A\cup q,d(q))$ to $(A,c)$. There is no transfer between $A\cup q$ and $X$, which may be incomparable.

## 13. No double spending in the adjustment

Fix $A,q$ in this last construction. Since $H\subseteq c\subsetneq p$, the set $H\cap q$ has size at most one.

* If $R_q(A)=\{z\}$, its carriers are $q,p,g$. Only $g$ can make a usual Section 11 request, of at most $1$. The other parent $p$ is determined by $q,z$, hence so are $c=d(p)$ and $X=A\cup c$. There can be only one additional request.
* If $R_q(A)=\{z,y\}$, then $z$ is regular and $y$ is special, carried by $c,p,q$. No ordinary edge or child contains both points, so there is no usual request. Again $q,z$ determine $p,c,X$ uniquely.

In either case at most $2$ is spent. Section 11 already showed that the paying full cell determines $A$.

This accounts for every cell. Matched full cells pay at most their initial credit. Free ordinary full cells use disjoint portions by Section 8. A full child is used in disjoint ways according to whether its parent is full or not, as checked in Sections 11–13. Nonfull children are covered by Sections 6 and 12, and nonfull ordinary edges by Sections 9–10. All transfers go to subsets, so Section 3 proves the claim. $\square$

## 14. Worked example

Write point sets as strings of digits. Take the generators in [nested.json](examples/nested.json), in order,

$$
p=03467,\quad h=012,\quad g=135,\quad q=34578,\quad d=578,\quad c=046.
$$

At $X=c\cup d=045678$, both parents $p,q$ lack only $3$, and $g$ lacks $1,3$. Adding $g$ makes both parents full, so Section 7 assigns one unit to their group.

Originally $A=d=578$ is matched to $X$ by adding $c$. Reduce the transfer from $(X,c)$ to $(A,c)$ from two to one. Use the freed unit at $X$ to pay the fee for $g$. At $A$, the edge $q$ lacks $3,4$ and adding it makes no other edge full. Thus $(A\cup q,d)=(q,d)$ is free and can supply one unit to $(A,c)$. The rows $q$ and $X$ are incomparable. Both transfers end at their common subset $A$.

The [example certificate](examples/certificate.json) includes the transfers from masks 497 and 440 to mask 416, each with amount one. There are 24 distinct unions.

For background see [Knill on generator degree two](https://arxiv.org/abs/math/9409215) and [Davis on quantitative all-point bounds under additional hypotheses](https://itsdavis.com/solved-conjectures/results/frankl-generator-families/). The claim here concerns the existence of one point and is confined to generator degree at most three.
