with open("Day 3 Puzzle Input.txt") as f:
    # no rotated squares
    total = 0
    arr = [list(line) for line in f.read().splitlines()]
    for i in range(len(arr)):
        positions = [c for c, cell in enumerate(arr[i]) if cell == "#"]
        if len(positions) < 2:
            continue
        for j in range(len(positions) - 1):
            pos = positions[j]
            for y in range(1, len(positions) - j):
                next_pos = positions[j + y]
                diff = next_pos - pos
                down = i + diff
                if down > len(arr) - 1:
                    continue
                if arr[down][next_pos] == "#" and arr[down][pos] == "#":
                    total += 1
                else:
                    continue
    print(total)

    count = 0
    position_tree = [(r, c) for r, row in enumerate(arr) for c, cell in enumerate(row) if cell == "#"]
    for a in range(len(position_tree)):
        for b in range(a + 1, len(position_tree)):
            ref = [position_tree[b][0], position_tree[b][1]]
            res = [-1 * position_tree[a][0], -1 * position_tree[a][1]]
            vector = [sum(list(zip(ref, res))[0]), sum(list(zip(ref, res))[1])]
            br = (position_tree[b][0] - vector[1], position_tree[b][1] + vector[0]) # vector relative to top-right
            # corner for the bottom-right is (-y, x)
            bl = (br[0] - vector[0], br[1] - vector[1]) # vector relative to the bottom-right corner for the bottom-
            # left corner is (-x, -y)
            if bl in position_tree and br in position_tree:
                count += 1
    print(count // 2) # the code 'rotates' the square clockwise so candidate tilted squares to the right are counted
    # twice by previous candidate points so need to divide by two

