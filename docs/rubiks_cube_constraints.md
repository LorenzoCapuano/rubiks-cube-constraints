Given a list of distinct elements $L = [a_1, a_2, a_3, \dots, a_n]$, we define a $\text{swap}$ as the move that exchanges two elements of the list, e.g.:

$$\text{swap}(L, a_1, a_2) = [a_2, a_1, a_3, \dots, a_n]$$

If from each element we draw an arrow pointing to its original position, we notice that cycles are formed. Elements that are already in their original position form cycles of length $1$.

<p align="left">
  <img src="images/cycles_example.png" alt="Cycles formation" width="400">
</p>

If we perform a swap between two elements in two different cycles, we see that they merge in a single cycle.


<p align="left">
  <img src="images/cycles_merge.png" alt="Merging cycles" width="400">
</p>

If we perform a swap between two elements in the same cycle, we see that it splits into $2$ cycles.

<p align="left">
  <img src="images/cycles_split.png" alt="Splitting a cycle" width="400">
</p>

As a result, applying any swap can only increase or decrease the number of cycles by $1$.

> **(1)** Applying any even (odd) number of swaps results in the parity of the final number of cycles being identical (opposite) to the initial one.

If the final configuration is the same as the initial one, the number of cycles, and thus its parity, remains unchanged. From **(1)**, it follows that:

> **(2)** Any sequence of swaps that does not change the initial order of the elements must consist of an even number of swaps.