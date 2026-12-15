
## 1. Pieces' Position

### 1.1 Swaps, Cycles, and Parity

Given a list of distinct elements $L = [a_1, a_2, a_3, \dots, a_n]$, we define a $\text{swap}$ as the move that exchanges two elements of the list, e.g.:

$$\text{swap}(L, a_1, a_2) = [a_2, a_1, a_3, \dots, a_n]$$

We associate a base position with each element, when every element is in its base position, we consider the list sorted.

If from each element we draw an arrow pointing to its base position, we notice that cycles are formed. Elements that are already in their base position form cycles of length $1$.

<p align="center">
  <img src="images/cycles_example.png" alt="Cycles formation" height="120">
</p>

If we perform a swap between two elements in two different cycles, we see that they merge into a single cycle.

<p align="center">
  <img src="images/cycles_merge.png" alt="Merging cycles" height="120">
</p>

If we perform a swap between two elements in the same cycle, we see that it splits into $2$ cycles.

<p align="center">
  <img src="images/cycles_split.png" alt="Splitting a cycle" height="120">
</p>

As a result, applying any swap can only increase or decrease the number of cycles by $1$.

We define the **parity** of a list (or configuration) as the parity of the number of cycles formed by its elements.

> **(1)** Applying any even (odd) number of swaps results in the final parity of the list being identical (opposite) to the initial one.

If the final configuration is the same as the initial one, its parity remains unchanged. From **(1)**, it follows that:

> **(2)** Any sequence of swaps that does not change the initial order of the elements must consist of an even number of swaps.

From any configuration, it is always possible to return to the base configuration by repeatedly swapping elements within cycles of length $> 1$, until the number of cycles equals the number of elements and the list is sorted. Since every swap is reversible, we can also reach any configuration from the base configuration. Applying **(1)**, it follows that:

> **(3)** Starting from a configuration of a given parity, it is always possible to reach any configuration with the same parity using an even number of swaps.

*(See [Experiment 1](../experiments/experiment_01.ipynb))*

### 1.2 Tracking Piece Positions

To track the positions of the Rubik's Cube movable pieces, we define a set of positions and associate a base position with each piece. We define this base position as the one the piece occupies when the cube is solved.

Since a corner cannot take the position of an edge and vice versa, we can split this into two independent sets of positions ($8$ for corners and $12$ for edges).

We number the possible positions of corners and edges separately and arbitrarily. This numbering is not based on absolute position in space, but rather on the $6$ center squares, whose relative positions cannot be changed. This has the advantage that rotating the entire cube does not count as a displacement of the pieces. Indeed, rotating the whole cube in space cannot change whether it is solved or not.

<p align="center">
  <img src="images/cube_positions.png" alt="Cube_Positions" height="400">
</p>

Therefore, when the cube is solved, if we draw arrows from each piece to its base position, the sets of corners and edges are characterized by $8$ and $12$ cycles of length $1$, respectively.

### 1.3 Allowed Moves

Let us now characterize the possible moves on the cube. We can rotate by $90^\circ$, $180^\circ$, or $270^\circ$ clockwise or counterclockwise:
1. the outer faces of the cube;
2. the inner layers (middle slices).

All of these rotations can be obtained by repeating a $90^\circ$ rotation. Moreover, viewed from the same direction along the rotation axis, a $90^\circ$ clockwise (counterclockwise) rotation of an inner layer is equivalent to a $90^\circ$ counterclockwise (clockwise) rotation of both outer faces parallel to it, combined with a $90^\circ$ clockwise (counterclockwise) rotation of the entire cube. Since we know the latter has no effect on piece positions, without loss of generality, we can consider only $90^\circ$ rotations of the outer faces.

### 1.4 Effect of Outer Face Rotations

When we rotate an outer face by $90^\circ$, we cause a cyclic shift of the corners and edges on that face in the same direction. In the case of a 3x3 cube, this displacement is equivalent to applying an odd number of swaps to both the corner set and the edge set:

<p align="center">
  <img src="images/face_rotation_swaps.png" alt="Outer face rotation as swaps" height="400">
</p>

Therefore, applying **(1)**, every $90^\circ$ rotation of an outer face changes the parity of both the corner set and the edge set. Since both sets start with the same parity, it follows that:

> **(4)** Regardless of the sequence of face rotations applied to the cube, the corner set and the edge set always have the same parity.

### 1.5 Position Constraints

So far we are considering only the positions of the pieces and not their orientation. Therefore, the position of a piece does not change if it is rotated in place.

