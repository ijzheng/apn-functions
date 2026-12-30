# Algorithmic Search for Functions with Low Differential Uniformity (2023.09)

**Yijie Zheng** · M2 Applied Algebra, Université de Versailles Saint-Quentin-en-Yvelines

**Internship supervisor** · Valentin Suder, Université de Rouen Normandie

[English report](reports/Report-EN.pdf) · [French original](reports/Report-FR.pdf) · [Combined report](reports/Report.pdf) · [Defence slides](Defense-FR.pdf) · [SageMath notebooks](code/)

Can second derivatives distinguish quadratic almost perfect nonlinear (APN) functions that belong to different Carlet–Charpin–Zinoviev (CCZ) equivalence classes? In the eight-dimensional collection, **8,180 functions produced 6,669 distinct spectra**. The largest group contained 19 functions with the same spectrum, including the power functions $x^3$, $x^9$ and $x^{57}$.

## Two questions from the internship

**How does the derivative matrix change in odd characteristic?** Section 3 studies higher-order finite differences. It uses Lucas’s theorem to describe the entries of the derivative matrix in a monomial basis, then examines its recursive block structure, rank and kernel.

**How much information does a spectrum retain?** Section 4 counts the ordered pairs of directions that give each second-derivative value. For a quadratic function $Q$ in characteristic two, this value is independent of the evaluation point. The count for an output $u$ is

$$
N_Q^u=\#\{(a,b)\in\mathbb{F}_{2^n}^2 \mid Q(0)+Q(a)+Q(b)+Q(a+b)=u\}.
$$

The notebooks group functions by the distribution of these counts. A shared spectrum need not imply CCZ-equivalence.

## Results in the report

| Field | Functions in the collection | Distinct spectra | Functions with a unique spectrum | Largest group |
| --- | ---: | ---: | ---: | ---: |
| $\mathbb{F}_{2^6}$ | 13 | 4 | 1 | 6 |
| $\mathbb{F}_{2^8}$ | 8,180 | 6,669 | 5,706 | 19 |

The counts above match the saved notebook outputs and Tables 1 and 2 on page 21. The report also describes a single spectrum for all functions tested in dimension seven. Figure 2 on page 20 records that result. The archive contains no separate notebook for that dimension.

## Working with the original files

The two notebooks retain their original code, comments and saved outputs. Their metadata identifies the **SageMath 9.4** kernel. Open them in Jupyter with a SageMath kernel to inspect the calculations. The saved results can be read without rerunning the experiments.

| File | Contents |
| --- | --- |
| [spectrum-n6.ipynb](code/spectrum-n6.ipynb) | Six-dimensional experiment with the functions defined in the notebook |
| [spectrum-n8.ipynb](code/spectrum-n8.ipynb) | Eight-dimensional experiment and saved class counts. Download the notebook if the browser preview is too large. |
| [liste_fonctions.txt](code/liste_fonctions.txt) | 8,180 input polynomials. Keep this file next to the eight-dimensional notebook and use the code directory as the working directory. |
| [spectrum-n8.py](code/spectrum-n8.py) | Original notebook export. It contains Sage syntax and requires Sage preprocessing. |

The eight-dimensional notebook evaluates the polynomial list with `sage_eval`. Inspect any replacement input before evaluating it.

## Report and defence

The report is dated 9 September 2023. The [24-slide defence presentation](Defense-FR.pdf) is in French and is dated 24 September 2023.

The [combined edition](reports/Report.pdf) contains the English translation on PDF pages 1–27 and the French manuscript on pages 28–54. Both parts use the same printed page numbers. Translation notes on English page 25 identify differences in notation and wording within the original. The French cover omits the student number for publication.

The [English LaTeX source](reports/Report-EN.tex) uses [Figures.pdf](reports/Figures.pdf) for the original mathematical displays and figures. To rebuild the English text with a full TeX Live installation, run the following from the repository root.

```sh
cd reports
latexmk -pdf Report-EN.tex
```
