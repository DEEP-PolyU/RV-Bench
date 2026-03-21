import random

class Question:

    def initialization(self):
        self.cells = [random.randint(0, 1) for _ in range(8)]
        self.N = random.randint(1, 100)

    def solution(self):
        cells = self.cells[:]
        seen = {str(cells): self.N}
        N = self.N
        while N:
            seen.setdefault(str(cells), N)
            N -= 1
            cells = [0] + [cells[i - 1] ^ cells[i + 1] ^ 1 for i in range(1, 7)] + [0]
            if str(cells) in seen:
                N %= seen[str(cells)] - N
        return cells

    def generation(self):
        cells_str = '[' + ', '.join(map(str, self.cells)) + ']'
        question = f"Given the initial configuration of prison cells: {cells_str}, after {self.N} days, what will the final configuration of the cells be?"
        answer = self.solution()
        answer_str = '[' + ', '.join(map(str, answer)) + ']'
        return {"Question": question, "Answer": answer_str}
