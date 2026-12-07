def minRepeatingSubstring(source : str) -> int:
    length : int = len(source)

    for i in range(1, length):
        repeat_count, remainder = divmod(length, i)

        # Reconstruct the string and check equality
        if source == source[:i] * repeat_count + source[:remainder]:
            return i

    # Else, return the length of the string (as it doesn't repeat)
    return length

def findAllKLength(alphabet : list[str], k : int) -> list[str]:
    options : list[str] = []
    n = len(alphabet)

    findAllKLengthRecursive(options, alphabet, "", n, k)
    return options
    

def findAllKLengthRecursive(list : list[str], alphabet : list[str], prefix : str, n : int, k : int):
    # Base case
    if k == 0:
        list.append(prefix)
        return

    for i in range(n):
        newPrefix = prefix + alphabet[i]
        findAllKLengthRecursive(list, alphabet, newPrefix, n, k - 1)


def minInstructions(barcode : str) -> int:
    instructions : int = len(barcode)
    wild : str = "?"
    alphabet : list[str] = ["r", "o", "y", "g", "b", "v"]

    # If the number of unique colours is 2 or less,
    # and one of them is "?" then instructions is 1 (the single colour or anything)
    uniques = set(barcode)
    if len(uniques) <= 2 and wild in uniques:
        return 1

    # If wild is not present look for the shortest repeating pattern
    if wild not in uniques:
        return minRepeatingSubstring(barcode)

    # If wild is present brute force :)
    insertions = findAllKLength(alphabet, barcode.count(wild))

    for insertion in insertions:
        temp = barcode
        for char in insertion:
            temp = temp.replace(wild, char, 1)
        
        nInst = minRepeatingSubstring(temp)
        if nInst < instructions:
            instructions = nInst

    return instructions

def instructionSummer() -> int:
    barcodes : list[str] = []
    total : int = 0

    with open("2026/Day 4/barcodes.txt") as f:
        barcodes = f.read().splitlines()

    for barcode in barcodes:
        total += minInstructions(barcode)

    return total

if __name__ == "__main__":
    print(instructionSummer())