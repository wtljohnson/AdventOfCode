def inputParser():
    lines : list[str]
    seed : str
    start : int
    length : int

    with open("2026/Day 8/pass.txt") as f:
        lines = f.read().splitlines()

    for line in lines:
        if "Seed" in line:
            seed = line.split(":")[1].strip()
            continue

        if "start" in line:
            start = int(line.split(":")[1].strip())
            continue

        if "length" in line:
            length = int(line.split(":")[1].strip())
            continue

    return [seed, start, length]

def stepFinder(startingLength : int, targetLength : int) -> int:
    numSteps : int = 0

    # Given the sum of natural numbers is known as n(n + 1)/2
    # Try numbers such that n(n + 1)/2 > targetLength
    for i in range(targetLength):
        # We can integer divide here because one of i, i + 1 will be even.
        # Therefore the product will always be even
        if startingLength + ((i * (i + 1)) // 2) >= targetLength:
            return i
    return -1


if __name__ == "__main__":
    seed, passStart, passLength = inputParser()
    seedLength = len(seed)

    origin = passStart
    while origin > len(seed):
        # Find the number of steps it takes to get to the first character of the password
        numSteps = stepFinder(seedLength, origin)

        # Find the length of the password after n steps
        lengthN = seedLength + (((numSteps) * ((numSteps) + 1)) // 2)

        # Calculate the relative index
        idx = lengthN - origin

        # Therefore, the character came from the mirrored index
        origin = 2 * (numSteps + 1) - 1 - idx

    print(origin)
    