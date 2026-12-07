def treeSquarer() -> int:
    trees : list[str] = []
    squares : int = 0
    tree : str = "#"

    # Get data into a good format
    with open("2026/Day 3/trees.txt") as f:
        trees = f.read().splitlines()

    # Iterate over all squares
    # Impossible for a square to start in the bottom row
    for row_idx, row in enumerate(trees[:-1]):
        for tl_idx, square in enumerate(row):
            if square != tree:
                continue
            
            # Can't be the top-left if at the end of the row
            if tl_idx == len(row) - 1:
                continue

            # Hunt for another tree in the same row
            for tr_idx, tr_square in enumerate(row[tl_idx + 1:len(row)]):
                if tr_square != tree:
                    continue

                # NB: We are looking for squares not rectangles so we have all info needed
                side_length = tr_idx + 1

                if row_idx + side_length > len(trees) - 1:
                    continue

                if (trees[row_idx + side_length][tl_idx] == tree
                    and trees[row_idx + side_length][tl_idx + tr_idx + 1] == tree):
                    # # TL
                    # print(f"{row},{row_idx},{tl_idx}")
                    # # TR
                    # print(f"{row},{row_idx},{tl_idx + tr_idx + 1}")
                    # # BL
                    # print(f"{trees[row_idx + side_length]},{row_idx + side_length},{tl_idx}")
                    # # BR
                    # print(f"{trees[row_idx + side_length]},{row_idx + side_length},{tl_idx + tr_idx + 1}")
                    # print()
                    squares += 1

                # If you want rectangles
                # # Hunt for another tree in the same column as the top-left tree
                # for bl_idx, bl_square in enumerate([r[tl_idx] for r in trees[row_idx+1:]]):
                #     if bl_square != tree:
                #         continue

                #     # Now check if the matching bottom-right square is also a tree
                #     if trees[row_idx + bl_idx + 1][tl_idx + tr_idx + 1] == tree:
                #         # TL
                #         print(f"{row},{tl_idx}")
                #         # TR
                #         print(f"{row},{tl_idx + tr_idx + 1}")
                #         # BL
                #         print(f"{trees[row_idx + bl_idx + 1]},{tl_idx}")
                #         # BR
                #         print(f"{trees[row_idx + bl_idx + 1]},{tl_idx + tr_idx + 1}")
                #         print()
                #         squares += 1
    return squares



if __name__ == "__main__":
    print(treeSquarer())