def treeSquarer() -> int: # O(N^4) :)
    squares : int = 0
    trees : list[str] = []
    tree : str = "#"

    with open("2026/Day 3/trees.txt") as f:
        trees = f.read().splitlines()


    # for r in trees:
    #     print(r)
    # print()
    
    # Ignore last row
    for row_idx, row in enumerate(trees[:-1]):
        for col_idx, square in enumerate(row):
            if square != tree:
                continue

            # print(f"{row},{row_idx},{col_idx}")
            # Now iterate over every square again :)
            for row_idx2, row2 in enumerate(trees):
                for col_idx2, square2 in enumerate(row2):
                    if square2 != tree:
                        continue

                    # Ignore anything that isn't with [0°,90°)
                    if row_idx2 < row_idx or col_idx2 <= col_idx:
                        continue

                    # Calculate vector
                    right = col_idx2 - col_idx
                    down = row_idx2 - row_idx
                    # print(f"  {row2},{row_idx2},{col_idx2},R:{right},D:{down}")
                    # See if BR exists
                    if row_idx2 + right > len(trees) - 1 or col_idx2 - down < 0:
                        continue

                    if trees[row_idx2 + right][col_idx2 - down] != tree:
                        continue

                    # See if BL exists
                    if row_idx + right > len(trees) - 1 or col_idx - down < 0:
                        continue

                    if trees[row_idx + right][col_idx - down] != tree:
                        continue

                    squares += 1

    return squares

if __name__ == "__main__":
    print(treeSquarer())