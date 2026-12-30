# The gate range at which faster ordering stops

Take the open one-dimensional [model](results.md). Only the gate range changes. A layer can contain disjoint pairs of sites at distances at most R, with one-site gates allowed. The Hamiltonian whose energy is scored still has nearest-neighbor couplings. Keep the product +X input, global spin-flip symmetry in every layer and independent depolarization with parameter p on **every** site after every layer. No helper, reset, measurement or feedback is available.

Let $`e_M^*(p,R)`$ be the optimal expected defect fraction on M sites, with arbitrary depth. For fixed p and integer $`R\ge1`$ take the thermodynamic limit first. Uniformly in R, the lower and upper limits as M grows are both of order

```math
\max\left\{\sqrt{p/R},\, p\ln(1/p)\right\}
```

as p tends to zero. Constants are absolute. In particular R may be chosen as a function of p. The same second term gives the order with unrestricted gate range. The two expressions cross at range of order $`1/(p\ln^2(1/p))`$.

## The two constraints on shallow circuits

At depth d each measured site has at most $`2^d`$ ancestors in the initial layer. Each such input has at most $`2^d`$ descendants. Consequently at most $`4^d`$ sites, including the site itself, can share any ancestor with it. Shared gate or noise histories also imply a shared initial ancestor because every wire runs to the input. Disjoint histories give independent outputs on the product input. Global flip symmetry makes each Z outcome fair, so each independent pair disagrees with probability 1/2.

There are two useful ways to turn this into disagreements of neighboring spins.

1. All pairs at distance $`2Rd+1`$ are independent by geometry. As in [the nearest-neighbor proof](results.md), summing the bound by intervening defects gives a lower bound of order $`1/(1+Rd)`$ for chains longer than twice this distance.
2. Put $`K=2\cdot4^d`$. Among sites at offsets 1 through K to the right of each start at most half can share any ancestor. Sum the path bound over all these independent pairs, taking starts 1 through M−K. Each edge is used at most $`\sum_{r=1}^K r`$ times. Thus

```math
e\ge\frac{(M-K)K}{4(M-1)\sum_{r=1}^K r}.
```

For $`M\ge2K`$ this is at least an absolute constant times $`4^{-d}`$. This second argument uses bounded fan-in alone and continues to hold without any range constraint.

## Entropy fixes the price of extra layers

[Beigi and Mehrabi, Theorem 2](https://arxiv.org/pdf/2610.28902) applied after each layer gives the entropy bound from [the original proof](results.md). With binary entropy h in nats, an initial root bit and the M−1 domain walls encode the entire measurement string, giving

```math
 M h(q_d)\le \ln 2+(M-1)h(e),\qquad
 q_d=\frac{1-(1-p)^d}{2}.
```

At any fixed depth threshold D, all depths at least D therefore give limiting lower bound $`q_D\ge c\min(pD,1)`$. This uses monotonicity on the lower half of the entropy curve. A defect fraction above half trivially suffices.

For the range bound split at $`D=\lceil1/\sqrt{pR}\rceil`$. At smaller depths $`1+Rd\le1+\sqrt{R/p}`$ and the geometric argument suffices. For the fan-in bound split at $`D=\lceil\ln(1/p)/(2\ln4)\rceil`$. At smaller depths the second shallow bound is at least a constant times $`\sqrt p`$, which dominates $`p\ln(1/p)`$ for small p. In both splits higher depths pay the stated price by entropy. Each argument uses a fixed finite threshold at fixed p and R, so the infimum over depth may be taken on each finite chain before the limit.

## A schedule with interval-shaped errors

Choose an integer block length L. Run identical independent blocks simultaneously, leaving fewer than L surplus spins. Inside a block split the sites into consecutive segments of length R, except possibly the last one, which may be shorter. Designate the first site of each segment as its future seed.

Use the [symmetric copying unitary](box-copying.md). With computational control b and an unused target in X eigenstate of sign $`(-1)^z`$, it preserves the control and writes $`b\oplus z`$ into the target up to phase. Every gate commutes with the two-site spin flip. As proved there, final Z probabilities can be tracked exactly by a fair initial seed and independent classical bit flips with probability p/2 per site per layer. A flip changes the X sign before first use and the Z bit afterwards.

First propagate left to right along the segment seeds. Each step copies the previous seed to the next, across at most R sites. Then fill all segments in parallel. In each current interval of length at least two, copy its left endpoint to the first site of its right half. Continue on both child intervals simultaneously. Every interval is contiguous, its leftmost site is its only used seed at the time of the split, and both children have length at most the parent length rounded up after division by two. Total depth is at most

```math
d\le \lceil L/R\rceil-1+\lceil\log_2\min(R,L)\rceil .
```

A single flip changes a contiguous final interval in all cases.

- On a future segment seed before its first use, it changes that segment and every later one. The same is true for the current propagating seed if it has yet to send its copy.
- A seed that already sent the copy has no further outgoing link to another segment. Before the filling step its remaining descendants are exactly its own segment.
- A nonseed unused site will first become the left endpoint of a right child. Its flip changes precisely that child's eventual contents. During filling an already used seed occupies the left endpoint of its current interval, including a singleton if it has finished.

These are statements about dependencies modulo two. Other faults can cancel the effect of a flip but cannot enlarge its individual support. Each interval changes at most two nearest-neighbor walls. Thus all Ld noise opportunities together contribute at most pLd expected interior walls per block. Adding block boundaries and surplus sites gives

```math
 e\le C\left(\frac1L+p\left(\frac LR+\ln(2L)\right)+\frac LM\right).
```

Taking $`L=\lceil\min(\sqrt{R/p},1/p)\rceil`$ yields the claimed rate. For unrestricted range take $`L=\lceil1/p\rceil`$ and a single segment. The construction uses only two-site gates and all L sites remain physical outputs.

## Interpretation and checks

The original local proof and copier remain the ingredients for R=1. The bounded-fan-in count explains why lengthening the gates eventually stops helping. The two-stage construction is needed to realize both depth limits without spreading individual faults across many domain walls. See [Bravyi et al.](https://arxiv.org/abs/1910.08980) for symmetry constraints on shallow preparation and [the source comparisons](../references/README.md) for the noise model. This result is for energy density. It makes no promise of large overlap with a pure cat state.

Run `python3 verification/check_extension.py` to inspect all single-fault supports for small blocks including nondivisible last segments. A counterexample check uses an interlaced copy schedule whose descendants need not stay contiguous.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Check the examples](../verification/check_extension.py)
