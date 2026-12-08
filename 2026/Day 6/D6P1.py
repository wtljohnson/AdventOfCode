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

            if node not in adjList:
                adjList[node] = []
            adjList[node].append(vertex)

    return adjList

def removeEdges(adjList : dict[str, list[str]]):
    removedVertices : list[str] = []
    newAdjList : dict[str, list[str]] = {}

    while len(adjList) > 1:
        removedVertices = []
        newAdjList = {}
        for vertex, edges in adjList.items():
            # If the edges a vertex is connected to is less than 4,
            # it must be on the edge or a corner, therefore it is not the centre,
            # and can be removed.
            if len(edges) < 4:
                removedVertices.append(vertex)
        
        # Update the adjacency list by pruning all the removed vertices
        for vertex, edges in adjList.items():
            if vertex in removedVertices:
                continue

            for removedVertex in removedVertices:
                if removedVertex not in edges:
                    continue
                edges.remove(removedVertex)

            newAdjList[vertex] = edges
        adjList = newAdjList

    # We are now left with a single vertex
    print(adjList)


if __name__ == "__main__":
    removeEdges(inputToAdjacencyList())