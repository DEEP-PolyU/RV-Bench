import random
from math import isqrt
from typing import List, Dict

class Question():

    def initialization(self):
        # Randomize n and construct edges to form a tree
        self.n = random.randint(5, 10)  # Ensure a small number of nodes for simplicity
        self.edges = self.generate_tree(self.n)

    def generate_tree(self, n: int) -> List[List[int]]:
        # Generate a random tree with n nodes
        edges = []
        for i in range(2, n + 1):
            # Connect each node to a random previous node to ensure it's a tree
            edges.append([i, random.randint(1, i - 1)])
        return edges

    def is_prime_sieve(self, mx: int) -> List[bool]:
        # Generate a sieve of Eratosthenes for prime checking
        is_prime = [True] * (mx + 1)
        is_prime[0] = is_prime[1] = False
        for i in range(2, isqrt(mx) + 1):
            if is_prime[i]:
                for j in range(i * i, mx + 1, i):
                    is_prime[j] = False
        return is_prime

    def count_paths(self, n: int, edges: List[List[int]]) -> int:
        # Solution implementation
        is_prime = self.is_prime_sieve(n)
        g = [[] for _ in range(n + 1)]
        for x, y in edges:
            g[x].append(y)
            g[y].append(x)

        node = []
        def dfs(cur, prev):
            node.append(cur)
            for nei in g[cur]:
                if not is_prime[nei] and nei != prev:
                    dfs(nei, cur)

        size = [0] * (n + 1)
        ans = 0
        for i in range(1, n + 1):
            if not is_prime[i]:
                continue
            s = 0
            for j in g[i]:
                if is_prime[j]:
                    continue
                if size[j] == 0:
                    node.clear()
                    dfs(j, -1)
                    for x in node:
                        size[x] = len(node)
                ans += size[j] * s
                s += size[j]
            ans += s
        return ans

    def solution(self):
        return self.count_paths(self.n, self.edges)

    def generation(self):
        # Generate the question
        question = (
            f"Given a tree with {self.n} nodes and the following edges:\n"
            f"{self.edges}\n"
            "Count the number of valid paths such that:\n"
            "1. Each path starts and ends at a non-prime node.\n"
            "2. The path contains at least one prime node."
        )
        # Get the answer
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
