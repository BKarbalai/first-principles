# Chapter 15: A Quick Trick for 2×2 Eigenvalues

Source: Essence of Linear Algebra (3Blue1Brown), Chapter 15. Revision notes, minimal clean markdown.

**One-line version:** for a 2×2 matrix, the eigenvalues are `m ± √(m² - p)`, where `m` is the mean of the diagonal entries and `p` is the determinant.

This video is for people who already know what eigenvalues are. The usual method subtracts `λ` from the diagonal, sets the determinant to zero, expands to a clean quadratic (the characteristic polynomial), and uses the quadratic formula. The trick skips the polynomial.

## 1. Three Facts

| # | Fact | Why it makes sense |
|---|---|---|
| 1 | The trace (sum of the diagonal entries) equals the sum of the eigenvalues. So the mean of the eigenvalues is the mean of the two diagonal entries. | you read it straight off the matrix |
| 2 | The determinant `ad - bc` equals the product of the two eigenvalues. | eigenvalues are stretches in particular directions; the determinant is the overall area scaling |
| 3 | Two numbers with mean `m` and product `p` are `m ± √(m² - p)`. | a difference of squares: `(m + d)(m - d) = m² - d² = p`, so `d² = m² - p` |

## 2. The Formula

For a 2×2 matrix:

```text
λ = m ± √(m² - p)

m = mean of the diagonal entries = (a + d) / 2
p = determinant = ad - bc
```

You can nearly write the eigenvalues down while staring at the matrix.

**Derivation.** Suppose the mean is 7 and the product is 40. The two values are `7 ± d`. Their product is `49 - d² = 40`, so `d² = 9`, `d = 3`. The eigenvalues are `4` and `10`.

## 3. Examples

| Matrix (rows) | Mean `m` | Determinant `p` | Eigenvalues `m ± √(m² - p)` |
|---|---|---|---|
| `[[3, 1], [4, 1]]` | `(3 + 1)/2 = 2` | `3·1 - 1·4 = -1` | `2 ± √(4 + 1) = 2 ± √5` |
| `[[2, 7], [1, 8]]` | `(2 + 8)/2 = 5` | `2·8 - 7·1 = 9` | `5 ± √(25 - 9) = 5 ± 4 = 9` and `1` |
| `[[3, 1], [0, 2]]` | `(3 + 2)/2 = 2.5` | `3·2 - 0·1 = 6` | `2.5 ± √(6.25 - 6) = 2.5 ± 0.5 = 3` and `2` |

The third row checks the trick against the Chapter 14 example, and it matches the eigenvalues 3 and 2.

## 4. Pauli Spin Matrices

- The Pauli spin matrices have diagonal mean 0 and determinant `-1`, so the trick gives eigenvalues `+1` and `-1`.
- For these specific matrices the traditional method is just as fast: the polynomial is `λ² - 1`, and the last one is already diagonal.
- Where the trick shines is the general combination `a·(first) + b·(second) + c·(third)` with `a² + b² + c² = 1`: the mean is still 0, the product is still `-1`, so the eigenvalues are still `±1`. The characteristic-polynomial route is much more cumbersome there.

## 5. Links and a Caution

- The trick is not fundamentally different from finding roots of the characteristic polynomial. It is a nice way to solve quadratics in general.
- For a polynomial with leading coefficient 1, the mean of the roots is `-1/2` times the linear coefficient, and the product of the roots is the constant term.
- The advantage is that each symbol carries meaning (mean, product), and you can read them off the matrix without ever writing the polynomial.
- If `m² - p` is negative, the square root is imaginary and there are no real eigenvalues.
- Example: the 90° rotation has `m = 0` and `p = 1`, giving `0 ± √(-1) = ±i`, matching Chapter 14.
- To prove the trace and determinant facts, expand the characteristic polynomial for a general matrix and think about what each coefficient means. The video suggests this as an exercise.

## 6. Quick Reference

| Idea | Plain meaning |
|---|---|
| trace | sum of the diagonal entries = sum of the eigenvalues |
| determinant | product of the eigenvalues |
| mean `m` | `(a + d) / 2` for `[[a, b], [c, d]]` |
| product `p` | `ad - bc` |
| 2×2 trick | `λ = m ± √(m² - p)` |
| no real eigenvalues | when `m² - p < 0` |
| Pauli matrices | trace 0, determinant `-1`, so eigenvalues `±1` |

## 7. Check Your Paper Work in NumPy

```python
import numpy as np

B = np.array([[3, 1],
              [0, 2]])

m = (3 + 2) / 2
p = np.linalg.det(B)

print(m + np.sqrt(m**2 - p), m - np.sqrt(m**2 - p))   # 3.0 2.0
```

## Remember

- For a 2×2 matrix: `λ = m ± √(m² - p)`.
- `m` is the mean of the diagonal entries; `p` is the determinant.
- Trace = sum of eigenvalues; determinant = product of eigenvalues.
- If `m² - p < 0`, there are no real eigenvalues.
- The trick is the quadratic formula with meaningful symbols instead of polynomial coefficients.

---
[Index](README.md) | [← Previous](chapter-14-eigenvectors-and-eigenvalues.md)
