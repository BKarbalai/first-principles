# Project 5: Computer Architecture

`3 chips · 110 lines of HDL · Oct 30 – Nov 19, 2026`

Put the pieces together: the CPU executes Hack instructions, memory maps RAM and I/O, and the computer wires CPU + memory + ROM into one machine.

## Chips

| File | Chip | What it does | Built from |
|---|---|---|---|
| [CPU.hdl](CPU.hdl) | `CPU` | fetches, decodes and executes one instruction per cycle | `ALU`, `ARegister`, `DRegister`, `PC`, gates |
| [Memory.hdl](Memory.hdl) | `Memory` | 16K RAM + 8K screen + keyboard, as one address space | `RAM16K`, `Screen`, `Keyboard`, `DMux4Way`, `Mux4Way16` |
| [Computer.hdl](Computer.hdl) | `Computer` | the whole Hack machine | `CPU`, `Memory`, `ROM32K` |

## CPU

The instruction word decides everything:

- `instruction[15]` is 0 for an A-instruction, 1 for a C-instruction.
- A-instruction: load the 15-bit value into A (`loadA = !instruction[15] | instruction[5]`).
- C-instruction: the ALU control bits are `instruction[11..6]`, destination bits are `instruction[4..3]`, jump bits are `instruction[2..0]`.
- `writeM = instruction[15] & instruction[3]`, so only C-instructions can write memory.
- Jump logic compares the ALU flags `zr`/`ng` with the requested jump bits; `loadPC` is true only for a C-instruction whose condition holds.

The jump logic:

```hdl
Not(in=ngout, out=notng);
Not(in=zrout, out=notzr);
And(a=notng, b=notzr, out=pos);
And(a=instruction[2], b=ngout, out=jlt);
And(a=instruction[1], b=zrout, out=jeq);
And(a=instruction[0], b=pos, out=jgt);
Or(a=jlt, b=jeq, out=jle);
Or(a=jle, b=jgt, out=jumpcond);
And(a=instruction[15], b=jumpcond, out=loadPC);
```

## Memory map

| Address range | Chip | Size |
|---|---|---|
| `0x0000–0x3FFF` | `RAM16K` | 16K words |
| `0x4000–0x5FFF` | `Screen` | 8K words |
| `0x6000` | `Keyboard` | 1 word |

`address[13..14]` selects the region. Writes go through a `DMux4Way`, reads come back through a `Mux4Way16`.

## Computer

`Computer` is just three chips: `CPU`, `Memory`, and `ROM32K`. The program lives in ROM, instructions arrive through `instruction`, and `reset` restarts execution at address 0.

`CPU.tst`, `CPU-external.tst`, and the `ComputerAdd/Max/Rect` tests all pass.

---

[← Project 4](../project-04-machine-language/) | [Index](../README.md) | [Next → Project 6](../project-06-assembler/)
