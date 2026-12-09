// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: projects/4/Mult.asm

// Multiplies R0 and R1 and stores the result in R2.
// (R0, R1, R2 refer to RAM[0], RAM[1], and RAM[2], respectively.)
// The algorithm is based on repetitive addition.

@R2
M=0          // R2 = 0

@R0
D=M
@x
M=D          // x = R0

@R1
D=M
@left
M=D          // left = R1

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
0;JMP        // back to the test

(END)
@END
0;JMP        // stop here forever
