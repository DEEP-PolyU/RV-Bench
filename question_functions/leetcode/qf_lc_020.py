import random

class Question():

    def initialization(self):
        num_length = random.randint(3, 5)
        self.num = int(''.join(random.choices(['6', '9'], k=num_length)))

    def solution(self):
        num_str = list(str(self.num))
        for i in range(len(num_str)):
            if num_str[i] == '6':
                num_str[i] = '9'
                break
        return int(''.join(num_str))

    def generation(self):

        question = (f"Given the number {self.num}, change at most one digit (6 to 9) to maximize the number. What is the "
                    f"resulting maximum number?")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
