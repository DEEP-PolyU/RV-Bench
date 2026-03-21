import random
import math
from collections import defaultdict
from typing import List, Tuple

class Question():

    def initialization(self):
        # Generate a random array representing the parent-child relationship
        # The first element is always -1 (root), and the rest are random integers from 0 to i-1
        self.n = random.randint(2, 6)  # Number of rooms: 2 to 6
        self.prevRoom = [-1]  # The root node has no parent
        for i in range(1, self.n):
            self.prevRoom.append(random.randint(0, i - 1))  # Each node's parent is a random previous node

    def waysToBuildRooms(self, prevRoom: List[int]) -> int:
        mod = 10**9 + 7
        n = len(prevRoom)

        # Precompute factorials and inverse factorials
        mod_inverses = [1] * (n + 1)
        factorials = [1] * (n + 1)
        inverse_factorials = [1] * (n + 1)

        for x in range(2, n + 1):
            mod_inverses[x] = mod - mod // x * mod_inverses[mod % x] % mod
            factorials[x] = (x * factorials[x - 1]) % mod
            inverse_factorials[x] = (mod_inverses[x] * inverse_factorials[x - 1]) % mod

        # Build the tree
        children = defaultdict(list)
        for i, x in enumerate(prevRoom[1:], 1):
            children[x].append(i)

        # Iterative postorder traversal
        stack = [(0, False)]  # (current node, visited flag)
        result = {}  # Stores (ways, size) for each node

        while stack:
            curr, visited = stack.pop()
            if visited:
                # Post-order processing
                tot_size = 1
                tot_ways = 1
                for child in children[curr]:
                    ways, size_of = result[child]
                    tot_ways = (tot_ways * ways * inverse_factorials[size_of]) % mod
                    tot_size += size_of
                tot_ways = (tot_ways * factorials[tot_size - 1]) % mod
                result[curr] = (tot_ways, tot_size)
            else:
                # Pre-order processing
                stack.append((curr, True))
                for child in reversed(children[curr]):
                    stack.append((child, False))

        return result[0][0]

    def solution(self):
        return self.waysToBuildRooms(self.prevRoom)

    def generation(self):
        question = (
            f"Given an array {self.prevRoom} representing the parent-child relationship of rooms in an ant colony, "
            f"count the number of ways to build all the rooms. "
            f"The first room (room 0) has no parent, and each subsequent room's parent is a previous room. "
            f"Answer the number of ways modulo 10^9 + 7."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
