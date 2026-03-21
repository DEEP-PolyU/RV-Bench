import random
from math import gcd
from itertools import combinations

class Question():

    def initialization(self):
        # Randomly generate the number of elements and their values
        self.length = random.randint(2, 5)  # Length of the array
        self.nums = [random.randint(2, 12) for _ in range(self.length)]  # Array elements (2 to 12)

    def solution(self):
        # Helper function to perform DFS
        def dfs(node, visited):
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    dfs(neighbor, visited)

        # Build a graph using GCD connections
        graph = {i: [] for i in range(len(self.nums))}
        for i, j in combinations(range(len(self.nums)), 2):
            if gcd(self.nums[i], self.nums[j]) > 1:
                graph[i].append(j)
                graph[j].append(i)

        # Check connectivity using DFS
        visited = set()
        dfs(0, visited)
        return len(visited) == len(self.nums)

    def generation(self):
        # Generate the problem statement
        question = (
            f"Given the array {self.nums}, determine if it is possible to traverse all elements "
            f"starting from any number such that each step is between two numbers with a GCD greater than 1. "
            f"Is it possible to traverse all pairs?"
        )
        answer = True if self.solution() else False
        return {"Question": question, "Answer": str(answer)}