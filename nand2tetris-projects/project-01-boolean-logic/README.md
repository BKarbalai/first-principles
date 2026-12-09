# Project 1: Boolean Logic

`15 chips · 423 lines of HDL · Oct 30 – Nov 4, 2026`

Build the gate layer from one primitive: `Nand`. Every chip in the Hack computer ultimately reduces to this.

## Chips

| File | Chip | What it does | Built from |
|---|---|---|---|
| [Not.hdl](Not.hdl) | `Not` | inverts one bit | `Nand` |
| [And.hdl](And.hdl) | `And` | 1 only when both inputs are 1 | `Nand` |
| [Or.hdl](Or.hdl) | `Or` | 1 when either input is 1 | `Nand` (De Morgan) |
| [Xor.hdl](Xor.hdl) | `Xor` | 1 when the inputs differ | `Nand` |
| [Mux.hdl](Mux.hdl) | `Mux` | output = `a` or `b`, chosen by `sel` | `Nand` |
| [DMux.hdl](DMux.hdl) | `DMux` | routes the input to one of two outputs | `Nand` |
| [Not16.hdl](Not16.hdl) | `Not16` | 16-bit NOT | 16 × `Not` |
| [And16.hdl](And16.hdl) | `And16` | 16-bit AND | 16 × `And` |
| [Or16.hdl](Or16.hdl) | `Or16` | 16-bit OR | 16 × `Or` |
| [Mux16.hdl](Mux16.hdl) | `Mux16` | 16-bit 2-way select | 16 × `Mux` |
| [Or8Way.hdl](Or8Way.hdl) | `Or8Way` | ORs all 8 bits into one | `Or` tree |
| [Mux4Way16.hdl](Mux4Way16.hdl) | `Mux4Way16` | selects one of 4 16-bit inputs | `Mux16` |
| [Mux8Way16.hdl](Mux8Way16.hdl) | `Mux8Way16` | selects one of 8 16-bit inputs | `Mux4Way16`, `Mux16` |
| [DMux4Way.hdl](DMux4Way.hdl) | `DMux4Way` | routes to one of 4 outputs | `DMux` |
| [DMux8Way.hdl](DMux8Way.hdl) | `DMux8Way` | routes to one of 8 outputs | `DMux`, `DMux4Way` |

## What's inside

- Everything is `Nand`. `Not` is just `Nand(a=in, b=in)`; `And` is two Nands — one computes the NAND, the second is wired as a NOT to invert it.
- Wide chips do not need new logic: they apply the 1-bit chip to every bit in parallel.
- Multi-way selectors are built recursively from 2-way ones. Two `Mux4Way16` plus one `Mux16` make one `Mux8Way16`.

`Xor` from five Nands:

```hdl
Nand(a=a, b=a, out=nota);
Nand(a=nota, b=b, out=notab);
Nand(a=b, b=b, out=notb);
Nand(a=a, b=notb, out=notba);
Nand(a=notab, b=notba, out=out);
```

All 15 chips pass their official `.tst` scripts.

---

[← Project 0](../project-00-orientation/) | [Index](../README.md) | [Next → Project 2](../project-02-boolean-arithmetic/)
