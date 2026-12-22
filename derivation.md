# A 29-Vertex Coloring for Two Seven-Vertex Blades

## Target

[Budden and Prange, *Utilitas Mathematica* 123 (2025), §4, Conjecture 4.1, p. 176](https://combinatorialpress.com/article/um/Volume%20123/ramsey-theory-for-a-generalized-fan-versus-triangles.pdf#page=12) predict
$$
gr(F_{t,n},\underbrace{K_3,\ldots,K_3}_{s})=
\begin{cases}
tn\,5^{s/2}+1 & s \text{ even},\\
2tn\,5^{(s-1)/2}+1 & s \text{ odd}.
\end{cases}
$$

Here $F_{t,n}$ has one central vertex joined to $n$ vertex-disjoint copies of $K_t$. The number on the left is the least order of a complete graph such that every edge coloring with a palette of $s+1$ colors and no rainbow triangle contains a fan in the first color or a triangle in one of the other colors. The subgraphs may have extra edges. The authors specify $t\ge2,s\ge1$, leaving the blade count $n$ implicit. We use $n=2$, a value in both of their main theorems and in the [external survey's account of their work, §5.7(i)](https://www.cs.rit.edu/~spr/ElJC/ejcram18.pdf#page=42).

## A coloring on 29 vertices

Take $t=7,n=2,s=1$, so the conjectured value is 29. In $\mathbb Z/29\mathbb Z$, color $xy$ blue when
$$
x-y\in S=\{\pm1,\pm3,\pm7,\pm12\},
$$
red otherwise. Two colors automatically satisfy the Gallai condition.

For $d=1,\ldots,14$, direct subtraction of the eight elements of $S$ gives the following counts. Each entry counts the elements $x\in S$ with $x-d\in S$. The count is unchanged on negating $d$.

| $d$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $\lvert S\cap(d+S)\rvert$ | 0 | 3 | 0 | 4 | 3 | 3 | 0 | 2 | 2 | 4 | 2 | 0 | 2 | 3 |

The zeros at $1,3,7,12$ show that adjacent blue vertices have no common blue neighbor. There is no blue triangle. Thus each blue neighborhood $v+S$ is a red $K_8$.

**Every red $K_8$ is such a neighborhood.** Consider its eight clockwise gaps, which sum to 29. No run of consecutive gaps can sum to $1,3,7$ or $12$, as that would make the endpoints blue-adjacent. Every gap is at least 2 and every odd gap at least 5. Also a 2 and a 5 cannot touch.

The number of odd gaps is odd. Five or more cost at least $5\cdot5+3\cdot2=31$. If there is just one, halve the seven consecutive even gaps. Their eight partial sums, including 0, are distinct integers between 0 and 12. Two differing by 6 would give a prohibited run of length 12 before halving. Yet $\{0,6\},\{1,7\},\ldots,\{5,11\},\{12\}$ allow at most seven choices. There must therefore be three odd gaps.

Three 5s and five 2s use 25 of the 29 units. The four extra units leave at least one 5 and at least one 2. To keep these apart around the circle one needs at least two other entries, one in each direction between a chosen 5 and a chosen 2. Each costs at least two extra units. Both must be 4s, since increasing 5 by two gives the forbidden 7. Thus the cyclic gaps are
$$
2,2,2,4,5,5,5,4.
$$
This is exactly the pattern of $S$, starting at residue 26, so the clique is a translate.

A red $F_{7,2}$ is equivalent to two red $K_8$'s sharing exactly one vertex, the center. The table has no entry equal to 1. The coloring avoids both targets, hence
$$
gr(F_{7,2},K_3)\ge30>29.
$$

Taking five disjoint copies and coloring edges between blocks according to the two complementary 5-cycles in two fresh colors preserves avoidance. A triangle meeting two blocks has equal cross edges. A triangle in three blocks uses two colors and cannot be monochromatic. A connected red fan must stay in one block. Iteration gives a lower bound of $29\cdot5^j+1$ against $28\cdot5^j+1$ for $s=2j+1$, $j\ge0$.

## Scope and prior work

* [Radziszowski, *Small Ramsey Numbers*, revision 18 (2026)](https://www.cs.rit.edu/~spr/ElJC/ejcram18.pdf#page=42) specifically credits [BudPra] with the case $t=3,n=2,s=1$ on p. 42. The [bibliography entry](https://www.cs.rit.edu/~spr/ElJC/ejcram18.pdf#page=95) names the paper. A [follow-up by the original authors](https://combinatorialpress.com/cn-articles/volume-236/the-star-critical-gallai-ramsey-number-gr_f_32-k_3-k_3-and-related-critical-colorings/) repeats the conjecture in §4 and uses their $t=3,n=2,s=2$ result in §2.


