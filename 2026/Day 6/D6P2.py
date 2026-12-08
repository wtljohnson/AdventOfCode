import math

def inputToAdjacencyList() -> dict[str, list[str]]:
    lines : list[str] = []
    adjList : dict[str, list[str]] = {}

    with open("2026/Day 6/graphs.txt") as f:
        lines = f.read().splitlines()

    for line in lines:
        vertex, nodes = line.split('-')
        nodes = nodes.split(',')

        for node in nodes:
            if vertex not in adjList:
                adjList[vertex] = []
            adjList[vertex].append(node)

            # Graph is undirected, so there are connections both ways
            if node not in adjList:
                adjList[node] = []
            adjList[node].append(vertex)

    return adjList

def findShortestDistance(adjList : dict[str, list[str]], start : str, goal : str) -> int:
    explored : list[str] = []
    queue : list[list[str]] = [[start]]

    if start == goal:
        return 0

    while queue:
        path = queue.pop(0)
        node = path[-1]

        if node not in explored:
            neighbours = adjList[node]

            for neighbour in neighbours:
                # The path up until this point
                new_path = list(path)
                new_path.append(neighbour)

                # For later exploration of the path
                queue.append(new_path)

                if neighbour == goal:
                    # -1 as distance from point to itself is 0, not 1
                    return len(new_path) - 1
            explored.append(node)
    return 0

def findCandidateCoordinates(distances : dict[str, int], coords : dict[str, tuple[int, int]],
                             maxLength : int) -> list[tuple[int, int]]:
    candidateCoords : list[tuple[int, int]] = []

    # Iterate over every possible coordinate
    for x in range(maxLength + 1):
        for y in range(maxLength + 1):
            isCorrect = True
            for point, (sx, sy) in coords.items():
                # Check if coordinates satisfy Manhattan distance
                if abs(x - sx) + abs(y - sy) != distances[point]:
                    isCorrect = False
                    break

            if isCorrect:
                candidateCoords.append((x,y))

    return candidateCoords

def findAllDistances(adjList : dict[str, list[str]], startPoints : list[str], goal : str) -> dict[str, int]:
    distances : dict[str, int] = {}

    for vertex in adjList.keys():
        if vertex not in startPoints:
            continue
        distances[vertex] = findShortestDistance(adjList, vertex, goal)

    return distances

def findAllCandidateCoordinates(adjList : dict[str, list[str]], maxLength : int,
                                knownCoords : dict[str, tuple[int, int]], targetPoint : str = "") -> dict[str, list[tuple[int, int]]]:
    candidateCoordinates : dict[str, list[tuple[int, int]]] = {}
    
    for idx, point in enumerate(adjList.keys()):
        if targetPoint != "" and point != targetPoint:
            continue
        print(f"Finding possible coords {point}, {idx}/{len(adjList)}")
        distances = findAllDistances(adjList, list(coords.keys()), point)
        candidateCoordinates[point] = findCandidateCoordinates(distances, knownCoords, maxLength)

    return candidateCoordinates

if __name__ == "__main__":
    # Given coords
    coords : dict[str, tuple[int, int]] = {
        "1" : (47,30),
        "2" : (29,59),
        "3" : (56,35)
    }

    adjList = inputToAdjacencyList()
    targetPoint = "2026"

    # Side length is sqrt(area), area is number of points
    # Max distance is 2 side lengths
    # Subtract two for overlapped corner and start point
    # This assumes the graph is a square (which it is)
    maxRelativeDistance : int = int(2 * (math.sqrt(len(adjList))) - 2)
    maxLength : int = max([max(x,y) for (x,y) in coords.values()]) + maxRelativeDistance

    candidateCoords = findAllCandidateCoordinates(adjList, maxLength, coords)

    while len(candidateCoords[targetPoint]) > 1:
        # Add to known coords all coords which have a single candidate
        print("\n\nRecalculating known coords\n\n")
        for point, candidates in candidateCoords.items():
            if len(candidates) == 1:
                coords[point] = candidates[0]

        # Recalculate for target point first
        targetCandidates = findAllCandidateCoordinates(adjList, maxLength, coords, targetPoint)

        if len(targetCandidates[targetPoint]) == 1:
            candidateCoords = targetCandidates
            break

        # Else, recalculate all points
        targetCandidates = findAllCandidateCoordinates(adjList, maxLength, coords)

    print(candidateCoords[targetPoint])