# A noisy sweep with an uncertain crossing

With local replacement noise of rate p and a fixed unknown offset in [−1/8, 1/8], the minimax excitation density scales as p^(1/3). A linear ramp lasting p^(−2/3) attains the order.

## What changes when the ordering field is uncertain?

Use a continuous Ising chain experiment with one spatially uniform commanded field. The actual field has the same unknown offset throughout the run. The supplied ground state and the final quasiparticle test use the actual endpoint fields. Each site is independently replaced by the maximally mixed state at Poisson rate p. At zero offset the final score is the ordinary domain-wall density.

For a cell of length τ, pure noise has replacement probability 1 − exp(−pτ). Iterating the product depolarization entropy argument through alternating unitary and noise cells gives an effective binary error probability (1 − exp(−pT))/2. Taking the cell limit gives the zero-offset noise floor at elapsed time T. The single initial spin and the disagreement bits determine a complete measured string, so in the thermodynamic limit the initial spin carries negligible entropy per site.

## Why counting strings matters

A centered on-site fermion occupation is a single Pauli. A bilinear connecting sites three steps apart has endpoint Paulis and two intervening parity factors. Its noise-only multiplier is exp(−4pτ), compared with exp(−pτ) on the occupation. Generally the exponent contains the separation plus one. A bound charging every covariance the on-site rate would miss the long strings.

The extra separation factor becomes convolution by a wrapped Cauchy distribution in momentum. This observation permits a joint analysis of the uncertain crossing and spin replacement. On short runs many low-momentum trajectories stay near zero, where no uniform pulse flips them over the full interval of offsets. Long runs incur the attenuation cost. For the linear ramp, a corrected instantaneous ground-direction observable excludes only the small moving region around the crossing. Its length-weighted noise cost integrates to order pT.

Balancing the inverse square root of duration with this cost yields the cube-root law. The earlier symmetric circuit setting permits different spatial controls, starts from a product and tests domain walls directly. The new exponent belongs to the uniform sweep with fixed calibration uncertainty.

## Proof and checks

The [full derivation in Ising-Quench-Calibration](https://github.com/GoGoKo699/Ising-Quench-Calibration/blob/934f7560b0d20573ccd03a905dfae23a133b92af/science/noisy-sweep.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Noisy-Ising-Defect-Floor/tree/7b4178ef8e807427c1ba9fda4ac0f36cfb512c93/science) supplies the starting model here.

Run `python3 verification/check_noisy_sweep.py` from the repository root to [check the finite example](../verification/check_noisy_sweep.py). See the [guided application](../learning/README.md) and [overview](../README.md).
