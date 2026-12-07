def robotReader(program : str):
    waypoints : str = "roygbv"
    currentIdx : int = 0
    steps : int = 0

    for node in program:
        # Find node position
        nextNode = waypoints.find(node)

        # Wrap around if idx is behind us
        if nextNode > currentIdx:
            steps += (nextNode - currentIdx)
        elif nextNode <= currentIdx:
            steps += len(waypoints) - (currentIdx - nextNode)

        # Set current index to new position
        currentIdx = nextNode

    print(steps)


import collections
def rearranger() -> str:
    # This uses the pattern that you want to rearrange roygbv into rvbgyo for maximum steps
    # So just list the numbers of each, then recreate the program in that order
    program : str = ""
    freq : dict[str, int] = {}
    longest : str = ""

    with open("2026/Day 2/robot.txt") as f:
        program = f.read()

    freq = collections.Counter(program)

    longest += "r" * freq["r"]
    longest += "v" * freq["v"]
    longest += "b" * freq["b"]
    longest += "g" * freq["g"]
    longest += "y" * freq["y"]
    longest += "o" * freq["o"]
    return longest


if __name__ == "__main__":
    long = rearranger()
    robotReader(long)