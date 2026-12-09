#assembler
dest = {'null': '000', 'M': '001', 'D': '010', 'MD': '011', 'A': '100', 'AM': '101', 'AD': '110', 'AMD': '111'}
jump= {'null': '000', 'JGT': '001', 'JEQ': '010', 'JGE': '011', 'JLT': '100', 'JNE': '101', 'JLE': '110', 'JMP': '111'}
comp = {'0': '0101010', '1': '0111111', '-1': '0111010', 'D': '0001100', 
        'A': '0110000', '!D': '0001101', '!A': '0110001', '-D': '0001111', '-A': '0110011', 'D+1': '0011111', 'A+1': '0110111',
        'D-1': '0001110', 'A-1': '0110010', 'D+A': '0000010', 'D-A': '0010011', 'A-D': '0000111', 'D&A': '0000000', 'D|A': '0010101',
        'M': '1110000', '!M': '1110001', '-M': '1110011', 'M+1': '1110111', 'M-1': '1110010', 'D+M': '1000010',
        'D-M': '1010011', 'M-D': '1000111', 'D&M': '1000000', 'D|M': '1010101'}
def clean(line):
    result = line.split("//")
    result = result[0]
    result = result.strip()
    return result

def translation_a(cleaned):
    result=cleaned[1:]
    result=int(result)
    result=bin(result)[2:]
    result=result.zfill(16)
    return result

def parse_c(line):
    dest = 'null'
    jump = 'null'
    comp = line

    if "=" in comp:
        parts = comp.split("=")
        dest = parts[0]
        comp = parts[1]

    if ";" in comp:
        parts = comp.split(";")
        comp = parts[0]
        jump = parts[1]

    return dest, comp, jump

def translation_c(cleaned):
    d, c, j = parse_c(cleaned)

    result= "111"
    result = result + comp[c]
    result = result + dest[d]
    result = result + jump[j]
    return result

def kind(cleaned):
    if cleaned == "":
        return "skip"
    elif cleaned.startswith("@"):
        return "A"
    elif cleaned.startswith("("):
        return "label"
    else:
        return "C"

symbols = {
    'SP': 0, 'LCL': 1, 'ARG': 2, 'THIS': 3, 'THAT': 4,
    'SCREEN': 16384, 'KBD': 24576,
    'R0': 0, 'R1': 1, 'R2': 2, 'R3': 3, 'R4': 4, 'R5': 5, 'R6': 6, 'R7': 7,
    'R8': 8, 'R9': 9, 'R10': 10, 'R11': 11, 'R12': 12, 'R13': 13, 'R14': 14, 'R15': 15
}
next_address = 16


def first_pass(filename):
    counter = 0
    with open(filename) as f:
        for raw in f:
            cleaned = clean(raw)
            k = kind(cleaned)
            if k == "label":
                name = cleaned[1:-1]
                symbols[name] = counter
            elif k == "A" or k == "C":
                counter = counter + 1


def translation_a(cleaned):
    global next_address
    name = cleaned[1:]

    if name.isdigit():
        value = int(name)
    else:
        if name not in symbols:
            symbols[name] = next_address
            next_address = next_address + 1
        value = symbols[name]

    result = bin(value)[2:]
    result = result.zfill(16)
    return result
    
first_pass("Pong.asm")

with open("Pong.asm") as f, open("Pong.hack", "w") as out:
    for raw in f:
        cleaned = clean(raw)
        k = kind(cleaned)
        if k == "A":
            out.write(translation_a(cleaned) + "\n")
        elif k == "C":
            out.write(translation_c(cleaned) + "\n")