Consider the configuration in which the cube is solved except for $2$ corners whose positions have been swapped. The corner set consists of $6$ cycles of length $1$ and $1$ cycle of length $2$ (containing the two swapped pieces), giving a total of $7$ cycles and thus odd parity. Meanwhile, since the edge set is sorted, it has $12$ cycles of length $1$ and thus even parity.

<p align="center">
  <img src="images/swapped_corners.png" alt="Two swapped corners configuration" width="300">
</p>

From **(4)**, it follows that starting from a solved cube, there is no sequence of face rotations that can produce this configuration. In general, it is not possible to reach configurations in which the edge set and the corner set have opposite parity.

[Experiment 2](../experiments/experiment_02.ipynb) shows two sequences of moves that allow applying $2$ arbitrary swaps to the corner set while leaving the edges unchanged, and vice versa.

Therefore, starting from the solved cube, from (3) we known that we can reach any even parity configuration by repeatedly applying these $2$-swap. To reach configurations where both sets have odd parity, it suffices to first apply a single $90^\circ$ outer face rotation, which brings both sets to odd parity, and then proceed in the same way using **(3)**. Combining this with **(4)**, we can conclude that:

> **(5)** Using the allowed moves of the 3x3 Rubik's Cube, a configuration of piece positions is reachable if and only if the edge set and the corner set have the same parity.

## 2. Piece Rotation

### 2.1 Tracking Piece Rotation

Now we analyze the rotation constraints starting with the corners, the same reasoning can later be applied to the edges to draw similar conclusions.

Assume we observe each corner so that all $3$ of its exposed faces are visible. When numbering the faces of a corner clockwise with respect to the fixed center pieces, we see that there are $3$ possible numberings, depending on which face we start counting from.

We define the relative rotation of a numbering $B$ with respect to a numbering $A$ as the minimum number of clockwise rotations $R$ that $A$ must undergo to match $B$:

$$p(B, A) = k \bmod 3, \quad \text{where } R^k(A) = B \qquad (6)$$

<p align="center">
  <img src="images/relative_rotations.png" alt="Relative rotations" width="400">
</p>

Therefore, by numbering the $3$ colors of a corner piece clockwise, we can assign to that piece a relative rotation with respect to a reference numbering chosen for its current position.

### 2.2 Swap with Rotation

Consider two adjacent corners belonging to the same face $f$, and assign to their positions two arbitrary clockwise reference numberings $X$ and $Y$, respectively. Let $a$ and $b$ denote the pieces currently located at these two corner positions, with arbitrary clockwise color numberings $A$ and $B$, respectively.

We define $\text{SwR}(a, b)$ as a swap with rotation between pieces $a$ and $b$ about the axis perpendicular to $f$ (where $b$'s position lies at $+90^\circ$ from $a$'s): piece $a$ undergoes a transformation $S_0$ that moves it to $b$'s position with a $+90^\circ$ rotation, while piece $b$ undergoes a transformation $S_1$ that moves it to $a$'s position with a $-90^\circ$ rotation.

<p align="center">
  <img src="images/swap_with_rot.png" alt="Swap with rotation" height="200">
</p>

Note that:
> **(7)** Given two pieces with a clockwise numbering, after applying $\text{SwR}$ to them they maintain a clockwise numbering in their new positions as well.

In Section 1.4, we showed that, in terms of piece positions, a $90^\circ$ rotation of an outer face is equivalent to applying $3$ specific position swaps. Note that this equivalence also holds for $\text{SwR}$: by replacing the $3$ position swaps with the corresponding $\text{SwR}$ operations, we can completely describe both the position and rotation changes of the corners caused by a $90^\circ$ rotation of a face.

This means that any rotation constraint imposed by $\text{SwR}$ also applies to face rotations: if it did not, a sequence of face rotations could bypass the constraint, which would mean that there exists an equivalent $\text{SwR}$ sequence that could also bypass it, leading to a contradiction.

### 2.2 Rotation Constraints

From **(7)**, it follows that after $\text{SwR}(a, b)$, both $p(S_0(A), Y)$ and $p(S_1(B), X)$ are well-defined. Moreover, since $S_0$ and $S_1$ are rigid rotations that preserve clockwise orientation by **(7)**, applying a rotation $R^k$ to $A$ before $\text{SwR}$ is equivalent to applying the same rotation to $S_0(A)$ (i.e., $S_0(R^k(A)) = R^k(S_0(A))$, and analogously for $S_1$ and $B$). Using **(6)**, we obtain:

