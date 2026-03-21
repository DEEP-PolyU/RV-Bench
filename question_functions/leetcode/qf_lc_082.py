import random

class Question():

    def initialization(self):
        # Randomly generate the number of vertices in the polygon (n) within the specified range
        self.n = random.randint(3, 7)

    def solution(self):
        # Calculate the total collisions using the given formula
        mod = 10 ** 9 + 7
        collisions = (pow(2, self.n, mod) - 2) % mod
        return collisions

    def generation(self):
        # Generate question and solution
        question = (
            f"There are {self.n} monkeys sitting on the vertices of a regular polygon with {self.n} sides. "
            f"Each monkey randomly chooses a direction (clockwise or counterclockwise) to jump to an adjacent vertex. "
            f"If two monkeys collide on the same vertex, it counts as a collision. Calculate the total number of possible collisions, "
            f"modulo $10^9 + 7$."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data["Question"])
    print(question_data["Answer"])