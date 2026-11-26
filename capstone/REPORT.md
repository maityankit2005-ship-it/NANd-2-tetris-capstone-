# Capstone Project Report: Make the Computer Draw a Box

**Course:** Nand to Tetris – I (ETCCNT301)  
**Department:** School of Engineering & Technology, K.R. Mangalam University  
**Student Name:** Ankit Maity  
**Roll Number:** 2501360007  
**Personal Number (K):** 7  

---

## 1. Project Introduction

The goal of this capstone project is to build the complete 16-bit Hack computer and write both a Python assembler and a Hack assembly program that draws a black rectangular box on the screen while any keyboard key is pressed, and clears the box when the key is released.

My personal number **K** is **7** (the last two digits of my roll number `2501360007`). This value customizes two parts of my project:
- **Assembler Extra Feature (`K mod 3 = 7 mod 3 = 1`):** If any line in a `.asm` file is invalid, the assembler prints a clear error message with the exact line number instead of crashing.
- **Box Dimensions:**
  - **Starting Row:** `K = 7` (starting RAM address `16384 + 32 × 7 = 16608`)
  - **Height:** `20` rows (rows `7` through `26`)
  - **Width:** `16 × ((7 mod 4) + 1) = 16 × 4 = 64` pixels (`4` memory words per row from the left edge)

---

## 2. Part A – Building the Hack Computer (HDL)

In Part A, I connected the basic logic gates, ALU, registers, memory chips, and Program Counter into three top-level HDL files inside `capstone/HDL/`:

1. **`Memory.hdl`**  
   Combines three memory devices into a single 15-bit address space (`0` to `24576`):
   - `0x0000 – 0x3FFF` (`address[14] = 0`): `RAM16K` (16K data memory)
   - `0x4000 – 0x5FFF` (`address[13..14] = 10`): `Screen` (8K screen memory map)
   - `0x6000` (`address[13..14] = 11`): `Keyboard` (16-bit keycode register)  
   `DMux4Way` routes the `load` signal to the correct chip, and `Mux4Way16` selects the output. All built-in lab chips (`RAM16K`, `Screen`, `Keyboard`, `DMux4Way`, `Mux4Way16`, `Or`) were used.

2. **`CPU.hdl`**  
   Implements the Fetch-Decode-Execute cycle for 16-bit Hack instructions:
   - Bit `15` (`instruction[15]`) selects between an **A-instruction** (`0`) and a **C-instruction** (`1`).
   - `ARegister` loads either the instruction constant (A-instruction) or the ALU output (when `d1` = `instruction[5]` is `1`).
   - `DRegister` loads the ALU output when `d2` = `instruction[4]` is `1`.
   - `Mux16` chooses between `A` and `inM` using the `a`-bit (`instruction[12]`).
   - The `ALU` computes the operation from `instruction[11..6]` and outputs `zr` (zero) and `ng` (negative).
   - `writeM` is enabled when `instruction[15]` and `d3` (`instruction[3]`) are both `1`.
   - Jump logic combines `j1, j2, j3` (`instruction[2..0]`) with `zr` and `ng` to decide whether `PC` loads `ARegister` or increments.

3. **`Computer.hdl`**  
   Connects `ROM32K` (instruction memory), `CPU`, and `Memory` together with a single `reset` input.

### Hardware Test Results

All official non-interactive tests were run in the Nand2Tetris Hardware Simulator and passed:
- `CPU.tst`: *End of script - Comparison ended successfully*
- `ComputerAdd.tst`: *End of script - Comparison ended successfully*
- `ComputerMax.tst`: *End of script - Comparison ended successfully*
- `ComputerRect.tst`: *End of script - Comparison ended successfully*
- `Memory.tst`: Run interactively in Hardware Simulator GUI (with Screen view enabled and `'K'`/`'Y'` keys pressed).

### Hardware Test Screenshots

**1. `CPU.hdl` (`CPU.tst`)**  
![CPU Test](screenshots/CPU_Test.jpg)

**2. `Memory.hdl` (`Memory.tst`)**  
![Memory Test](screenshots/Memory_Test.jpg)

**3. `Computer.hdl` (`ComputerAdd.tst`)**  
![ComputerAdd Test](screenshots/ComputerAdd_Test.jpg)

---

## 3. Part B – Python Assembler (`assembler.py`)

