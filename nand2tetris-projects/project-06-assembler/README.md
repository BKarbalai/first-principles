# Project 6: Assembler

`1 assembler · 89 lines of Python · 27,483 instructions from Pong.asm · Nov 23, 2026`

Translate Hack assembly into 16-bit machine code. This is the bridge from the hardware half to the software half of the course.

## Files

| File | What it is |
|---|---|
| [assembler.py](assembler.py) | Two-pass Hack assembler |
| [examples/Add.asm](examples/Add.asm) | small course test program |
| [examples/Max.asm](examples/Max.asm) | small course test program |
| [examples/Rect.asm](examples/Rect.asm) | small course test program |
| [Pong.hack](Pong.hack) | compiled output for the course's Pong program |

The source file in the course suite is named `#assembler.py`; the `#` is dropped in this copy so the GitHub link works.

## How it works

Two passes over the source:

1. **Labels.** Walk the file, strip comments and whitespace, and record every `(LABEL)` with the ROM address of the next real instruction.
2. **Translate.** Walk again and emit one 16-bit word per instruction. A-instructions become `0` + a 15-bit value. C-instructions become `111` + 7-bit `comp` + 3-bit `dest` + 3-bit `jump`.

Symbols come from three places:

- The predefined table: `SP`, `LCL`, `ARG`, `THIS`, `THAT`, `R0`–`R15`, `SCREEN`, `KBD`.
- Labels found in pass 1.
- New variables, allocated from address 16 upward on first use.

The main loop:

```python
first_pass("Pong.asm")

with open("Pong.asm") as f, open("Pong.hack", "w") as out:
    for raw in f:
        cleaned = clean(raw)
        k = kind(cleaned)
        if k == "A":
            out.write(translation_a(cleaned) + "\n")
        elif k == "C":
            out.write(translation_c(cleaned) + "\n")
```

## Verified

`Pong.asm` produces 27,483 instructions, byte-identical to the official Nand2Tetris assembler output.

## Run it

The input filename is hardcoded. Put `Pong.asm` next to the script and run:

```text
python assembler.py
```

`Pong.hack` is written in the same folder. To assemble a different program, change the filename at the bottom of the script.

---

[← Project 5](../project-05-computer-architecture/) | [Index](../README.md)
