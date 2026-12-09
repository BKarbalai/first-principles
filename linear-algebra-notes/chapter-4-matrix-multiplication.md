# Chapter 4: Matrix Multiplication as Composition

Source: Essence of Linear Algebra (3Blue1Brown), Chapter 4. Revision notes, minimal clean markdown. Figures are grayscale crops from the original PDF — see [Reference images](#reference-images).

**One-line version:** multiplying two matrices means applying one transformation, then another, as a single combined move. The product matrix has the combined landing spots of `i-hat` and `j-hat` as its columns. Read it **right to left**.

## 1. Quick Recap of Chapter 3

- Linear transformations are functions with vectors as inputs and vectors as outputs. Visually they smoosh space so that grid lines stay parallel and evenly spaced and the origin stays fixed.
- A linear transformation is completely determined by where it takes the basis vectors (`i-hat` and `j-hat` in 2D), because every other vector is a linear combination of them.
- A vector `[x; y]` equals `x·i-hat + y·j-hat`. After the transformation it lands at `x·(new i-hat) + y·(new j-hat)`.
- Convention: write where `i-hat` and `j-hat` land as the **columns** of a matrix. Defining that scaled sum of columns to be matrix-vector multiplication means a matrix represents a specific transformation, and multiplying it by a vector is how you apply that transformation.

## 2. Composition

Often you want to describe applying one transformation and then another — for example rotate the plane 90° counterclockwise, then apply a shear.

- The overall effect, start to finish, is another linear transformation, different from the rotation and from the shear. It is called the **composition** of the two.
- Like any linear transformation it has a matrix of its own. Find it by following `i-hat` and `j-hat` through both steps.

![Rotation then shear as one composition](images/ch4-composition.png)

*Figure 1 — start → rotate 90° counterclockwise → shear. i-hat ends at [1; 1] and j-hat at [-1; 0], so those are the columns of the combined matrix (Chapter 4 PDF, p. 1; grayscale).*

- `i-hat` ends up at `[1; 1]`, so that is the first column. `j-hat` ends up at `[-1; 0]`, so that is the second column.
- This new matrix captures the whole rotate-then-shear effect as one action instead of two.

> **The long way and the short way agree**
> Long way: multiply a vector on the left by the rotation matrix, then multiply the result on the left by the shear matrix. Short way: multiply the vector by the new composition matrix. You get the same answer for every vector. Since the composition matrix captures the same overall effect, it is natural to call it the **product** of the two matrices.

## 3. Read Right to Left

```text
you write:  M2 · M1 · v
            1st      2nd
```

![Order of application in M2 M1 v](images/ch4-read-right-to-left.png)

*Figure 2 — the matrix next to v acts first; read right to left (Chapter 4 PDF, p. 2; grayscale).*

- In a product of two matrices you first apply the matrix on the **right**, then the one on the **left**.
- This comes from function notation: functions are written to the left of their input, as in `f(g(x))`, so `g` acts first.
- Every time you compose functions you read right to left.
- So in `M2·M1·v`, `M1` acts first.

## 4. Worked Example (from the video)

`M1` has columns `[1; 1]` and `[-2; 0]`. `M2` has columns `[0; 1]` and `[2; 0]`. Find the matrix for applying `M1` then `M2`, using only the numbers.

| Step | Work |
|---|---|
| 1. Where i-hat goes after M1 | first column of M1: `[1; 1]` |
| 2. Apply M2 to that | `M2·[1; 1] = 1·[0; 1] + 1·[2; 0] = [2; 1]`. This is column 1 of the product. |
| 3. Where j-hat goes after M1 | second column of M1: `[-2; 0]` |
| 4. Apply M2 to that | `M2·[-2; 0] = -2·[0; 1] + 0·[2; 0] = [0; -2]`. This is column 2 of the product. |
| Result | `M2·M1` has columns `[2; 1]` and `[0; -2]` |

## 5. The General Rule

Do the same reasoning with letters, for any matrices:

- `i-hat` first lands on the first column of the right matrix. Multiplying that column by the left matrix gives where `i-hat` finally ends up after the second transformation:

```text
column 1 of (left · right) = left · (column 1 of right)
```

- Likewise `j-hat` first lands on the second column of the right matrix, and multiplying that by the left matrix gives its final spot:

```text
column 2 of (left · right) = left · (column 2 of right)
```

> **Do not just memorise the formula**
> Matrix multiplication is usually taught as a formula plus an algorithm to remember it. Before memorising that, get in the habit of thinking of it as applying one transformation after another. It gives a better conceptual framework and makes the properties of matrix multiplication much easier to understand.

## 6. Order Matters

Does it matter which order you multiply two matrices in? Think of a shear (fixes `i-hat`, smushes `j-hat` to the right) and a 90° rotation.

![Shear then rotate versus rotate then shear](images/ch4-order-matters.png)

*Figure 3 — left: shear then rotate. Right: rotate then shear. The final basis vectors differ (Chapter 4 PDF, p. 3; grayscale).*

| Order | Where i-hat ends | Where j-hat ends | Looks like |
|---|---|---|---|
| Shear, then rotate | `[0; 1]` | `[-1; 1]` | close together |
| Rotate, then shear | `[1; 1]` | `[-1; 0]` | farther apart |

- The overall effects are clearly different, so order totally matters: in general `M1·M2` is **not** `M2·M1`.
- Thinking in transformations lets you see this in your head, with no matrix multiplication needed.

## 7. Associativity

- Associative means for three matrices A, B, C, it does not matter where the parentheses go: `(A·B)·C = A·(B·C)`.
- Working it out numerically is horrible and unenlightening. Thinking in transformations, it is trivial: both sides mean apply C, then B, then A. You are applying the same three things, one after the other, in the same order.
- This is an honest proof, and also a good explanation of why the property should be true.

> **Order matters but associativity still holds**
> These do not contradict each other. Moving the parentheses does not change the order of the three transformations. Swapping the matrices does.

## 8. Quick Reference

| Idea | Plain meaning |
|---|---|
| Composition | applying one transformation, then another, as a single transformation |
| Product matrix | the matrix of the composition: its columns are where `i-hat` and `j-hat` finally land |
| Read right to left | in `M2·M1`, `M1` acts first |
| Column rule | column k of (left · right) = left · (column k of right) |
| Order | matters: `M1·M2` is generally not `M2·M1` |
| Associativity | `(A·B)·C = A·(B·C)`: both mean apply C, then B, then A |

> **Do not mix up**
> - Matrices are typed row by row in NumPy, but read column by column as landing spots. For columns `[1; 1]` and `[-2; 0]` you type `[[1, -2], [1, 0]]`.
> - `@` is matrix multiplication. `*` multiplies entry by entry, which is a different thing.

## 9. Check Your Paper Work in NumPy

```python
import numpy as np
# video example: columns of M1 are [1,1] and [-2,0]; columns of M2 are [0,1] and [2,0]
M1 = np.array([[1, -2],
               [1, 0]])
M2 = np.array([[0, 2],
               [1, 0]])
print(M2 @ M1)               # [[ 2 0]
                             #  [ 1 -2]]    columns [2,1] and [0,-2]

R = np.array([[0, -1], [1, 0]])    # rotate 90 degrees counterclockwise
S_ = np.array([[1, 1], [0, 1]])    # shear
print(S_ @ R)                # rotate, then shear: columns [1,1] and [-1,0]
print(R @ S_)                # shear, then rotate: columns [0,1] and [-1,1]

A = np.array([[1, 2], [3, 4]])
B = np.array([[0, 1], [1, 0]])
C = np.array([[2, 0], [0, 3]])
print(np.array_equal((A @ B) @ C, A @ (B @ C)))   # True: associative
# use @ for matrix multiplication; * multiplies entry by entry
```

## Reference images

All figures below are grayscale crops of the vector drawings in the original PDF. No diagrams were redrawn — what you see is the source material.

| Figure | File | Shows | Source |
|---|---|---|---|
| Fig 1 | [ch4-composition.png](images/ch4-composition.png) | start → rotate 90° → shear, with landing spots | Chapter 4 PDF, p. 1 |
| Fig 2 | [ch4-read-right-to-left.png](images/ch4-read-right-to-left.png) | v → M1 → M2, read right to left | Chapter 4 PDF, p. 2 |
| Fig 3 | [ch4-order-matters.png](images/ch4-order-matters.png) | shear-then-rotate vs rotate-then-shear | Chapter 4 PDF, p. 3 |

## Remember

- Product matrix = columns are where the basis vectors finally land.
- In `M2·M1·v`, `M1` acts first — read right to left.
- Column k of the product = left matrix times column k of the right matrix.
- Order matters; associativity holds because the order of transformations is unchanged.

---
[Index](README.md) | [← Previous](chapter-3-transformations-and-matrices.md) | [Next → Chapter 9](chapter-9-dot-products-and-duality.md)
