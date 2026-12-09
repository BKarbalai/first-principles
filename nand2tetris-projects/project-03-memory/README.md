# Project 3: Memory

`8 chips · 197 lines of HDL · Oct 30 – Nov 6, 2026`

Time gets added: a clock, a bit that remembers, and RAM built by stacking smaller RAMs.

## Chips

| File | Chip | What it does | Built from |
|---|---|---|---|
| [Bit.hdl](Bit.hdl) | `Bit` | 1-bit register: load a new value or hold the old one | `DFF`, `Mux` |
| [Register.hdl](Register.hdl) | `Register` | 16-bit register | 16 × `Bit` |
| [PC.hdl](PC.hdl) | `PC` | program counter: reset, load or increment | `Register`, `Inc16`, 3 × `Mux16` |
| [RAM8.hdl](RAM8.hdl) | `RAM8` | 8 registers, addressable | 8 × `Register`, `DMux8Way`, `Mux8Way16` |
| [RAM64.hdl](RAM64.hdl) | `RAM64` | 64 registers | 8 × `RAM8`, `DMux8Way`, `Mux8Way16` |
| [RAM512.hdl](RAM512.hdl) | `RAM512` | 512 registers | 8 × `RAM64` |
| [RAM4K.hdl](RAM4K.hdl) | `RAM4K` | 4096 registers | 8 × `RAM512` |
| [RAM16K.hdl](RAM16K.hdl) | `RAM16K` | 16384 registers | 4 × `RAM4K` |

## What's inside

- `Bit`: a `DFF` holds the value. A `Mux` in front chooses between the old output and the new input based on `load`.
- `Register`: 16 `Bit` chips sharing one `load` line.
- `PC`: reset beats load, load beats increment. Three `Mux16` chips implement that priority, then a `Register` stores the result.
- RAM hierarchy: each level splits the address. The low bits choose a register inside one block; the high bits choose which block, using `DMux` to route the write and `Mux` to pick the read.

The program counter:

```hdl
Register(in=next, load=true, out=out, out=cur);
Inc16(in=cur, out=plus1);
Mux16(a=cur, b=plus1, sel=inc, out=m1);
Mux16(a=m1, b=in, sel=load, out=m2);
Mux16(a=m2, b=false, sel=reset, out=next);
```

`RAM64` uses the low 3 address bits inside each `RAM8` and the high 3 bits to choose the chip. `RAM16K` uses the top 2 bits for its 4 `RAM4K` blocks.

All 8 chips pass. `RAM16K.tst` needs extra JVM heap when every lower RAM chip is the custom gate-level version:

```text
set JAVA_TOOL_OPTIONS=-Xmx1200m
```

---

[← Project 2](../project-02-boolean-arithmetic/) | [Index](../README.md) | [Next → Project 4](../project-04-machine-language/)
