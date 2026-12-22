from collections import deque

maze = ["S.#..",
        ".##.#",
        "...#.",
        ".#...",
        "...#E"]
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]  # aşağı, yukarı, sağ, sol

def inside(r, c):  # kare labirentin içinde mi?
    return 0 <= r < len(maze) and 0 <= c < len(maze[0])

def bfs(maze, start, end):
    queue = deque([(start, 0)])   # (kare, uzaklık)
    seen = {start}                # daha önce sıraya girenler
    while queue:
        print(list(queue))        # sıranın o anki hali
        (r, c), dist = queue.popleft()   # öndekini al
        if (r, c) == end:
            return dist
        for dr, dc in DIRS:       # 4 komşuya bak
            nr, nc = r + dr, c + dc
            if inside(nr, nc) and maze[nr][nc] != "#" and (nr, nc) not in seen:
                seen.add((nr, nc))
                queue.append(((nr, nc), dist + 1))   # arkaya ekle

print(bfs(maze, (0, 0), (1, 2)))