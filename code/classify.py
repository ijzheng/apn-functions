"""Group polynomials by the second-derivative spectra used in the M2 report."""

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import json
from pathlib import Path
import re

import numpy as np


DEFAULT_INPUT = Path(__file__).with_name("liste_fonctions.txt")
# Binary coefficients of the defining polynomials for the original Sage fields.
MODULUS = {6: 0b1011011, 8: 0b100011101}
TERM = re.compile(r"(?:(g)(?:\^([0-9]+))?\*)?x(?:\^([0-9]+))?")


def read_functions(path, n=None):
    """Yield (dimension, original line number, polynomial) from a text file."""
    dimension = n
    with Path(path).open(encoding="utf-8-sig") as source:
        for line_no, raw in enumerate(source, 1):
            line = raw.partition("#")[0].strip()
            if not line:
                continue
            if line in ("[6]", "[8]"):
                dimension = int(line[1])
                continue
            if line.startswith("[") or dimension not in MODULUS:
                raise ValueError(f"{path}:{line_no}: expected [6] or [8], or use --n")
            if n is None or n == dimension:
                yield dimension, line_no, line


class Field:
    """Represent field elements as bit vectors in the polynomial basis."""

    def __init__(self, n):
        self.size = 1 << n
        self.order = self.size - 1
        # Multiplying by g shifts the bits, then reduces modulo the field polynomial.
        powers = []
        value = 1
        for _ in range(self.order):
            powers.append(value)
            value <<= 1
            if value >= self.size:
                value ^= MODULUS[n]
        self.powers = np.array(powers, dtype=np.uint8)
        self.logs = np.arange(self.order)
        self.sums = np.bitwise_xor.outer(np.arange(self.size), np.arange(self.size))

    @lru_cache(maxsize=1024)
    def monomial(self, coefficient_power, degree):
        """Tabulate g^k * x^d in field-element order, treating zero separately."""
        values = np.zeros(self.size, dtype=np.uint8)
        values[self.powers] = self.powers[
            (coefficient_power + degree * self.logs) % self.order
        ]
        if degree == 0:
            values[0] = self.powers[coefficient_power]
        return values

    def evaluate(self, polynomial):
        """Read sums of monomials without evaluating input as Python code."""
        values = np.zeros(self.size, dtype=np.uint8)
        for term in polynomial.split("+"):
            term = re.sub(r"\s*([*^])\s*", r"\1", term.strip())
            match = TERM.fullmatch(term)
            if not match:
                raise ValueError(f"invalid term {term!r}, expected x^d or g^k*x^d")
            g, k, d = match.groups()
            k = int(k or 1) if g else 0
            degree = int(d or 1)
            if degree >= self.size:
                raise ValueError(f"degree must be less than {self.size}")
            values ^= self.monomial(k % self.order, degree)
        return values

    def spectrum(self, polynomial):
        """Return (pair count, number of outputs) bins, including zero counts."""
        f = self.evaluate(polynomial)
        # Row a, column b contains Q(0) + Q(a) + Q(b) + Q(a+b).
        derivative = f[0] ^ f[:, None] ^ f[None, :] ^ f[self.sums]
        counts = np.bincount(derivative.ravel(), minlength=self.size)
        return tuple(sorted(Counter(counts.tolist()).items()))


def classify(path=DEFAULT_INPUT, n=None):
    """Map each dimension to spectra and their one-based source line numbers."""
    fields = {}
    groups = defaultdict(lambda: defaultdict(list))
    for dimension, line_no, polynomial in read_functions(path, n):
        if dimension not in fields:
            fields[dimension] = Field(dimension)
        try:
            key = fields[dimension].spectrum(polynomial)
        except ValueError as exc:
            raise ValueError(f"{path}:{line_no}: {exc}") from exc
        groups[dimension][key].append(line_no)
    if not groups:
        raise ValueError(f"{path}: no matching polynomials")
    return {dim: dict(classes) for dim, classes in groups.items()}


def summary(n, classes):
    sizes = Counter(map(len, classes.values()))
    rows = [
        f"GF(2^{n}) | {sum(map(len, classes.values())):,} functions | "
        f"{len(classes):,} distinct spectra",
        "Group size    Number of groups",
    ]
    rows.extend(f"{size:10}    {count:16,}" for size, count in sorted(sizes.items()))
    return "\n".join(rows)


def main(default_n=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=DEFAULT_INPUT,
                        help="polynomial file (default: liste_fonctions.txt)")
    parser.add_argument("--n", type=int, choices=sorted(MODULUS), default=default_n,
                        help="select a dimension, required for a file without headers")
    parser.add_argument("-o", "--output", type=Path, help="write class membership to JSON")
    args = parser.parse_args()
    try:
        groups = classify(args.input, args.n)
        if args.output:
            if args.output.exists() and (args.output.samefile(args.input) or
                                         args.output.resolve() == DEFAULT_INPUT.resolve()):
                parser.error("output must differ from input")
            result = {
                n: [{"spectrum": key, "lines": lines} for key, lines in classes.items()]
                for n, classes in groups.items()
            }
            args.output.write_text(json.dumps(result) + "\n", encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print("\n\n".join(summary(n, classes) for n, classes in groups.items()))


if __name__ == "__main__":
    main()
