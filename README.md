# How few domain walls survive noisy Ising preparation?

Start every spin along +X. After each local gate layer, depolarize every site independently with probability p. For any fixed spatial dimension, **the minimum density of disagreeing nearest neighbors is of order √p** when the controls preserve the global spin flip.

Short circuits leave distant spins independent. Long circuits accumulate entropy that cannot fit into a nearly ordered spin configuration. A recursive preparation between these two limits reaches the bound in depth of order 1/√p. The protocol uses all sites as data, with no external memory, resets or measurements.

## Read and reproduce

- [Model and theorem](science/results.md) · [Copying a spin into smaller boxes](science/box-copying.md)
- [Learning guide and 30 milestones](learning/README.md) · [Bibliography and comparisons](references/README.md) · [Reader map](llms.txt)
- Run `python3 verification/check.py` from the repository root. [Requirements and expected output](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
