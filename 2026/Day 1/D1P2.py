def readfile() -> None:
    lines : list[str] = [] 
    freq : dict[str, int] = {}
    topThree : list[str]
    result : int = 1

    with open("2026/Day 1/i.txt") as f:
        lines = f.read().splitlines()

    for item in lines:
        freq[item] = freq.get(item, 0) + 1

    freq = dict(sorted(freq.items(), key=lambda item: item[1]))

    topThree = list(freq.keys())[:3] # Legit the only thing to change :)
    for val in topThree:
        result *= int(val)

    print(result)


if __name__ == "__main__":
    readfile()