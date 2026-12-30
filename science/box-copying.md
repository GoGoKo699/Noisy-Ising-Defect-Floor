# Copying a spin into smaller boxes

We need a circuit that limits the **area** of the boundaries created by errors. Growing a single chain of copies through a high-dimensional box can make its neighboring spins depend on very different error histories.

## A symmetric gate

Use the two-site unitary

```math
V=|0\rangle\langle0|\otimes H+
|1\rangle\langle1|\otimes XHX,
```

where H is Hadamard. Conjugating by $`X\otimes X`$ exchanges both the control projectors and the target operations, leaving V fixed. With a computational control b and an X eigenstate of eigenvalue $`(-1)^z`$ as target, the output target is the computational bit $`b\oplus z`$ up to phase. The control stays b.

This identity applies to a coherent superposition of control values for the purpose of final Z probabilities. Designate one corner spin per tile as a seed. Every other spin starts unused. V always acts from a seed to an unused spin and promotes the latter to a seed. SWAP transports the designation with the state. Unused spins remain an independent product of X-diagonal states, also when idle depolarization is included. On seed spins, the Z diagonal evolves autonomously: copying retains the control label, SWAP permutes labels, and depolarization flips a classical bit with probability p/2. Off-diagonal entries cannot add to any output Z probability in these steps. Thus sampling a fair initial seed and tracking classical bit flips gives exactly the required probabilities. No measurement is part of the circuit.

## The schedule

Tile by disjoint cubes of side L, a power of two. Ignore the leftover strip whose incident edge fraction is O_D(L/M). In each cube the lower corner is its sole seed. Bisect every current box along a longest axis, using the same direction at each recursion level. If its length is l, copy the seed into the adjacent site and move that new seed by l/2−1 SWAPs to the lower corner of the other half. Both children now have one seed at their lower corner. Transport crosses only unused sites. Different boxes run simultaneously.

For example in a four-site tile along a line, copy from 0 to 1 and swap 1 with 2. Then copy 0 to 1 and 2 to 3 together. The middle SWAP leaves an unused target at 1. Each site is a data output throughout.

After D consecutive splits the maximal side halves. Summing the durations of these stages gives depth $`D(L-1)`$. Each promotion costs one gate and the number of parallel transports is the number of boxes at that scale. No nonlocal gates are implicit.

## Charging a bad seed

Compare either child seed just after a split to the parent at the start of the split. Their bits differ with probability at most $`C_D pL`$ by a union bound. Indeed, the unused X target may have acquired the negative eigenvalue over at most the elapsed depth, and the seed involved in copying or transport may flip while the split runs. A SWAP moves a state without adding the contents of the site it crosses. The bound also covers the parent that remains at its corner.

A final bit equals its root bit plus, modulo two, errors on its chain of child boxes. An internal disagreeing edge must therefore cross a child-box boundary with a seed error. The expected number of these defects is at most the sum of each box's boundary size times its error probability. At parent side l all child side lengths are at least l/2, so total boundary divided by volume is $`O_D(1/l)`$ per level. There are D levels per scale and the sum over dyadic l down to two is bounded. This yields

```math
e\le C_D\big(pL+1/L+L/M\big),
```

including tile boundaries and the leftover region. Choose L between $`p^{-1/2}`$ and twice that value. The thermodynamic limit followed by small noise gives the matching order. The conclusion concerns ferromagnetic energy. A mixture with no global phase coherence can also have small energy.

[Model and theorem](results.md) · [Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
