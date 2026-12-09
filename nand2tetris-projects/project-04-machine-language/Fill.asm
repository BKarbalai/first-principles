// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: projects/4/Fill.asm

// Runs an infinite loop that listens to the keyboard input. 
// When a key is pressed (any key), the program blackens the screen,
// i.e. writes "black" in every pixel. When no key is pressed, 
// the screen should be cleared.

(MAIN)
@KBD
D=M
@BLACK
D;JNE          // key pressed (KBD not 0)? go to BLACK

@color
M=0            // no key: color = white
@PAINT
0;JMP          // hop over the BLACK part

(BLACK)
@color
M=-1           // key pressed: color = black

(PAINT)
@SCREEN
D=A
@addr
M=D            // addr = start of the screen

@8192
D=A
@count
M=D            // count = 8192 words to paint

(FILL)
@count
D=M
@MAIN
D;JLE          // all words painted? go back to MAIN

@color
D=M            // D = the color
@addr
A=M            // A = the address stored in addr
M=D            // paint that screen word

@addr
M=M+1          // next word
@count
M=M-1          // one fewer left
@FILL
0;JMP          // next lap
