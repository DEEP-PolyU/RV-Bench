import random
from collections import Counter

class Question():

    def initialization(self):
        # Generate a random math expression with numbers and operators
        self.operators = ['+', '*']
        self.numbers = [str(random.randint(1, 9)) for _ in range(random.randint(2, 5))]  # 2 to 5 numbers
        self.expression = self.numbers[0]
        for i in range(1, len(self.numbers)):
            self.expression += random.choice(self.operators) + self.numbers[i]
        # Generate random student answers within a reasonable range
        self.student_answers = [random.randint(1, 100) for _ in range(random.randint(1, 10))]  # 1 to 10 answers

    def scoreOfStudents(self, s, A):
        c = Counter(A)
        n = len(s) // 2 + 1
        res = [[set() for _ in range(n)] for j in range(n)]
        for i in range(n):
            res[i][i].add(int(s[2 * i]))
        for dif in range(1, n):
            for start in range(n - dif):
                end = start + dif
                curset = set()
                for i in range(start * 2 + 1, end * 2, 2):
                    if s[i] == "+":
                        for a in res[start][i // 2]:
                            for b in res[i // 2 + 1][end]:
                                if a + b <= 1000:
                                    curset.add(a + b)
                    else:
                        for a in res[start][i // 2]:
                            for b in res[i // 2 + 1][end]:
                                if a * b <= 1000:
                                    curset.add(a * b)
                res[start][end] = curset
        ans = 0
        crt = eval(s)
        for i in res[0][-1]:
            if i in c:
                if i == crt:
                    ans += 5 * c[i]
                else:
                    ans += 2 * c[i]
        return ans

    def solution(self):
        return self.scoreOfStudents(self.expression, self.student_answers)

    def generation(self):
        question = (
            f"Given the math expression '{self.expression}' and a list of student answers {self.student_answers}, "
            f"calculate the total score of the students. "
            f"Each correct answer scores 5 points, and each incorrect but valid answer scores 2 points. "
            f"Return the total score."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data["Question"])
    print(question_data["Answer"])