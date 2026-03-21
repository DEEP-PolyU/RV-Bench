import random
import math

class Question():

    def initialization(self):
        # Generate a random integer n within a reasonable range
        self.n = random.randint(5, 20)  # Range: 5 to 20

    def countTriples(self, n):
        res = 0
        for i in range(1, n):
            for j in range(i + 1, n):
                s = math.sqrt(i * i + j * j)
                if int(s) == s and s <= n:
                    res += 2
        return res

    def solution(self):
        return self.countTriples(self.n)

    def generation(self):
        question = (
            f"Given an integer n = {self.n}, count the number of square sum triples (a, b, c) such that a² + b² = c², "
            f"where a, b, and c are integers between 1 and {self.n}. "
            f"Answer the total number of such triples."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data["Question"])
    print(question_data["Answer"])