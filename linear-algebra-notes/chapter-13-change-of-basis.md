# Chapter 13: Change of Basis

Source: Essence of Linear Algebra (3Blue1Brown), Chapter 13. Revision notes, minimal clean markdown. Figures are grayscale crops from the original PDF — see [Reference images](#reference-images).

**One-line version:** the same vector gets different coordinates in different bases. A matrix whose columns are the new basis vectors translates between the two languages, and `A⁻¹ M A` shows a transformation through the new basis.

## 1. Coordinates Depend on the Basis

- `[3; 2]` means `3·i-hat + 2·j-hat`: each number is a scalar that scales a basis vector.
- The standard basis `i-hat`, `j-hat` carries hidden assumptions: first number rightward, second upward, and how far one unit is.
- Translating between arrows and numbers is a coordinate system. `i-hat` and `j-hat` are the basis vectors of the standard one.
- Space has no intrinsic grid. Our square grid is a construct; Jennifer's grid would be an equally made-up tool.
- Everyone agrees on the origin `[0; 0]`, the result of scaling any vector by zero.

## 2. Jennifer's Basis

Jennifer uses different basis vectors `B1` and `B2`.

- In our coordinates, `B1 = [2; 1]` and `B2 = [-1; 1]`.
- In her coordinates, `B1 = [1; 0]` and `B2 = [0; 1]`. They define what her numbers mean.
- The vector we call `[3; 2]`, she calls `[5/3; 1/3]`:
  `5/3·B1 + 1/3·B2 = [3; 2]`.
- Same arrow, different words and numbers.

![Jennifer's basis](images/ch13-change-of-basis.png)

*Figure 1 — Jennifer's basis: `B1 = [2; 1]`, `B2 = [-1; 1]`. The vector we call `[3; 2]` is her `[5/3; 1/3]`. Chapters 13-15 PDF, p. 1; grayscale.*

## 3. Her Language to Ours

- If Jennifer says `[-1; 2]`, she means `-1·B1 + 2·B2`.
- In our language that is `-1·[2; 1] + 2·[-1; 1] = [-4; 1]`.
- This is matrix-vector multiplication with a matrix whose columns are Jennifer's basis vectors in our language:

```text
A = [[2, -1],
     [1,  1]]
```

- Geometrically, `A` moves our `i-hat` and `j-hat` onto her `B1` and `B2`.
- Numerically, it translates a vector from her language into ours. That is why it feels backwards.
- Using her numbers in our system gives our misconception of what she means. The matrix turns that misconception into the vector she really meant.

## 4. Our Language to Hers

- Use the inverse `A⁻¹` — the transformation played backwards. In practice a computer finds it.
- Here `A⁻¹ = 1/3 [[1, 1], [-1, 2]]`, with columns `[1/3; -1/3]` and `[1/3; 2/3]`.
- Check: it sends our `[3; 2]` to `3·[1/3; -1/3] + 2·[1/3; 2/3] = [5/3; 1/3]`, which is what she calls it.

| Direction | Multiply by |
|---|---|
| Her language to ours | the matrix with her basis vectors (in our language) as columns |
| Our language to hers | the inverse of that matrix |

## 5. A Transformation in Her Language

Take the 90° counterclockwise rotation. In our language its matrix is:

```text
M = [[0, -1],
     [1,  0]]
```

Its columns `[0; 1]` and `[-1; 0]` show where our `i-hat` and `j-hat` land, written in our coordinates.

- You cannot just copy those columns into Jennifer's language. They show where our basis vectors go. She needs where her basis vectors land, written in her language.
- Do it to any vector written in her language in three steps, read right to left:

| Step | What you do | Matrix |
|---|---|---|
| 1 | translate her vector into ours | `A` |
| 2 | apply the transformation in our language | `M` |
| 3 | translate the result back into hers | `A⁻¹` |

- The composition of the three is `A⁻¹ M A`.
- For this example the product has columns `[1/3; 5/3]` and `[-2/3; -1/3]`. If Jennifer multiplies it by a vector in her coordinates, she gets the 90°-rotated vector in her coordinates.

> **Mathematical empathy**
> In `A⁻¹ M A`, the middle matrix `M` is a transformation as you see it. The outer two matrices are the shift in perspective. The whole product is the same transformation as someone else sees it. Chapter 14 shows why this matters.

## 6. Quick Reference

| Idea | Plain meaning |
|---|---|
| `A` | new basis vectors as columns; translates new language → ours |
| `A⁻¹` | translates ours → new language |
| `A⁻¹ M A` | the transformation `M` as seen from the new basis |
| same vector, different numbers | coordinates depend on the chosen basis |
| origin | every basis agrees on `[0; 0]` |

## 7. Check Your Paper Work in NumPy

```python
import numpy as np

# Jennifer's basis [2, 1] and [-1, 1] as columns
A = np.array([[2, -1],
              [1,  1]])
print(A @ np.array([-1, 2]))                              # [-4  1]
print(np.round(np.linalg.inv(A) @ np.array([3, 2]), 3))    # [1.667 0.333]

M = np.array([[0, -1], [1, 0]])                            # 90 degree CCW rotation
print(np.round(np.linalg.inv(A) @ M @ A, 3))
# [[ 0.333 -0.667]
#  [ 1.667 -0.333]]
```

## Reference images

All figures below are grayscale crops of the vector drawings in the original PDF. No diagrams were redrawn — what you see is the source material.

| Figure | File | Shows | Source |
|---|---|---|---|
| Fig 1 | [ch13-change-of-basis.png](images/ch13-change-of-basis.png) | Jennifer's basis and the same vector in both languages | Chapters 13-15 PDF, p. 1 |

## Remember

- A vector is a geometric object; its coordinates depend on the basis.
- The columns of `A` are the new basis vectors written in our language.
- `A` translates new → ours; `A⁻¹` translates ours → new.
- `A⁻¹ M A` is the same transformation seen from the new basis.
- The origin is the one coordinate everyone agrees on.

---
[Index](README.md) | [← Previous](chapter-9-dot-products-and-duality.md) | [Next → Chapter 14](chapter-14-eigenvectors-and-eigenvalues.md)
