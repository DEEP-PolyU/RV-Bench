import random

class Question():

    def initialization(self):
        self.a = random.randint(1, 10)
        self.b = random.randint(1, 10)
        self.c = random.randint(1, 10)
        while len(set([self.a, self.b, self.c])) < 3:
            self.b = random.randint(1, 10)
            self.c = random.randint(1, 10)
        self.positions = sorted([self.a, self.b, self.c])

    def solution(self):
        a, b, c = self.positions
        max_moves = c - a - 2
        gaps = [b - a, c - b]
        min_moves = max(min(gaps), 1) if max_moves != 0 else 0
        return [min_moves, max_moves]

    def generation(self):
        question = (
            f"Given three stones at positions {self.positions[0]}, {self.positions[1]}, and {self.positions[2]} on a number line, "
            f"you can move each stone to any unoccupied position on the number line. "
            f"The goal is to make the positions of the stones consecutive. "
            f"Find the minimum and maximum number of moves required to achieve this. "
            f"Answer an integer array answer of length 2 where: answer[0] is the minimum number of moves "
            f"you can play, and answer[1] is the maximum number of moves you can play."
        )
        answer = self.solution()
        return {"Question": question, "Answer": f"[{answer[0]}, {answer[1]}]"}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data["Question"])
    print(question_data["Answer"])