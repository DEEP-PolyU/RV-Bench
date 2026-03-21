import random
from typing import List
import functools


class Question():

    def initialization(self):
        # Initialize the grid size and jumps within a reasonable range
        self.grid_size = random.randint(3, 5)  # Grid size between 3x3 and 5x5
        self.catJump = random.randint(1, 2)  # Cat's jump between 1 and 2
        self.mouseJump = random.randint(1, 2)  # Mouse's jump between 1 and 2

        # Generate a random grid with walls ('#'), mouse ('M'), cat ('C'), and food ('F')
        self.grid = self.generate_grid()

    def generate_grid(self):
        # Generate a random grid with walls, mouse, cat, and food
        grid = [['.' for _ in range(self.grid_size)] for _ in range(self.grid_size)]

        # Place walls randomly
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if random.random() < 0.2:  # 20% chance of a wall
                    grid[i][j] = '#'

        # Place mouse, cat, and food
        positions = random.sample(
            [(i, j) for i in range(self.grid_size) for j in range(self.grid_size) if grid[i][j] == '.'],
            3
        )
        grid[positions[0][0]][positions[0][1]] = 'M'  # Mouse
        grid[positions[1][0]][positions[1][1]] = 'C'  # Cat
        grid[positions[2][0]][positions[2][1]] = 'F'  # Food

        return [''.join(row) for row in grid]

    def canMouseWin(self, grid: List[str], catJump: int, mouseJump: int) -> bool:
        dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        m, n = len(grid), len(grid[0])
        mouse_pos = cat_pos = None
        available = 0  # available steps for mouse and cat

        # Search the start pos of mouse and cat
        for i in range(m):
            for j in range(n):
                if grid[i][j] != '#':
                    available += 1
                if grid[i][j] == 'M':
                    mouse_pos = (i, j)
                elif grid[i][j] == 'C':
                    cat_pos = (i, j)

        @functools.lru_cache(None)
        def dp(turn, mouse_pos, cat_pos):
            if turn == available * 2:
                return False
            if turn % 2 == 0:
                # Mouse's turn
                i, j = mouse_pos
                for di, dj in dirs:
                    for jump in range(mouseJump + 1):
                        new_i, new_j = i + di * jump, j + dj * jump
                        if 0 <= new_i < m and 0 <= new_j < n and grid[new_i][new_j] != '#':
                            if dp(turn + 1, (new_i, new_j), cat_pos) or grid[new_i][new_j] == 'F':
                                return True
                        else:
                            break
                return False
            else:
                # Cat's turn
                i, j = cat_pos
                for di, dj in dirs:
                    for jump in range(catJump + 1):
                        new_i, new_j = i + di * jump, j + dj * jump
                        if 0 <= new_i < m and 0 <= new_j < n and grid[new_i][new_j] != '#':
                            if not dp(turn + 1, mouse_pos, (new_i, new_j)) or (new_i, new_j) == mouse_pos or \
                                    grid[new_i][new_j] == 'F':
                                return False
                        else:
                            break
                return True

        return dp(0, mouse_pos, cat_pos)

    def solution(self):
        # Compute whether the mouse can win using the provided solution code
        return self.canMouseWin(self.grid, self.catJump, self.mouseJump)

    def generation(self):
        self.initialization()
        question = f"In a {self.grid_size}x{self.grid_size} grid, the mouse 'M' starts at one position, the cat 'C' at another, and the food 'F' at a third position. " \
                   f"The mouse can jump up to {self.mouseJump} cells per move, and the cat can jump up to {self.catJump} cells per move. " \
                   f"The grid contains walls ('#') that block movement. The mouse wins if it reaches the food before the cat catches it. " \
                   f"Can the mouse win? Here is the grid:\n\n" + "\n".join(self.grid)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}