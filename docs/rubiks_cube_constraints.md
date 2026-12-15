
## 1. Pieces' Position

### 1.1 Swaps, Cycles, and Parity

Given a list of distinct elements $L = [a_1, a_2, a_3, \dots, a_n]$, we define a $\text{swap}$ as the move that exchanges two elements of the list, e.g.:

$$\text{swap}(L, a_1, a_2) = [a_2, a_1, a_3, \dots, a_n]$$

We associate a base position with each element, when every element is in its base position, we consider the list sorted.

If from each element we draw an arrow pointing to its base position, we notice that cycles are formed. Elements that are already in their base position form cycles of length $1$.

<p align="left">
  <img src="images/cycles_example.png" alt="Cycles formation" width="400">
</p>

If we perform a swap between two elements in two different cycles, we see that they merge into a single cycle.

<p align="left">
  <img src="images/cycles_merge.png" alt="Merging cycles" width="400">
</p>

If we perform a swap between two elements in the same cycle, we see that it splits into $2$ cycles.

<p align="left">
  <img src="images/cycles_split.png" alt="Splitting a cycle" width="400">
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

<p align="left">
  <img src="images/cube_positions.png" alt="Cube_Positions" width="300">
</p>

Therefore, when the cube is solved, if we draw arrows from each piece to its base position, the sets of corners and edges are characterized by $8$ and $12$ cycles of length $1$, respectively.

### 1.3 Allowed Moves

Let us now characterize the possible moves on the cube. We can rotate by $90^\circ$, $180^\circ$, or $270^\circ$ clockwise or counterclockwise:
1. the outer faces of the cube;
2. the inner layers (middle slices).

All of these rotations can be obtained by repeating a $90^\circ$ rotation. Moreover, viewed from the same direction along the rotation axis, a $90^\circ$ clockwise (counterclockwise) rotation of an inner layer is equivalent to a $90^\circ$ counterclockwise (clockwise) rotation of both outer faces parallel to it, combined with a $90^\circ$ clockwise (counterclockwise) rotation of the entire cube. Since we know the latter has no effect on piece positions, without loss of generality, we can consider only $90^\circ$ rotations of the outer faces.

### 1.4 Effect of Outer Face Rotations

When we rotate an outer face by $90^\circ$, we cause a cyclic shift of the corners and edges on that face in the same direction. In the case of a 3x3 cube, this displacement is equivalent to applying an odd number of swaps to both the corner set and the edge set:

<p align="left">
  <img src="images/face_rotation_swaps.png" alt="Outer face rotation as swaps" width="300">
</p>

Therefore, applying **(1)**, every $90^\circ$ rotation of an outer face changes the parity of both the corner set and the edge set. Since both sets start with the same parity, it follows that:

> **(4)** Regardless of the sequence of face rotations applied to the cube, the corner set and the edge set always have the same parity.

### 1.5 Position Constraints

So far we are considering only the positions of the pieces and not their orientation. Therefore, the position of a piece does not change if it is rotated in place.

Consider the configuration in which the cube is solved except for $2$ corners whose positions have been swapped. The corner set consists of $6$ cycles of length $1$ and $1$ cycle of length $2$ (containing the two swapped pieces), giving a total of $7$ cycles and thus odd parity. Meanwhile, since the edge set is sorted, it has $12$ cycles of length $1$ and thus even parity.

<p align="left">
  <img src="images/swapped_corners.png" alt="Two swapped corners configuration" width="300">
</p>

From **(4)**, it follows that starting from a solved cube, there is no sequence of face rotations that can produce this configuration. In general, it is not possible to reach configurations in which the edge set and the corner set have opposite parity.

[Experiment 2](../experiments/experiment_02.ipynb) shows two sequences of moves that allow applying $2$ arbitrary swaps to the corner set while leaving the edges unchanged, and vice versa.

Therefore, starting from the solved cube, from (3) we known that we can reach any even parity configuration by repeatedly applying these $2$-swap. To reach configurations where both sets have odd parity, it suffices to first apply a single $90^\circ$ outer face rotation, which brings both sets to odd parity, and then proceed in the same way using **(3)**. Combining this with **(4)**, we can conclude that:

> **(5)** Using the allowed moves of the 3x3 Rubik's Cube, a configuration of piece positions is reachable if and only if the edge set and the corner set have the same parity.

## 2. Pieces' Rotation

### 2.1 Tracking Piece Rotation