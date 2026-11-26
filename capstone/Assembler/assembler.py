"""
assembler.py - Beginner-friendly Hack Assembler in Python
Student: Ankit Maity | Roll No: 2501360007 | K = 7 (K mod 3 = 1)

Extra feature (K mod 3 = 1):
    For any wrong/invalid line, print a clear error message with the
    original line number (e.g., "Line 7: invalid instruction ...")
    instead of crashing with a Python traceback.

Usage:
    python assembler.py <input_file.asm>
"""

import sys
import os


# Lookup tables for C-instruction binary encoding (111 a c1c2c3c4c5c6 d1d2d3 j1j2j3)
COMP_TABLE = {
    "0":   "0101010",
    "1":   "0111111",
    "-1":  "0111010",
    "D":   "0001100",
    "A":   "0110000",
    "!D":  "0001101",
    "!A":  "0110001",
    "-D":  "0001111",
    "-A":  "0110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "D+A": "0000010",
    "D-A": "0010011",
    "A-D": "0000111",
    "D&A": "0000000",
    "D|A": "0010101",
    "M":   "1110000",
    "!M":  "1110001",
    "-M":  "1110011",
    "M+1": "1110111",
    "M-1": "1110010",
    "D+M": "1000010",
    "D-M": "1010011",
    "M-D": "1000111",
    "D&M": "1000000",
    "D|M": "1010101",
}

DEST_TABLE = {
    "":    "000",
    "M":   "001",
    "D":   "010",
    "MD":  "011",
    "A":   "100",
    "AM":  "101",
    "AD":  "110",
    "AMD": "111",
}

JUMP_TABLE = {
    "":    "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111",
}


def create_symbol_table():
    """Create the initial symbol table with predefined Hack symbols."""
    table = {
        "SP": 0,
        "LCL": 1,
        "ARG": 2,
        "THIS": 3,
        "THAT": 4,
        "SCREEN": 16384,
        "KBD": 24576,
    }
    for i in range(16):
        table[f"R{i}"] = i
    return table


def is_valid_symbol(name):
    """Check if a symbol name is valid (letters, digits, _, ., $, : and not starting with a digit)."""
    if not name or name[0].isdigit():
        return False
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_.$:")
    for ch in name:
        if ch not in allowed:
            return False
    return True


def clean_line(raw_line):
    """Remove comments (// ...) and all whitespace from a line."""
    if "//" in raw_line:
        raw_line = raw_line.split("//", 1)[0]
    # Remove spaces, tabs, and newlines
    return "".join(raw_line.split())


def first_pass(lines, symbol_table):
    """
    First pass:
    - Clean comments and blank lines.
    - Record (LABEL) positions in symbol_table.
    - Return a list of (line_number, instruction) tuples.
    """
    instructions = []
    rom_address = 0

    for line_num, raw_line in enumerate(lines, start=1):
        code = clean_line(raw_line)
        if code == "":
            continue

        # Check if this line is a label declaration like (LOOP)
        if code.startswith("(") or code.endswith(")"):
            if not (code.startswith("(") and code.endswith(")")):
                print(f"Line {line_num}: invalid label syntax '{code}'")
                return None
            label = code[1:-1]
            if not is_valid_symbol(label):
                print(f"Line {line_num}: invalid label name '{label}'")
                return None
            symbol_table[label] = rom_address
        else:
            instructions.append((line_num, code))
            rom_address += 1

    return instructions


def translate_a_instruction(line_num, code, symbol_table, next_ram_address):
    """
    Translate an A-instruction (@value or @symbol) into a 16-bit binary string.
    Returns (binary_code, updated_next_ram_address) or (None, next_ram_address) on error.
    """
    target = code[1:]
    if target == "":
        print(f"Line {line_num}: invalid A-instruction '{code}' (missing value or symbol)")
        return None, next_ram_address

    # Case 1: Numeric constant like @100
    if target.isdigit():
        value = int(target)
        if value < 0 or value > 32767:
            print(f"Line {line_num}: A-instruction value '{target}' out of range (0..32767)")
            return None, next_ram_address
        return format(value, "016b"), next_ram_address

    # Case 2: Symbol (label or variable)
    if not is_valid_symbol(target):
        print(f"Line {line_num}: invalid symbol '{target}' in A-instruction")
        return None, next_ram_address

    if target not in symbol_table:
        symbol_table[target] = next_ram_address
        next_ram_address += 1

    address = symbol_table[target]
    return format(address, "016b"), next_ram_address


def translate_c_instruction(line_num, code):
    """
    Translate a C-instruction (dest=comp;jump) into a 16-bit binary string.
    Returns the 16-bit binary string, or None if invalid.
    """
    dest = ""
    comp = code
    jump = ""

    # Split optional dest=
    if "=" in comp:
        parts = comp.split("=")
        if len(parts) != 2:
            print(f"Line {line_num}: invalid instruction '{code}' (too many '=' signs)")
            return None
        dest, comp = parts[0], parts[1]

    # Split optional ;jump
    if ";" in comp:
        parts = comp.split(";")
        if len(parts) != 2:
            print(f"Line {line_num}: invalid instruction '{code}' (too many ';' signs)")
            return None
        comp, jump = parts[0], parts[1]

    if dest not in DEST_TABLE:
        print(f"Line {line_num}: invalid destination '{dest}' in '{code}'")
        return None
    if comp not in COMP_TABLE:
        print(f"Line {line_num}: invalid computation '{comp}' in '{code}'")
        return None
    if jump not in JUMP_TABLE:
        print(f"Line {line_num}: invalid jump '{jump}' in '{code}'")
        return None

    return "111" + COMP_TABLE[comp] + DEST_TABLE[dest] + JUMP_TABLE[jump]


def assemble_file(input_path):
    """Assemble a .asm file into a .hack file."""
    if not os.path.isfile(input_path):
        print(f"Error: file not found -> '{input_path}'")
        return False

    with open(input_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    symbol_table = create_symbol_table()

    # Pass 1: clean lines and record labels
    instructions = first_pass(lines, symbol_table)
    if instructions is None:
        return False

    # Pass 2: translate instructions to 16-bit binary
    binary_lines = []
    next_ram_address = 16

    for line_num, code in instructions:
        if code.startswith("@"):
            binary_code, next_ram_address = translate_a_instruction(
                line_num, code, symbol_table, next_ram_address
            )
            if binary_code is None:
                return False
        else:
            binary_code = translate_c_instruction(line_num, code)
            if binary_code is None:
                return False

        binary_lines.append(binary_code)

    # Write output .hack file
    base_name = os.path.splitext(input_path)[0]
    output_path = base_name + ".hack"

    with open(output_path, "w", encoding="utf-8") as f:
        for line in binary_lines:
            f.write(line + "\n")

    print(f"Assembled '{input_path}' -> '{output_path}' ({len(binary_lines)} instructions)")
    return True


def main():
    if len(sys.argv) != 2:
        print("Usage: python assembler.py <file.asm>")
        sys.exit(1)

    success = assemble_file(sys.argv[1])
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()
