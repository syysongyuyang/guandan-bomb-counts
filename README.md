# Guandan bomb counts | Theorem 4.6

Computational supplement to Yu-Yang Song, *A combinatorial analysis of the probability distribution and numerical characteristics of bomb counts in Guandan hands*.

This repository verifies that the probability of holding at least one bomb in a uniformly dealt 27-card hand increases strictly with the number of decks for every integer d ≥ 2.

## Run the checks

Use Python 3.8 or later. Only the standard library is required. From the directory containing these files, run

```sh
python verify.py
```

Use `python3` if needed. The default command recomputes the exact values and compares them with the CSV file without modifying it. A successful run prints both minima and reports 65 entries in `theorem_4_6.csv`. Do not disable Python assertions.

To regenerate the CSV file with newly computed results, run `python verify.py --regenerate`. No external data, network connection, or random seed is needed.

## Counting conventions

A fixed player holds 27 cards drawn from d decks (d ≥ 2), before exchanges and without wild-card substitutions. Each of the 13 ranks contributes one bomb if it occurs at least four times. Holding all 2d jokers contributes one additional bomb. Straight flushes do not contribute. Model 2 gives equal weight to each 27-element subset of physical cards.

## Theorem 4.6

For Model 2, let Q(d) be the number of hands without a bomb and T(d) the total number of hands. The sign of the change in the probability of at least one bomb is the sign of

$$H(d)=Q(d)T(d+1)-Q(d+1)T(d).$$

For d ≥ 14, a hand cannot contain all 2d jokers. The program expands both products at d = 14 + x over the rational numbers. It checks the cancellation of the two highest powers and the strict positivity of all 53 coefficients. It also checks the polynomial at 53 distinct nonnegative integers against direct counts. For d = 2 through 13 it evaluates H(d) directly with the full joker restriction, including the transition from 13 to 14 decks.

- `theorem_4_6.csv` contains the 53 coefficients of H(14 + x) in ascending powers of x and the 12 values H(2) through H(13). The last two fields give the exact numerator and denominator.
- The smallest coefficient occurs at degree 52 and exceeds $10^{36}$. The smallest of the 12 direct values is H(2), which exceeds $10^{54}$.

Read the numerator and denominator fields as arbitrary-precision integers to preserve all digits.