$$p(S_0(R^k(A)), Y) = \big(p(S_0(A), Y) + k\big) \bmod 3 \qquad (8a)$$

$$p(S_1(R^k(B)), X) = \big(p(S_1(B), X) + k\big) \bmod 3 \qquad (8b)$$

Since $S_1$ is the inverse transformation of $S_0$, we have $S_1(S_0(A)) = A$, and therefore:

$$p(S_1(S_0(A)), X) = p(A, X)$$

Applying **(6)**, **(8a)**, and **(8b)** gives:

$$
\begin{gathered}
\text{Let } m = p(S_0(A), Y) \text{ and } n = p(A, X), \text{ so } S_0(A) = R^m(Y) \text{ and } A = R^n(X) \text{ by (6).} \\[8pt]
\begin{aligned}
p(A, X) = p(S_1(S_0(A)), X) &= p(S_1(R^m(Y)), X) \\[4pt]
&= \big(p(S_1(Y), X) + m\big) \bmod 3 \\[4pt]
&= \big(p(S_1(Y), X) + p(S_0(R^n(X)), Y)\big) \bmod 3 \\[4pt]
&= \big(p(S_1(Y), X) + p(S_0(X), Y) + n\big) \bmod 3 \\[4pt]
&= \big(p(S_1(Y), X) + p(S_0(X), Y) + p(A, X)\big) \bmod 3
\end{aligned}
\end{gathered}
$$

Subtracting $p(A, X)$ modulo $3$ from both sides, we obtain:

$$\big(p(S_1(Y), X) + p(S_0(X), Y)\big) \bmod 3 = 0 \qquad (9)$$

From **(6)**, **(8a)**, and **(8b)**, we have:

$$p(S_0(A), Y) = \big(p(S_0(X), Y) + p(A, X)\big) \bmod 3$$

$$p(S_1(B), X) = \big(p(S_1(Y), X) + p(B, Y)\big) \bmod 3$$

Summing the two equations modulo $3$ and applying **(9)**, we obtain:

$$\big(p(S_0(A), Y) + p(S_1(B), X)\big) \bmod 3 = \big(p(A, X) + p(B, Y)\big) \bmod 3 \qquad (10)$$

Given a sequence of $\text{SwR}$ operations $\text{SwR}_1, \text{SwR}_2, \text{SwR}_3, \dots$, let $P$ be the set of the $8$ corner positions. For any $j \in P$, let $N_k(j)$ denote the color numbering of the piece located at position $j$ after the $k$-th $\text{SwR}$ (with $k = 0$ representing the initial configuration), and let $B(j)$ denote the reference numbering associated with position $j$. We define:

$$W_k = \left(\sum_{j \in P} p(N_k(j), B(j))\right) \bmod 3$$

Since each $\text{SwR}$ affects only two corner positions (leaving all other terms in the sum unchanged) and preserves the sum of their two relative rotations modulo $3$ by **(10)**, it follows that:

$$W_{k+1} = W_k \quad \forall k \ge 0 \implies W_k = W_0 \qquad (11)$$

[Experiment X](../experiments/experiment_xx.ipynb) shows a sequence of moves that allows applying $R$ and $R^{-1}$ to two arbitrary corners or edges, respectively, while keeping their positions and the rest of the cube unchanged.

Therefore, once the pieces are placed in the desired positions, given any target configuration of relative rotations $(C_1, C_2, \dots, C_8)$ with total sum $W_0$, we can apply this sequence repeatedly to arbitrarily set the rotations of the first $7$ corners (using the $8$-th corner to compensate). The rotation of the last corner will necessarily be such that $W_0$ remains constant, meaning it will match $C_8$. Combining this with (11), it follows that:

> **(11)** For any reachable arrangement of piece positions, a configuration of relative corner rotations $(C_1, C_2, \dots, C_8)$ is reachable if and only if its sum modulo $3$ equals $W_0$.

Applying the same reasoning to edges, noting that each edge has $2$ exposed faces instead of $3$, let $P_E$ denote the set of the $12$ edge positions, and let $W'_k$ be the corresponding sum of relative edge rotations:

$$W'_k = \left(\sum_{j \in P_E} p'(N_k(j), B(j))\right) \bmod 2 = W'_0$$

We therefore arrive at the same conclusion:

> **(12)** For any reachable arrangement of piece positions, a configuration of relative edge rotations $(E_1, E_2, \dots, E_{12})$ is reachable if and only if its sum modulo $2$ equals $W'_0$.