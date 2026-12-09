# Project 4: Machine Language

`2 programs · 78 lines of Hack assembly · Nov 13, 2026`

Write real programs for the Hack CPU before building the CPU itself.

## Programs

| File | Program | What it does |
|---|---|---|
| [Mult.asm](Mult.asm) | `Mult` | `R2 = R0 × R1`, by repeated addition |
| [Fill.asm](Fill.asm) | `Fill` | blackens the screen while a key is held, clears it when released |

## Mult

The multiplier clears `R2`, then adds `R0` to it `R1` times. A RAM word (`left`) is the loop counter.

```asm
@R2
M=0          // R2 = 0

(LOOP)
@left
D=M
@END
D;JLE        // if left <= 0, leave the loop

@x
D=M
@R2
M=M+D        // R2 = R2 + x

@left
M=M-1        // left = left - 1

@LOOP
0;JMP
```

`Mult.tst` passes for all six input pairs, including `6 × 7 = 42`.

## Fill

`Fill` is an infinite loop around the keyboard:

- Read `KBD`. Non-zero means a key is down, so the paint colour is `-1` (all 16 bits set = black).
- Otherwise the colour is `0` (white).
- Paint 8192 words starting at `SCREEN`, then poll the keyboard again.

`Fill.tst` is interactive: select the keyboard in the CPU Emulator, press a key, and watch the screen fill. `Fill.asm` assembles to 33 instructions.

---

[← Project 3](../project-03-memory/) | [Index](../README.md) | [Next → Project 5](../project-05-computer-architecture/)
