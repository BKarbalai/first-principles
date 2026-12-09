# Project 2: Boolean Arithmetic

`5 chips · 133 lines of HDL · Oct 30 – Nov 5, 2026`

Turn gates into arithmetic. Each chip adds one more piece until the whole ALU exists.

## Chips

| File | Chip | What it does | Built from |
|---|---|---|---|
| [HalfAdder.hdl](HalfAdder.hdl) | `HalfAdder` | adds two bits → sum + carry | `Xor`, `And` |
| [FullAdder.hdl](FullAdder.hdl) | `FullAdder` | adds two bits plus a carry-in | two `HalfAdder`, `Or` |
| [Add16.hdl](Add16.hdl) | `Add16` | 16-bit addition | 16 × `FullAdder` (ripple carry) |
| [Inc16.hdl](Inc16.hdl) | `Inc16` | adds 1 | `Add16` |
| [ALU.hdl](ALU.hdl) | `ALU` | 18 functions, controlled by 6 bits | `Mux16`, `Not16`, `And16`, `Add16`, `Or8Way` |

## What's inside

- `HalfAdder`: sum is `Xor`, carry is `And`.
- `FullAdder`: two half adders plus an `Or` to combine the carries.
- `Add16`: 16 full adders chained carry-to-carry. The final carry is ignored, which is two's-complement overflow.
- `Inc16`: `Add16` with the second input fixed to 1.
- `ALU`: applies `zx`/`nx` to x and `zy`/`ny` to y, chooses AND or ADD with `f`, then optionally inverts with `no`.

The two flags at the end of the ALU:

```hdl
Or8Way(in=low, out=lowany);
Or8Way(in=high, out=highany);
Or(a=highany, b=lowany, out=anyone);
Not(in=anyone, out=zr);   // zr = 1 only when all 16 output bits are 0
```

`ng` is simply `out[15]`, the sign bit.

All 5 chips pass, including the full `ALU.tst`.

---

[← Project 1](../project-01-boolean-logic/) | [Index](../README.md) | [Next → Project 3](../project-03-memory/)
