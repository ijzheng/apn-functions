# Classifying functions by second-derivative spectra

[**classify.py**](classify.py) reads [liste_fonctions.txt](liste_fonctions.txt) and groups the functions in each field separately. The Python implementation reproduces the original SageMath 9.4 experiments in [Tables 1 and 2](../reports/Report-EN.pdf#page=21). It does not test whether a function is APN or establish CCZ equivalence.

## Run from the repository root

```sh
python -m pip install numpy
python code/classify.py
```

The default run prints the number of functions, the number of distinct spectra and the distribution of group sizes for each field. To select one collection and save its members, run

```sh
python code/classify.py --n 8 --output classes.json
```

The JSON groups results by dimension. Each record contains a `spectrum` of pairs and a list of one-based `lines` in the input file. For example, the first group in dimension six contains the polynomials on lines 2, 3, 5 and 6.

```json
{"spectrum": [[54, 42], [78, 21], [190, 1]], "lines": [2, 3, 5, 6]}
```

The pair `[54, 42]` means that 42 field elements each occur as the second derivative at zero for 54 ordered pairs of directions.

## Classify a new list

Save one polynomial per line in a UTF-8 file such as `my_functions.txt`. Use `[6]` and `[8]` to select the field for the lines below each header.

```text
[6]
x^3
x^3 + g^11*x^6 + g*x^9

[8]
x^3
x^9
x^57
```

```sh
python code/classify.py my_functions.txt -o groups.json
```

For a single field, omit the header and pass `--n 6` or `--n 8`. Blank lines and comments starting with `#` are ignored. Repeated polynomials count as separate input lines.

Use sums of terms such as `x`, `x^d`, `g*x^d` or `g^k*x^d`. Expand parentheses first. Exponents are nonnegative integers with $d < 2^n$. The generator $g$ satisfies $g^6 + g^4 + g^3 + g + 1 = 0$ in dimension six and $g^8 + g^4 + g^3 + g^2 + 1 = 0$ in dimension eight. The parser treats the file as data and never executes its contents.

## Inspect and verify the results

The [six-dimensional notebook](spectrum-n6.ipynb) and [eight-dimensional notebook](spectrum-n8.ipynb) show the group sizes and sample members. To rerun them, use a Python 3 kernel with NumPy in the `code` directory. The older [spectrum-n8.py](spectrum-n8.py) filename remains available as a shortcut for `classify.py --n 8`.

Run the regression tests from the repository root.

```sh
python -m unittest discover -s code -v
```
