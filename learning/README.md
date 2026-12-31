# From the foundations to the result

John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), 2018 draft, §§5.1–5.2.

Measure a spin string hypothetically in Z. The tree representation trades a list of spin values for one orientation and local disagreements without losing any outcomes. The first ten steps connect those classical entropies to quantum entropy. The last twenty link entropy growth and propagation to a concrete low-energy circuit. The tensorized noise bound is a separate research input.

## 30 milestones

Read each entry after the preceding one. The first group builds the vocabulary for the [model](../science/results.md). The second puts those tools to work in the [proof](../science/box-copying.md).

### Background · Symmetry and entropy

**M01 · What does a defect cost?** Convert bond energy to disagreement.

**M02 · What does a spin flip exchange?** Identify the two orientations.

**M03 · Why is a local outcome fair?** Use the initial symmetry.

**M04 · What does p mean?** Compute the probability of a flipped basis bit.

**M05 · Which sites are exposed?** Count idle periods too.

**M06 · How does a layer propagate?** Grow an observable by one edge.

**M07 · What does measuring Z do?** Compare state and outcome entropies.

**M08 · Can a tree describe a box?** Recover all bits from one root and differences.

**M09 · Why average disagreements?** Apply concavity to binary entropy.

**M10 · What does low energy demand?** Limit the entropy of a spin string.

### Narrative · Competing depth costs

**M11 · Which pairs are independent?** Separate their past cones.

**M12 · How does a mismatch force a defect?** Follow a straight segment.

**M13 · How many segments see one bond?** Bound the counting multiplicity.

**M14 · What stops a short circuit?** Read the reciprocal depth law.

**M15 · Which entropy input is needed?** State the tensorized inequality.

**M16 · What accumulates under iteration?** Solve the effective bias recursion.

**M17 · Can a tree miss the defects?** Compare its total with all bonds.

**M18 · Why take volume first?** Remove the entropy cost of the root.

**M19 · What depth separates the bounds?** Balance noise and range.

**M20 · How is copying symmetric?** Exchange the two control sectors.

**M21 · Does a target need to be pure?** Track its X sign.

**M22 · Why are classical trajectories exact?** Check closure of the diagonal.

**M23 · How does a seed move?** Transport without mixing via SWAP.

**M24 · Which boxes run together?** Use disjoint supports.

**M25 · How long is the schedule?** Sum the dyadic stages.

**M26 · How much does a bad child cost?** Trace descendants to an interface.

**M27 · Why charge surface?** Compare neighboring genealogies.

**M28 · Which scale dominates?** Sum inverse side lengths.

**M29 · How large should a tile be?** Balance internal and boundary errors.

**M30 · What has been prepared?** Separate low energy from global coherence.

[Overview](../README.md) · [Sources](../references/README.md)

## Apply the final milestone

Construct the segment seeds and all parallel splits for eleven spins at range four. Trace a flip of the middle seed immediately before and after it sends its copy. Derive the range at which the two asymptotic lower bounds agree.

[Compare with the derivation](../science/extension.md) · [Reproduce a finite case](../verification/check_extension.py)

## Applying the final milestone to [a noisy sweep with an uncertain crossing](../science/noisy-sweep.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (Cambridge, 2018) for the relation between channels, measurement effects and outcome probabilities. Count the nonidentity sites of a spin string. Explain why its decay rate depends on its length even though each spin has the same rate. Compare your calculation with the [finite check](../verification/check_noisy_sweep.py).
