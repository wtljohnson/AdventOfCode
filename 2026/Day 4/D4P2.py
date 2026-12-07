def instructionFinder(barcode : str) -> int:
    minInstructions : int = 0
    currentSlice : str = ""
    wild : str = "?"

    for i in range(1, len(barcode)):
        # Take what would be the repeating pattern
        currentSlice = barcode[:i]
        chunks = [barcode[j:j+i] for j in range(0, len(barcode), i)]
        patternRepeats = True

        for chunk in chunks:
            chunkMatches = False
            while not chunkMatches and patternRepeats:
                for idx, (char, chunk_char) in enumerate(zip(currentSlice, chunk)):
                    # If equals, great!
                    if chunk_char == wild or char == chunk_char:
                        chunkMatches = (idx == len(chunk) - 1)
                        continue

                    # If the currentSlice contains a wild, then replace it
                    if char == wild:
                        currentSlice = currentSlice[:idx] + chunk_char + currentSlice[idx + 1:]
                        break

                    # Else, pattern does not repeat
                    patternRepeats = False
                    break
            if not patternRepeats:
                break
        if patternRepeats:
            return i

    return minInstructions

def instructionSummer() -> int:
    barcodes : list[str] = []
    total : int = 0

    with open("2026/Day 4/barcodes.txt") as f:
        barcodes = f.read().splitlines()
    barcodes = ["".join(barcodes)]

    for barcode in barcodes:
        total += instructionFinder(barcode)

    return total

import timeit
if __name__ == "__main__":
    #print(timeit.timeit('instructionSummer()',"from __main__ import instructionSummer, instructionFinder", number=10))

    print(instructionSummer())