I wrote `capstone/Assembler/assembler.py` in simple, beginner-friendly Python using a two-pass design:

1. **First Pass (`first_pass`):**  
   Reads the `.asm` file line by line while keeping track of the original 1-based line number. It removes `//` comments and whitespace, skips blank lines, and records label declarations like `(LOOP)` in the `symbol_table` with their ROM instruction address.

2. **Second Pass (`assemble_file`):**  
   Translates each remaining instruction into a 16-bit binary string:
   - **A-instructions (`@value` or `@symbol`):** Numbers are converted directly to `0` + 15-bit binary. Known symbols (`R0–R15`, `SP`, `LCL`, `ARG`, `THIS`, `THAT`, `SCREEN`, `KBD`, and labels) are looked up in `symbol_table`. New variables are assigned RAM addresses starting at `16` (`16, 17, 18, ...`).
   - **C-instructions (`dest=comp;jump`):** Encoded as `111` + 7-bit `comp` + 3-bit `dest` + 3-bit `jump` using dictionary lookup tables (`COMP_TABLE`, `DEST_TABLE`, `JUMP_TABLE`).

3. **Personal Extra Feature (`K mod 3 = 1`):**  
   If an instruction has invalid syntax, an unknown mnemonic, a negative/out-of-range constant, or an invalid symbol, the assembler prints a clear message with the line number (for example: `Line 87: invalid computation 'M+D' in 'M=M+D'`) and exits cleanly without crashing.

### Assembler Verification

Tested on `Add.asm` (6 instructions), `Max.asm` (16 instructions), `Rect.asm` (25 instructions), and `Pong.asm` (27,483 instructions). The generated `Add.hack`, `Max.hack`, and `Rect.hack` matched the official `.hack` reference files with zero differences.

*(Insert screenshots here: `screenshots/Assembler_Output.png`, plus VS Code screenshot of `assembler.py`)*

---

## 4. Part C – Drawing the Black Box (`Box.asm`)

`capstone/Box/Box.asm` continuously polls the keyboard memory register (`@KBD`, RAM address `24576`):
- If `KBD != 0` (a key is pressed), `color` is set to `-1` (`1111111111111111` in binary, turning 16 pixels black).
- If `KBD == 0` (no key is pressed), `color` is set to `0` (clearing 16 pixels to white).

### Box Geometry (`K = 7`)
- **Starting address:** `SCREEN + 32 × 7 = 16384 + 224 = 16608`
- **Rows (`ROW_LOOP`):** Loops `20` times (`row = 20` down to `1`), adding `32` to `addr` after each row (`NEXT_ROW`).
- **Columns (`COL_LOOP`):** Loops `4` times per row (`col = 4` down to `1`), writing `color` to `word_addr` and incrementing `word_addr` by `1` to draw `4 × 16 = 64` pixels from the left edge.

`Box.asm` was assembled into `Box.hack` (53 instructions) using my own `assembler.py` and verified in the CPU Emulator.

### Box Execution Screenshots

**1. Key Pressed (`Char code: 97`) – 64 × 20 Black Box at Row 7**  
![Box Pressed](screenshots/Box_Pressed.jpg)

**2. Key Released (`Char code: 0`) – Screen Cleared**  
![Box Released](screenshots/Box_Released.jpg)

---

## 5. One Mistake Encountered and How It Was Fixed

While writing `Box.asm` to move down to the next screen row (`addr = addr + 32`), I initially wrote `M=M+D` after loading `32` into `D`. When I ran my own `assembler.py`, its `K mod 3 = 1` error checker immediately caught the mistake and printed:  
`Line 87: invalid computation 'M+D' in 'M=M+D'`.  
I realized that the Hack ALU instruction set defines `D+M` (and `D+A`), not `M+D`, because `D` is always the `x` input of the ALU. Changing `M=M+D` to `M=D+M` fixed the error, and `Box.asm` assembled cleanly into `Box.hack`.

---

## 6. Conclusion

Through this capstone project, I built the Hack computer hardware (`CPU`, `Memory`, `Computer`), implemented a two-pass Python assembler with line-number error reporting, and wrote a working Hack assembly program that responds to keyboard input in real time. Connecting hardware, machine code, and assembly together gave me a clear end-to-end understanding of how a computer executes programs and controls screen output.
