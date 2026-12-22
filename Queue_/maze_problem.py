from collections import deque
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]  # DIRections: aşağı, yukarı, sağ, sol

maze = ["S.#..",
        ".##.#",
        "..E#.",
        ".#...",
        "...#."]

def inside(r, c):  # kare labirentin içinde mi?
    return 0 <= r < len(maze) and 0 <= c < len(maze[0])

def bfs(maze, start, end):
    queue = deque([(start, 0)])
    seen = {start} # seen bir set, dict değil
    while queue:
        (r,c), dist = queue.popleft()
        if (r,c) == end:
            return dist
        for (dr, dc) in DIRS:
            nr, nc = r + dr, c + dc
            if inside(nr, nc) and maze[nr][nc] != "#" and (nr, nc) not in seen:
                queue.append(((nr, nc), dist + 1)) # dist + 1 çünkü adım sayıyoruz
                seen.add((nr, nc))
print(bfs(maze, (0,0), (2,2)))