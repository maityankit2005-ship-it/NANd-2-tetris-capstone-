# Nand2Tetris-I Capstone Project: Make the Computer Draw a Box

**Student:** Ankit Maity  
**Roll Number:** 2501360007  
**Personal Number (K):** 7  
**Course:** Nand to Tetris – I (ETCCNT301)

---

## Introduction

This project implements the complete **Hack Computer** from Nand2Tetris-I and makes it draw a black rectangular box on the screen whenever any keyboard key is pressed, clearing the box when the key is released.

Because **K = 7** (last two digits of `2501360007`):
- **Assembler Extra Feature (`7 mod 3 = 1`):** Prints clear error messages with the exact line number for invalid instructions instead of crashing.
- **Box Position & Size:**
  - **Starting Row:** `7` (`SCREEN + 32 * 7 = 16608`)
  - **Height:** `20` rows (rows `7` to `26`)
  - **Width:** `16 × ((7 mod 4) + 1) = 64` pixels (`4` words per row, starting from the left edge)

---

## Project Objectives

1. Build `Memory.hdl`, `CPU.hdl`, and `Computer.hdl` and pass all official Nand2Tetris hardware tests.
2. Write a beginner-friendly two-pass Hack Assembler (`assembler.py`) in Python with line-number error reporting.
3. Write `Box.asm` in Hack assembly, assemble it into `Box.hack` using `assembler.py`, and run it in the CPU Emulator.

---

## Technologies Used

- **Hardware Description Language (HDL):** Hack computer architecture
- **Python 3:** Two-pass Hack Assembler
- **Hack Assembly Language:** Screen and Keyboard memory-mapped I/O program
- **Nand2Tetris Tools:** Hardware Simulator & CPU Emulator

---

## Folder Structure

```text
capstone/
├── HDL/
│   ├── CPU.hdl
│   ├── Memory.hdl
│   └── Computer.hdl
├── Assembler/
│   ├── assembler.py
│   ├── Add.asm / Add.hack
│   ├── Max.asm / Max.hack
│   ├── Rect.asm / Rect.hack
│   └── Pong.asm / Pong.hack
├── Box/
│   ├── Box.asm
│   └── Box.hack
├── screenshots/
│   ├── CPU_Test.jpg
│   ├── Memory_Test.jpg
│   ├── ComputerAdd_Test.jpg
│   ├── Box_Pressed.jpg
│   └── Box_Released.jpg
├── REPORT.md
├── VIVA_QA.md
└── README.md
```

---

## How to Run the HDL Tests (Part A)

1. Open **Hardware Simulator** (`HardwareSimulator.bat`).
2. Copy `CPU.hdl`, `Memory.hdl`, and `Computer.hdl` from `HDL/` into your Nand2Tetris `projects/05/` folder (or load the `.tst` scripts after placing the `.hdl` files in the same folder).
3. Load and run each test script:
   - `CPU.tst`
   - `Memory.tst` *(Select **View → Screen**, then hold `'K'` and `'Y'` when prompted)*
   - `ComputerAdd.tst`
   - `ComputerMax.tst`
   - `ComputerRect.tst`
4. Verify `"End of script - Comparison ended successfully"` appears in the bottom status bar.

---

## How to Run the Python Assembler (Part B)

From the `capstone/Assembler/` folder, run:

```bash
python assembler.py Add.asm
python assembler.py Max.asm
python assembler.py Rect.asm
python assembler.py Pong.asm
```

Each command generates the corresponding `.hack` file in the same folder.

---

## How to Execute `Box.asm` (Part C)

1. Assemble `Box.asm` using your own Python assembler:
   ```bash
   python Assembler/assembler.py Box/Box.asm
   ```
   This creates `Box/Box.hack`.
2. Open **CPU Emulator** (`CPUEmulator.bat`).
3. Load `Box/Box.hack` via **File → Load Program**.
4. Set **Animate** to **No animation** and **Speed** to **Fast** for smooth drawing.
5. Click **Run** (`>>`), press and hold any key on your keyboard (or click the Keyboard icon) to see the **64 × 20 black box** appear at row `7`, and release the key to watch it disappear.

---

## Screenshot Gallery

### 1. Hardware Simulator – `CPU.hdl` (`CPU.tst`)
![CPU Test](screenshots/CPU_Test.jpg)

### 2. Hardware Simulator – `Memory.hdl` (`Memory.tst`)
![Memory Test](screenshots/Memory_Test.jpg)

### 3. Hardware Simulator – `Computer.hdl` (`ComputerAdd.tst`)
![ComputerAdd Test](screenshots/ComputerAdd_Test.jpg)

### 4. CPU Emulator – `Box.hack` (Key Pressed)
![Box Drawn when Key Pressed](screenshots/Box_Pressed.jpg)

### 5. CPU Emulator – `Box.hack` (Key Released)
![Box Cleared when Key Released](screenshots/Box_Released.jpg)

---

## Learning Outcomes

- Understood how the Hack CPU decodes A-instructions and C-instructions and controls the ALU, registers, and Program Counter.
- Learned how RAM, Screen (`16384`), and Keyboard (`24576`) share a single 15-bit memory address space.
- Built a complete two-pass assembler from scratch in Python with symbol resolution and line-number error checking.
- Learned how memory-mapped I/O works in Hack assembly by drawing and clearing pixels dynamically based on keyboard input.
