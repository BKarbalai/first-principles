# Nand2Tetris Projects 0–6

The Hack computer from a single NAND gate: gates → ALU → memory → machine language → CPU → assembler. Part I of [Nand2Tetris](https://www.nand2tetris.org/course), built Oct 30 – Nov 23, 2026.

| | |
|---|---|
| Projects | 0–6 |
| HDL chips | 31 |
| Lines of HDL | 863 |
| Hack assembly | 2 programs, 78 lines |
| Assembler | 89 lines of Python |
| Verified | all chip tests pass; assembler output matches the official assembler |

## The stack

```text
NAND
└── NOT, AND, OR, XOR, MUX, DMUX ...              Project 1
    └── HalfAdder, FullAdder, Add16, ALU          Project 2
        └── Bit, Register, PC, RAM8 ... RAM16K    Project 3
            └── Mult, Fill                        Project 4
                └── CPU, Memory, Computer         Project 5
                    └── assembler → Pong.hack     Project 6
```

## Projects

| # | Project | File type | What I built | Code |
|---|---|---|---|---|
| 0 | Orientation | `.txt` | software setup + course submission | [folder](project-00-orientation/) |
| 1 | Boolean Logic | `.hdl` | 15 gates and selectors, from NAND up | [folder](project-01-boolean-logic/) |
| 2 | Boolean Arithmetic | `.hdl` | adders, incrementer, full ALU | [folder](project-02-boolean-arithmetic/) |
| 3 | Memory | `.hdl` | bit → register → RAM16K, program counter | [folder](project-03-memory/) |
| 4 | Machine Language | `.asm` | Mult and Fill in Hack assembly | [folder](project-04-machine-language/) |
| 5 | Computer Architecture | `.hdl` | CPU, memory map, whole computer | [folder](project-05-computer-architecture/) |
| 6 | Assembler | `.py` | Hack assembler → 27,483-instruction `Pong.hack` | [folder](project-06-assembler/) |

## What the file types are

| Type | Meaning |
|---|---|
| `.hdl` | Hardware Description Language — a chip written as a wiring of lower-level chips; simulated with the official Hardware Simulator. |
| `.asm` | Hack assembly — symbolic machine instructions for the Hack CPU. |
| `.hack` | 16-bit machine code, one instruction per line; loaded into the CPU Emulator / ROM32K. |
| `.py` | The Project 6 assembler: reads `.asm`, writes `.hack`. |
| `.tst` / `.cmp` | Official test script and expected output. They live in the course suite, not in this folder. |

## Run it

The official tools are free at [nand2tetris.org/software](https://www.nand2tetris.org/software).

- **Chip:** open the matching `.tst` from the course suite in `HardwareSimulator`; it loads the `.hdl` from the same folder.
- **Program:** open the `.tst` in `CPUEmulator`. `Mult.tst` assembles and runs `Mult.asm`; `Fill.tst` is interactive (press a key to paint the screen).
- **Assembler:** put `Pong.asm` next to `assembler.py` and run `python assembler.py`. It writes `Pong.hack`. The input name is hardcoded at the bottom of the script.

## Verification

| Project | Test |
|---|---|
| 1 | all 15 `.tst` scripts pass |
| 2 | all 5 pass, including the full `ALU.tst` |
| 3 | all 8 pass; `RAM16K.tst` needs extra JVM heap when every lower RAM chip is custom |
| 4 | `Mult.tst` passes; `Fill` is the interactive screen test |
| 5 | `CPU.tst`, `CPU-external.tst`, `ComputerAdd/Max/Rect.tst` all pass |
| 6 | output for `Pong.asm` is byte-identical to the official assembler |

## Source notes

The source files are copied from the course suite on my Desktop (`nand2tetris/nand2tetris/projects`), keeping the code I wrote, the orientation file, three small assembler examples, and the compiled `Pong.hack`. Tests and the large course inputs stay in the suite.

Four files needed fixes before they would run. They are fixed in this copy so the showcase works; the originals on the Desktop are untouched:

- `project-01-boolean-logic/And.hdl` — missing commas in the second `Nand(...)`.
- `project-03-memory/RAM64.hdl` — corrected the address slices and chip names; it now selects one of eight `RAM8` chips.
- `project-04-machine-language/Mult.asm` — now reads `R0`/`R1` and writes `R2`, as the project spec requires.
- `project-05-computer-architecture/CPU.hdl` — removed a duplicated `PARTS:` line.

## Scope

This covers Part I, Projects 0–6. Part II — VM, compiler and OS (Projects 7–12) — is the next layer up.
