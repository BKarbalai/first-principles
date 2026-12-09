# Chapter 14: Eigenvectors and Eigenvalues

Source: Essence of Linear Algebra (3Blue1Brown), Chapter 14. Revision notes, minimal clean markdown. Figures are grayscale crops from the original PDF — see [Reference images](#reference-images).

**One-line version:** an eigenvector stays on its own line when a matrix acts on it, and the eigenvalue is how much it is stretched. Using eigenvectors as the basis makes the matrix diagonal.

The video says eigen-confusion usually comes from a shaky grip on earlier topics: matrices as transformations, determinants, systems of equations, and change of basis. With those, this chapter is comparatively straightforward.

## 1. The Idea

The example matrix has columns `[3; 0]` and `[1; 2]`. It sends `i-hat` to `[3; 0]` and `j-hat` to `[1; 2]`.

- Take a vector and its span: the line through the origin and the vector's tip.
- Most vectors get knocked off their span.
- Some special vectors stay on their own span. The matrix only stretches or squishes them like a scalar.
- These are **eigenvectors**. The factor is the **eigenvalue**.

![Eigenvector example](images/ch14-eigenvector-lines.png)

*Figure 1 — the matrix with columns `[3; 0]` and `[1; 2]`. Vectors on the x-axis are stretched by 3; vectors on the line through `[-1; 1]` are stretched by 2; `[1; 1]` is knocked off its line. Chapters 13-15 PDF, p. 2; grayscale.*

| Eigenvector | What the matrix does | Eigenvalue |
|---|---|---|
| `i-hat` (and everything on the x-axis) | lands on `[3; 0]`, three times itself | 3 |
| `[-1; 1]` (and everything on that diagonal line) | lands on `[-2; 2]`, twice itself | 2 |
| any other vector, e.g. `[1; 1]` | lands on `[4; 2]`, rotated off its line | not an eigenvector |

- Linearity means every vector on an eigenvector's line is scaled by the same factor.
- Eigenvalues can be negative: `-1/2` means flipped and squished by half, but still on its line.
- 3D rotation: an eigenvector is the axis of rotation, and its eigenvalue is 1 because rotations never stretch. Axis plus angle is easier to think about than the whole 3×3 matrix.
- Why care: columns tell you where the basis vectors land, but eigenvectors and eigenvalues get at what the transformation really does, less dependent on your coordinate system.

## 2. The Equation and How to Find Them

```text
A v = λ v
```

- `A` is the matrix, `v` the eigenvector, `λ` (lambda) the eigenvalue.
- The right side is scalar times vector. Rewrite it as a matrix times `v`: the matrix with `λ` down the diagonal and zeros elsewhere is `λI`, where `I` is the identity.
- Subtract it off and factor out `v`: `(A - λI) v = 0`.
- `v = 0` always works but is boring. We want a nonzero `v`.
- A matrix sends a nonzero vector to zero only if it squishes space to a lower dimension, which means its determinant is zero.
- So find the `λ` that makes `det(A - λI) = 0`. Imagine turning a knob on `λ` until the determinant hits zero.
- Then plug that `λ` in and solve for the vectors `(A - λI)` sends to zero. They are the eigenvectors.

| Step | Worked example: columns `[3; 0]` and `[1; 2]` |
|---|---|
| 1. Subtract `λ` from the diagonal | `[[3 - λ, 1], [0, 2 - λ]]` |
| 2. Determinant | `(3 - λ)(2 - λ) - 0·1 = (3 - λ)(2 - λ)` |
| 3. Set it to zero | `λ = 3` or `λ = 2` |
| 4. Plug in `λ = 2` | `[[1, 1], [0, 0]] [x; y] = 0` means `x + y = 0`, so every vector on the line through `[-1; 1]` |
| Matches the picture | the original matrix stretches all those vectors by 2 |

- The video's other example: columns `[2; 1]` and `[2; 3]`. The characteristic equation gives `λ = 4` and `λ = 1`. For `λ = 1`, `A - I` squishes space onto a line, so a nonzero `v` exists with `A v = v`; that vector stays fixed.

## 3. Special Cases

| Transformation | Matrix columns | Eigenvalue result |
|---|---|---|
| 90° rotation | `[0; 1]` and `[-1; 0]` | `λ² + 1 = 0`, roots `i` and `-i`. No real solutions, so no real eigenvectors: it rotates every vector off its span. |
| Shear | `[1; 0]` and `[1; 1]` | `(1 - λ)² = 0`, so `λ = 1` only. The x-axis vectors are the only eigenvectors. |
| Scale everything by 2 | `[2; 0]` and `[0; 2]` | only `λ = 2`, but every vector in the plane is an eigenvector |

- So a 2D transformation does not have to have eigenvectors.
- One eigenvalue can have more than a line of eigenvectors.

## 4. Eigenbasis and Diagonal Matrices

- If your basis vectors are eigenvectors, say `i-hat` is scaled by `-1` and `j-hat` by `2`, the matrix has the eigenvalues on the diagonal and zeros everywhere else. That is a **diagonal matrix**.
- Diagonal matrices are much nicer: applying one 100 times just scales each basis vector by the 100th power of its eigenvalue. The 100th power of a non-diagonal matrix is a nightmare.
- You will rarely be that lucky, but if your transformation has enough eigenvectors to span the full space, you can change to a coordinate system where they are the basis vectors. That set is an **eigenbasis**.
- To do that, use Chapter 13: put the eigenvectors as the columns of the change-of-basis matrix `P`, and sandwich:

```text
P⁻¹ A P
```

- The result is guaranteed diagonal, with the eigenvalues down the diagonal.
- To compute a 100th power: change to the eigenbasis, take the 100th power there, then convert back:

```text
Aⁿ = P · diag(λ₁ⁿ, λ₂ⁿ) · P⁻¹
```

- Not every transformation has an eigenbasis. A shear does not have enough eigenvectors to span the plane.

> **Worked check**
> `A` has columns `[3; 0]` and `[1; 2]`, with eigenvectors `[1; 0]` (`λ = 3`) and `[-1; 1]` (`λ = 2`). `P` has columns `[1; 0]` and `[-1; 1]`. Then `P⁻¹ A P = [[3, 0], [0, 2]]`, diagonal with 3 and 2. So `Aⁿ = P · diag(3ⁿ, 2ⁿ) · P⁻¹`.

## 5. Check Your Paper Work in NumPy

```python
import numpy as np

# columns [3, 0] and [1, 2]
B = np.array([[3, 1],
              [0, 2]])
vals, vecs = np.linalg.eig(B)
print(vals)                                    # [3. 2.] (order may vary)
print(B @ np.array([-1, 1]))                   # [-2  2] = 2 * [-1, 1]

P = np.array([[1, -1],
              [0,  1]])                        # eigenvectors as columns
print(np.round(np.linalg.inv(P) @ B @ P))      # [[3. 0.] [0. 2.]]
```

## Reference images

All figures below are grayscale crops of the vector drawings in the original PDF. No diagrams were redrawn — what you see is the source material.

| Figure | File | Shows | Source |
|---|---|---|---|
| Fig 1 | [ch14-eigenvector-lines.png](images/ch14-eigenvector-lines.png) | eigenvectors of the matrix with columns `[3; 0]` and `[1; 2]` | Chapters 13-15 PDF, p. 2 |

## Remember

- An eigenvector stays on its own line; the matrix only scales it.
- The eigenvalue is the scale factor, and it can be negative.
- Solve `det(A - λI) = 0` for the eigenvalues, then solve `(A - λI)v = 0` for the eigenvectors.
- A 2D transformation need not have real eigenvectors.
- An eigenbasis makes the matrix diagonal: `P⁻¹ A P`.
- `Aⁿ = P · diag(λ₁ⁿ, λ₂ⁿ) · P⁻¹` when an eigenbasis exists.

---
[Index](README.md) | [← Previous](chapter-13-change-of-basis.md) | [Next → Chapter 15](chapter-15-eigenvalue-trick.md)
