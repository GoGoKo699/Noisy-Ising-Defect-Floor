# Reproducing the finite checks

Python 3.10 or later with NumPy 1.24 or later. Run from the project root.

```sh
python3 verification/check.py
```

Direct four-spin density matrices implement the three-layer schedule. The rows give p and the three bond correlations. They test the diagonal description and symmetry check, while the proof handles large boxes.

Expected output, allowing rounding in the last digits where applicable

```text
0.01 [0.960596  0.9227447 0.960596 ]
0.2 [0.4096    0.1677722 0.4096   ]
```

[Read the argument](../science/box-copying.md) · [Overview](../README.md)
