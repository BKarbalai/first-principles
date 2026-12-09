# Chapter 9: Dot Products and Duality

Source: Essence of Linear Algebra (3Blue1Brown), Chapter 9. Revision notes, minimal clean markdown. Figures are grayscale crops from the original PDF — see [Reference images](#reference-images).

**One-line version:** the dot product multiplies matching entries and adds them. Geometrically it is a projection times a length, and its sign tells you whether two vectors point the same way. The deeper reason is duality: dotting with a vector is the same as applying a linear transformation from space to the number line.

## 1. The Numerical Recipe

- Take two vectors of the same dimension (two lists of the same length).
- Pair up the coordinates in the same position, multiply each pair, then add the results.
- The result is a number, not a vector.

```text
[1; 2] · [3; 4] = 1·3 + 2·4 = 11

[6; 2; 8; 3] · [1; 8; 5; 3] = 6 + 16 + 40 + 9 = 71
```

## 2. Geometric Meaning: Projection

- To get `v · w`: project `w` onto the line through the origin and the tip of `v`.
- Multiply the length of that projection by the length of `v`.
- If the projection points the opposite way from `v`, the result is negative.

![Projecting w onto v](images/ch9-dot-projection.png)

*Figure 1 — project `w` onto the line through `v`, then multiply by `|v|`. Here `v = [3; 1]` and `w = [2; 3]`: the projection has length `0.9·|v|`, so `v · w = 9`. Chapter 9 PDF, p. 1; grayscale.*

- Generally the same direction: positive.
- Perpendicular (the projection is the zero vector): zero.
- Generally opposite: negative.

![Sign of the dot product](images/ch9-dot-signs.png)

*Figure 2 — same general direction (positive), perpendicular (zero), generally opposite (negative). Chapter 9 PDF, p. 1; grayscale.*

Quick checks: `[1; 0] · [0; 1] = 0`, and `[1; 2] · [-1; -2] = -5`.

> **The most important thing to remember**
> For everyday use, the dot product is a geometric tool for projections and for testing whether vectors tend to point the same way. The rest of the chapter explains why this works.

## 3. Order Does Not Matter

The projection picture looks lopsided: you project one vector onto the other. But projecting `v` onto `w` and multiplying by the length of `w` gives the same answer.

- If `v` and `w` have the same length, symmetry shows it: the two processes are mirror images.
- Scale `v` by 2 and symmetry breaks, but the result still doubles: `(2v) · w = 2(v · w)`.
- Project `w` onto `v`: the projection length is unchanged, but the vector you project onto is twice as long, so the result doubles.
- Project `v` onto `w`: the projection length doubles, but the vector you project onto stays the same, so the result doubles.

Check with numbers: `[2; 4] · [3; 4] = 22`, twice `[1; 2] · [3; 4] = 11`.

So `v · w = w · v`.

## 4. The Puzzle

Why does multiplying pairs and adding have anything to do with projection?

To answer it you need **linear transformations from many dimensions down to one dimension** (the number line), and an idea called **duality**.

## 5. Transformations from 2D to the Number Line

These are functions that take a 2D vector in and give a number out.

- The visual test for linear: a line of evenly spaced dots stays evenly spaced once it lands on the number line. Otherwise it is not linear.
- As before, the transformation is completely determined by where `i-hat` and `j-hat` land — but now each lands on a number.
- Recorded as columns, that is a **1×2 matrix**.

> **Example**
> The transformation takes `i-hat` to 1 and `j-hat` to `-2`, so its matrix is `[1 -2]`. Where does `[4; 3]` land? Write it as `4·i-hat + 3·j-hat`, so it lands at `4·1 + 3·(-2) = -2`. By linearity, the vector lands on the same linear combination of where the basis vectors landed.

- Multiplying `[1 -2]` by `[4; 3]` is the same arithmetic as the dot product `[1; -2] · [4; 3]`.
- A 1×2 matrix looks like a vector tipped on its side.
- So there is a natural association: tilt a vector on its side to get a 1×2 matrix, or tip the matrix back up to get the vector. This hints at a real connection between transformations to numbers and vectors themselves.

## 6. Projection onto a Diagonal Number Line

- Place a copy of the number line diagonally through the origin, with 0 at the origin.
- Let `u-hat` be the 2D unit vector whose tip sits at the 1 mark.
- Projecting 2D vectors straight onto this line is a function from 2D vectors to numbers, and it is linear (evenly spaced dots stay evenly spaced).
- The outputs are numbers, not 2D vectors, so the transformation has a 1×2 matrix: where do `i-hat` and `j-hat` land?

![Projecting onto a diagonal number line](images/ch9-duality-projection.png)

*Figure 3 — project `i-hat` and `j-hat` onto the diagonal number line. `i-hat` lands on the x-coordinate of `u-hat` (0.6), `j-hat` on its y-coordinate (0.8), so the projection matrix is `[0.6 0.8]`. Chapter 9 PDF, p. 2; grayscale.*

- **Symmetry argument:** `i-hat` and `u-hat` are both unit vectors, so projecting `i-hat` onto `u-hat`'s line looks like projecting `u-hat` onto the x-axis. That just gives `u-hat`'s x-coordinate. So `i-hat` lands on the x-coordinate of `u-hat`.
- The same reasoning gives the y-coordinate of `u-hat` for `j-hat`.
- So the matrix of the projection is `[x-coordinate of u-hat  y-coordinate of u-hat]`. Applying it to any vector is computationally identical to taking the dot product with `u-hat`.
- This is why dotting with a unit vector means projecting onto its span and taking the signed length.

> **Worked check**
> `u-hat = [0.6; 0.8]` is a unit vector (`0.36 + 0.64 = 1`). Projecting `[4; 3]` onto its line gives `0.6·4 + 0.8·3 = 4.8`. Scale `u-hat` by 3 and every landing spot triples: the result is `3 · 4.8 = 14.4`.

- **Non-unit vectors:** scaling `u-hat` by 3 scales its coordinates by 3, so the matrix sends `i-hat` and `j-hat` to three times where they landed. So dotting with a non-unit vector means projecting onto it, then scaling by the vector's length.

## 7. Duality

We started with a linear transformation to the number line defined purely geometrically by projection, with no mention of vectors or dot products. Because it is linear, it must have a 1×2 matrix — and that is the same as a dot product with some 2D vector.

> **The lesson**
> Whenever you have a linear transformation whose output is the number line, however it was defined, there is a **unique vector `v`** such that applying the transformation is the same as taking the dot product with `v`.

This is called **duality**: a natural but surprising correspondence between two types of mathematical thing. It is hard to define precisely, and it shows up all over math.

| Object | Its dual |
|---|---|
| A vector `v` | the linear transformation it encodes: `x ↦ v · x` |
| A linear transformation from a space to the number line | a certain vector in that space |

- Deeper meaning: dotting two vectors is a way to translate one of them into the world of transformations.
- Sometimes a vector is easier to understand not as an arrow but as the physical embodiment of a linear transformation.
- It is easier for us to think about arrows than about moving all of space onto the number line.
- The next video (cross products) shows another example of duality.

## 8. Quick Reference

| Idea | Plain meaning |
|---|---|
| Dot product (numeric) | multiply matching entries, add. Result is a number. |
| Dot product (geometric) | project one vector onto the other, multiply the projection length by the other length |
| Sign | positive same way, zero perpendicular, negative opposite |
| Order | `v · w = w · v` |
| Scaling | `(c·v) · w = c·(v · w)` |
| 1×2 matrix | a transformation from 2D to the number line; looks like a vector on its side |
| Dot with a unit vector | projects onto its line and gives the signed length |
| Duality | a vector and a 2D-to-number linear transformation encode each other |

## 9. Check Your Paper Work in NumPy

```python
import numpy as np

print(np.dot([1, 2], [3, 4]))                  # 11
print(np.dot([6, 2, 8, 3], [1, 8, 5, 3]))      # 71
print(np.dot([1, 0], [0, 1]))                  # 0     perpendicular
print(np.dot([2, 4], [3, 4]))                  # 22    twice the 11: scaling

u = np.array([0.6, 0.8])
print(np.linalg.norm(u))                       # 1.0   a unit vector
print(u @ np.array([4, 3]))                    # 4.8   projection onto u's line

M = np.array([[1, -2]])                        # a 1x2 matrix
print(M @ np.array([4, 3]))                    # [-2]  same as [1, -2] . [4, 3]
```

> **Do not mix up**
> - The dot product of two vectors is a number, not a vector.
> - Pair entries in the same position: for `[2; 3] · [4; -1]` it is `2·4 + 3·(-1) = 5`, not `2·4 + 2·(-1)`.
> - Both vectors must have the same dimension.
> - Dot product zero means perpendicular, not that a vector is zero.

## Reference images

All figures below are grayscale crops of the vector drawings in the original PDF. No diagrams were redrawn — what you see is the source material.

| Figure | File | Shows | Source |
|---|---|---|---|
| Fig 1 | [ch9-dot-projection.png](images/ch9-dot-projection.png) | projecting `w` onto `v`, with the projection length | Chapter 9 PDF, p. 1 |
| Fig 2 | [ch9-dot-signs.png](images/ch9-dot-signs.png) | positive, zero and negative dot products | Chapter 9 PDF, p. 1 |
| Fig 3 | [ch9-duality-projection.png](images/ch9-duality-projection.png) | diagonal number line and the projections of `i-hat` and `j-hat` | Chapter 9 PDF, p. 2 |

## Remember

- Dot product: pair matching entries, multiply, add. The answer is a scalar.
- Geometrically: `v · w` = `|v|` times the signed projection of `w` onto `v`.
- Sign: positive = generally same direction, zero = perpendicular, negative = generally opposite.
- `v · w = w · v`, and scaling either vector scales the result.
- A 1×2 matrix is a vector on its side; it sends 2D vectors to the number line.
- Dotting with a unit vector gives the signed projection length.
- Duality: every 2D-to-number linear transformation is a dot product with a unique vector.

---
[Index](README.md) | [← Previous](chapter-4-matrix-multiplication.md) | [Next → Chapter 13](chapter-13-change-of-basis.md)
