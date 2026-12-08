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

def passFinder(seed : str, start : int, length : int) -> str:
    i = 1
    while len(seed) < start + length:
        seed += seed[i - 1 : 2 * i - 1][::-1]
        i += 1

    return seed[start-1:start+length-1]

if __name__ == "__main__":
    seed, start, length = inputParser()
    print(passFinder(seed, start, length))