# How few domain walls survive noisy Ising preparation?

Start every spin along +X. After each local gate layer, depolarize every site independently with probability p. For any fixed spatial dimension, **the minimum density of disagreeing nearest neighbors is of order √p** when the controls preserve the global spin flip.

Short circuits leave distant spins independent. Long circuits accumulate entropy that cannot fit into a nearly ordered spin configuration. A recursive preparation between these two limits reaches the bound in depth of order 1/√p. The protocol uses all sites as data, with no external memory, resets or measurements.

## [A noisy sweep with an uncertain crossing](science/noisy-sweep.md)

With local replacement noise of rate p and a fixed unknown offset in [−1/8, 1/8], the minimax excitation density scales as p^(1/3). A linear ramp lasting p^(−2/3) attains the order. The [joint analysis](science/noisy-sweep.md) connects this model with [Ising-Quench-Calibration](https://github.com/GoGoKo699/Ising-Quench-Calibration).

## How far should a gate reach on a line?

Allow disjoint two-spin gates across at most R lattice spacings, still charging noise on every site after each layer. The optimal nearest-neighbor defect density has order **max{√(p/R), p ln(1/p)}**. The improvement stops at range of order 1/[p ln²(1/p)]. Even unrestricted pairings leave a logarithmic depth cost because one spin can influence only twice as many sites per layer.

The [range proof](science/extension.md) builds a line of seeds and fills their segments in parallel. The [schedule check](verification/check_extension.py) follows each possible error through the handoff between stages.

## Read and reproduce

- [Model and theorem](science/results.md) · [Copying a spin into smaller boxes](science/box-copying.md)
- [Learning guide and 30 milestones](learning/README.md) · [Bibliography and comparisons](references/README.md) · [Reader map](llms.txt)
- Run `python3 verification/check.py` from the repository root. [Requirements and expected output](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
