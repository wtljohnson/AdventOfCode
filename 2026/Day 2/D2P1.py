def robotReader():
    program : str = ""
    waypoints : str = "roygbv"
    currentIdx : int = 0
    steps : int = 0

    with open("2026/Day 2/robot.txt") as f:
        program = f.read()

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

if __name__ == "__main__":
    robotReader()