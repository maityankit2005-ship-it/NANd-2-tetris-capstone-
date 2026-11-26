// Box.asm - Draw a black box while any key is pressed, clear when released
// Student: Ankit Maity | Roll No: 2501360007 | K = 7
//
// Box dimensions for K = 7:
//   Starting row = K = 7       -> SCREEN + 32 * 7 = 16384 + 224 = 16608
//   Height       = 20 rows     -> rows 7 to 26
//   Width        = 16 * ((7 mod 4) + 1) = 16 * 4 = 64 pixels (4 words per row)
//   Horizontal   = Left edge (word offset 0 to 3)

(MAIN_LOOP)
    // Check keyboard memory (RAM[24576])
    @KBD
    D=M
    @KEY_PRESSED
    D;JNE               // If KBD != 0, a key is pressed -> draw black (-1)

    // No key pressed: set color = 0 (white)
    @color
    M=0
    @DRAW_BOX
    0;JMP

(KEY_PRESSED)
    // Key pressed: set color = -1 (16 black pixels: 1111111111111111)
    @color
    M=-1

(DRAW_BOX)
    // Start at row K = 7: address = 16384 + 32 * 7 = 16608
    @16608
    D=A
    @addr
    M=D

    // Draw 20 rows
    @20
    D=A
    @row
    M=D

(ROW_LOOP)
    @row
    D=M
    @MAIN_LOOP
    D;JEQ               // All 20 rows done -> check keyboard again

    // Initialize column pointer and word count (4 words = 64 pixels)
    @addr
    D=M
    @word_addr
    M=D

    @4
    D=A
    @col
    M=D

(COL_LOOP)
    @col
    D=M
    @NEXT_ROW
    D;JEQ               // All 4 words in this row done -> move to next row

    // Write color (0 or -1) to current screen word
    @color
    D=M
    @word_addr
    A=M
    M=D

    // Move to next word on the right (word_addr = word_addr + 1)
    @word_addr
    M=M+1

    // col = col - 1
    @col
    M=M-1

    @COL_LOOP
    0;JMP

(NEXT_ROW)
    // Move down one screen row (addr = addr + 32)
    @32
    D=A
    @addr
    M=D+M

    // row = row - 1
    @row
    M=M-1

    @ROW_LOOP
    0;JMP
