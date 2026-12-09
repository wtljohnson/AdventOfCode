def inputParser() -> list[list[str]]:
    lines : list[str] = []

    with open("2026/Day 9/circuit.txt") as f:
        lines = f.read().splitlines()

    return [list(line) for line in lines]

def findAllPossibleConnections(i : int, j : int, circuit : list[list[str]]) -> str:
    upConnections : str = ".|F7"
    downConnections : str = ".|LJ"
    leftConnections : str = ".-FL"
    rightConnections : str = ".-7J"

    possibleConnections = ""

    # Up
    if i - 1 >= 0 and circuit[i - 1][j] in upConnections:
        possibleConnections += "U"

    # Down
    if i + 1 < len(circuit[i]) and circuit[i + 1][j] in downConnections:
        possibleConnections += "D"

    # Left
    if j - 1 >= 0 and circuit[i][j - 1] in leftConnections:
        possibleConnections += "L"

    # Right
    if j + 1 < len(circuit[i]) and circuit[i][j + 1] in rightConnections:
        possibleConnections += "R"

    return possibleConnections

def updateCircuit(possibleConnections : str, i : int, j : int, circuit : list[list[str]]) -> None:
    match possibleConnections:
        case "UD":
            circuit[i][j] = "|"
        case "UL":
            circuit[i][j] = "J"
        case "UR":
            circuit[i][j] = "L"
        case "DL":
            circuit[i][j] = "7"
        case "DR":
            circuit[i][j] = "F"
        case "LR":
            circuit[i][j] = "-"
        case _:
            raise Exception(f"Unknown connection type for {possibleConnections}")

def findForcingPairs(possibleConnections : str, i : int, j : int, circuit : list[list[str]]) -> str:
    upForce : str = "|F7"
    downForce : str = "|LJ"
    leftForce : str = "-FL"
    rightForce : str = "-7J"

    # UD
    if ("U" in possibleConnections and "D" in possibleConnections 
        and circuit[i - 1][j] in upForce and circuit[i + 1][j] in downForce):
        return "UD"

    # UL
    if ("U" in possibleConnections and "L" in possibleConnections 
        and circuit[i - 1][j] in upForce and circuit[i][j - 1] in leftForce):
        return "UL"

    # UR
    if ("U" in possibleConnections and "R" in possibleConnections 
        and circuit[i - 1][j] in upForce and circuit[i][j + 1] in rightForce):
        return "UR"

    # DL
    if ("D" in possibleConnections and "L" in possibleConnections 
        and circuit[i + 1][j] in downForce and circuit[i][j - 1] in leftForce):
        return "DL"

    # DR
    if ("D" in possibleConnections and "R" in possibleConnections 
        and circuit[i + 1][j] in downForce and circuit[i][j + 1] in rightForce):
        return "DR"

    # LR
    if ("L" in possibleConnections and "R" in possibleConnections 
        and circuit[i][j - 1] in leftForce and circuit[i][j + 1] in rightForce):
        return "LR"

    return possibleConnections

def circuitDeducer(circuit : list[list[str]]) -> list[list[str]]:
    damagedTrace : str = "."
    circuitHasChanged = True

    while circuitHasChanged:
        circuitHasChanged = False
        # Iterate over every trace
        for i in range(len(circuit)):
            for j in range(len(circuit[i])):
                if circuit[i][j] != damagedTrace:
                    continue

                # Find number of possible connections
                possibleConnections = findAllPossibleConnections(i, j, circuit)

                # Break out early if there are exactly two possible connections
                if len(possibleConnections) == 2:
                    updateCircuit(possibleConnections, i, j, circuit)
                    circuitHasChanged = True
                    continue

                # However, a trace could have 3 or 4 possible connections,
                # but due to already placed or deduced non-damaged traces,
                # it could be forced into an orientation
                possibleConnections = findForcingPairs(possibleConnections, i, j, circuit)

                if len(possibleConnections) != 2:
                    continue

                updateCircuit(possibleConnections, i, j, circuit)
                circuitHasChanged = True

    return circuit

def timeToPrint(circuit : list[list[str]]):
    traceToTime : dict[str, int] = {
        '#' : 0,
        '.' : 0,
        '|' : 2,
        '-' : 3,
        'F' : 5,
        '7' : 7,
        'L' : 11,
        'J' : 13
    }

    timeToPrint : int = 0
    for i in range(len(circuit)):
        for j in range(len(circuit[i])):
            timeToPrint += traceToTime[circuit[i][j]] * (1 + 1 * i + 1000 * j)
    
    return timeToPrint


if __name__ == "__main__":
    circuit = inputParser()
    circuit = circuitDeducer(circuit)

    for row in circuit:
        print("".join(row))

    print(timeToPrint(circuit))