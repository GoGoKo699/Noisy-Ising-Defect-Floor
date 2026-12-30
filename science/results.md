# A floor for symmetric ordering

Consider a D-dimensional cubic box of side M with open boundaries, N sites and E nearest-neighbor edges. D is fixed. The input is the product of X eigenstates with eigenvalue +1. A depth-d circuit has disjoint nearest-neighbor unitary gates and optional on-site gates per layer. Each layer commutes with the product of X on the whole lattice. After every layer, including the last, each spin independently undergoes

```math
\mathcal D(\rho)=(1-p)\rho+pI/2 .
```

Idle sites receive the same channel. No auxiliary systems, feedback, discards or measurements are available. Define defect density by

```math
e=\frac{1}{E}\sum_{\langle i,j\rangle}
\frac{1-\langle Z_iZ_j\rangle}{2}.
```

Thus e is the average probability of a disagreement under hypothetical final Z readout. It equals the excess energy per bond divided by twice the coupling in the unit-normalized ferromagnet.

**Theorem.** For sufficiently small positive p, both the limit inferior and limit superior as M grows of the infimum over circuits lie between $`c_D\sqrt p`$ and $`C_D\sqrt p`$, with positive constants depending only on D. Depth can depend on both p and M. Independent randomization of the protocol cannot lower this linear objective.

## Too few layers

Spin flip leaves the input invariant and commutes with the noisy evolution, so each Z outcome is fair. Outcomes at distance $`r=2d+1`$ are independent because their backwards cones have no common gates or noise variables and the input is a product. Their mismatch probability 1/2 is at most the sum of defect probabilities along a joining path. Sum this inequality over all straight segments of length r, in every coordinate direction. Each edge occurs at most r times, hence

```math
e\ge\frac{M-r}{2r(M-1)} \qquad (r\lt M).
```

This gives the desired order when $`d\le p^{-1/2}`$ and M is sufficiently large at fixed p.

## Too many layers

Let h be the binary entropy in nats and $`h^{-1}`$ its increasing inverse. We use [Beigi and Mehrabi, Theorem 2](https://arxiv.org/pdf/2610.28902), the quantum Mrs. Gerber inequality for product depolarization. For arbitrary N-qubit input of entropy S the output entropy is at least

```math
N h\left(p/2+(1-p)h^{-1}(S/N)\right).
```

The tensor-power hypothesis includes entangled inputs. Unitaries preserve entropy, so iteration starting from a pure state yields at least $`N h(q_d)`$ with $`q_d=(1-(1-p)^d)/2`$.

The entropy of a complete Z measurement is at least the state's entropy, by dephasing. Encode its outcomes by one root spin and the disagreement bits of a fixed spanning tree. By subadditivity and concavity this costs at most $`\ln2+(N-1)h(z)`$ nats in entropy, where z is the average tree defect. Thus

```math
Nh(q_d)\le\ln2+(N-1)h(z),\qquad
Ee\ge (N-1)z.
```

For $`d\ge p^{-1/2}`$ use the smaller $`q_*=(1-e^{-\sqrt p})/2`$ in place of $`q_d`$. As M grows at fixed p, the first inequality forces $`\liminf z\ge q_*`$ by continuity, even if z sometimes exceeds half. Since E ≤ DN, this proves the other half of the lower bound. Applying a linear entropy-deficit contraction here would lose the small-entropy logarithm needed to recover this order.

**Continue with [Copying a spin into smaller boxes](box-copying.md).**

[Overview](../README.md) · [Milestones](../learning/README.md) · [Sources](../references/README.md)
