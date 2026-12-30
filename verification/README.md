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

## [The gate range at which faster ordering stops](../science/extension.md)

Run `python3 verification/check_extension.py` from the repository root with Python 3.11 and the standard library. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.
