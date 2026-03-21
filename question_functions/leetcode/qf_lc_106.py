import random
from collections import deque

class Question():

    def initialization(self):
        self.num_nodes = random.randint(4, 7)

        self.graph = {i: set() for i in range(self.num_nodes)}
        for i in range(self.num_nodes):
            num_edges = random.randint(1, min(3, self.num_nodes - 1))
            edges = random.sample([j for j in range(self.num_nodes) if j != i], num_edges)
            for edge in edges:
                self.graph[i].add(edge)
                self.graph[edge].add(i)

        self.graph = {key: sorted(list(value)) for key, value in self.graph.items()}

        self.mouse_start = random.randint(1, self.num_nodes - 1)
        self.cat_start = random.randint(1, self.num_nodes - 1)
        while self.cat_start == self.mouse_start:
            self.cat_start = random.randint(1, self.num_nodes - 1)

    def solution(self):
        MOUSE = 0
        CAT = 1
        MOUSE_WIN = 1
        CAT_WIN = 2
        DRAW = 0

        n = len(self.graph)
        results = {}

        for i in range(1, n):
            results[0, i, CAT] = results[0, i, MOUSE] = MOUSE_WIN
            results[i, i, CAT] = results[i, i, MOUSE] = CAT_WIN

        degree = {}
        for mouse in range(1, n):
            for cat in range(1, n):
                degree[mouse, cat, MOUSE] = len(self.graph[mouse])
                degree[mouse, cat, CAT] = len(self.graph[cat]) - int(0 in self.graph[cat])

        q = deque([state for state in results.keys()])
        while q:
            mouse, cat, turn = q.popleft()
            cur_result = results[mouse, cat, turn]
            prev_states = []

            if turn == MOUSE:
                prev_states = [(mouse, prev_cat, CAT) for prev_cat in self.graph[cat]]
            else:
                prev_states = [(prev_mouse, cat, MOUSE) for prev_mouse in self.graph[mouse]]

            for prev_state in prev_states:
                if prev_state in results:
                    continue
                prev_mouse, prev_cat, prev_turn = prev_state
                if prev_cat == 0:
                    continue

                degree[prev_state] -= 1
                is_mover_winner = (
                        (cur_result == MOUSE_WIN and prev_turn == MOUSE) or
                        (cur_result == CAT_WIN and prev_turn == CAT)
                )
                if is_mover_winner or degree[prev_state] == 0:
                    results[prev_state] = cur_result
                    q.append(prev_state)

        return results.get((self.mouse_start, self.cat_start, MOUSE), DRAW)

    def generation(self):
        question = (
            f"Given an undirected graph representing a game between a mouse and a cat, "
            f"where the graph is represented as {self.graph}, the mouse starts at node {self.mouse_start}, "
            f"and the cat starts at node {self.cat_start}, determine the result of the game. "
            f"The mouse wins if it can reach node 0 without being caught by the cat, the cat wins if it catches the mouse, "
            f"and the game is a draw otherwise. Answer \"Mouse wins\", \"Cat wins\" or \"Draw\""
        )
        answer = self.solution()
        result_mapping = {1: "Mouse wins", 2: "Cat wins", 0: "Draw"}
        return {"Question": question, "Answer": result_mapping[answer]}