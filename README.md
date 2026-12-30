# PN Derivatives in Odd Characteristic and Classification of Quadratic APN Functions by Second-Derivative Spectra (2023.09)

**Yijie Zheng** · M2 Applied Algebra, Université de Versailles Saint-Quentin-en-Yvelines

**Internship supervisor** · Valentin Suder, Université de Rouen Normandie

[English report](reports/Report-EN.pdf) · [French original](reports/Report-FR.pdf) · [Combined report](reports/Report.pdf) · [Defence slides](Defense-FR.pdf) · [Python classifier](code/)

## Research contributions

1. **Discrete derivatives of perfect nonlinear (PN) functions in odd characteristic.** To study PN functions over $\mathbb{F}_{p^n}$ for odd primes $p$, I derived a matrix representation of the discrete derivative. I described its recursive block structure and determined its rank and kernel dimension. [Section 3.2 of the report](reports/Report-EN.pdf#page=11) gives the derivation on pages 11–17.
2. **Classification of quadratic APN functions by second-derivative spectra.** I implemented a SageMath method that grouped 8,180 pairwise CCZ-inequivalent quadratic almost perfect nonlinear (APN) functions over $\mathbb{F}_{2^8}$ into **6,669 distinct spectrum classes**. The [Python classifier](code/classify.py) reproduces the SageMath results from the [input polynomials](code/liste_fonctions.txt).

## 1. Deriving the discrete derivative matrix for PN functions in odd characteristic

In [Section 3.2](reports/Report-EN.pdf#page=11), I start from the discrete derivative in a nonzero direction $\alpha$ over $\mathbb{F}_{p^n}$, where $p$ is an odd prime.

```math
\Delta_\alpha F(x)=F(x+\alpha)-F(x).
```

For a PN function $F$, this derivative is a permutation of the field for every nonzero direction $\alpha$. To study these derivatives, I extended a matrix approach from characteristic two to odd characteristic.

Writing $F$ in the monomial basis turns differentiation into a linear map on polynomial coefficients. I used Lucas’s theorem to determine which binomial coefficients survive modulo $p$ and to derive the entries of the matrix $M(\alpha)$ representing this map. Equation (4) on page 13 gives the entrywise formula. Theorem 3 on page 15 describes the recursive block structure.

For $\alpha\ne 0$, the resulting rank and kernel dimension are

```math
\mathrm{rank} M(\alpha)=(p-1)p^{n-1}, \qquad \dim\ker M(\alpha)=p^{n-1}.
```

These formulas describe the linear operator $F\mapsto\Delta_\alpha F$ on the full space of polynomial functions over the field.

## 2. Classifying quadratic APN functions by second-derivative spectra

For a quadratic function $Q$ over $\mathbb{F}_{2^n}$, the second derivative in two fixed directions is independent of the evaluation point. For each output $u$, I counted the ordered pairs of directions that produce it.

```math
N_Q^u=\left|\left\{(a,b)\in\mathbb{F}_{2^n}^2 \mid Q(0)+Q(a)+Q(b)+Q(a+b)=u\right\}\right|.
```

The classifier groups functions by the distribution of these counts. The largest group in dimension eight contains 19 functions, including $x^3$, $x^9$ and $x^{57}$. These functions share a spectrum despite belonging to distinct Carlet–Charpin–Zinoviev (CCZ) equivalence classes. A spectrum alone therefore cannot distinguish all CCZ classes in this collection.

| Field | Functions in the collection | Distinct spectra | Functions with a unique spectrum | Largest group |
| --- | ---: | ---: | ---: | ---: |
| $\mathbb{F}_{2^6}$ | 13 | 4 | 1 | 6 |
| $\mathbb{F}_{2^8}$ | 8,180 | 6,669 | 5,706 | 19 |

The counts above match the original SageMath outputs and Tables 1 and 2 on page 21. The report also describes a single spectrum for all functions tested in dimension seven. Figure 2 on page 20 records that result. The archive contains no separate notebook for that dimension.

## Reproduce the classification

The original experiments used SageMath 9.4. The Python version uses NumPy and reads both collections from [liste_fonctions.txt](code/liste_fonctions.txt), with one polynomial per line under `[6]` or `[8]`. Run these commands from the repository root.

```sh
python -m pip install numpy
python code/classify.py
```

Use `python code/classify.py --n 8 -o classes.json` to save the eight-dimensional spectra and the input line numbers of their members. The [code guide](code/README.md) explains how to classify a new list and run the tests.

The [six-dimensional notebook](code/spectrum-n6.ipynb) and [eight-dimensional notebook](code/spectrum-n8.ipynb) display the group sizes and example polynomials. Both call the same [classification function](code/classify.py).

## Report and defence

The report is dated 9 September 2023. The [24-slide defence presentation](Defense-FR.pdf) is in French and is dated 24 September 2023.

The [combined edition](reports/Report.pdf) contains the English translation on PDF pages 1–27 and the French manuscript on pages 28–54. Both parts use the same printed page numbers. Translation notes on English page 25 identify differences in notation and wording within the original. The French cover omits the student number for publication.

The [English LaTeX source](reports/Report-EN.tex) uses [Figures.pdf](reports/Figures.pdf) for the original mathematical displays and figures. To rebuild the English text with a full TeX Live installation, run the following from the repository root.

```sh
cd reports
latexmk -pdf Report-EN.tex
```
