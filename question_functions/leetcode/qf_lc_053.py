import random

class Question():

    def initialization(self):
        # Generate a random boolean expression with a reasonable length
        self.expression = self.generate_expression()

    def generate_expression(self):
        variables = ['0', '1']
        operators = ['&', '|']
        length = random.randint(3, 10)
        expression = []
        stack = []
        for i in range(length):
            if i % 2 == 0:
                var = random.choice(variables)
                if random.random() < 0.3:
                    expression.append('(')
                    stack.append('(')
                expression.append(var)
                if stack and random.random() < 0.3:
                    expression.append(')')
                    stack.pop()
            else:
                expression.append(random.choice(operators))
        while stack:
            expression.append(')')
            stack.pop()
        return ''.join(expression)

    def minOperationsToFlip(self, expression):
        stack = [[0, 0, None]]
        for e in expression:
            if e == "(":
                stack.append([0, 0, None])
            elif e in {")", "0", "1"}:
                if e == ")":
                    dp0, dp1, _ = stack.pop()
                else:
                    dp0, dp1 = int(e != "0"), int(e != "1")
                if stack[-1][2] == "&":
                    stack[-1][0] = min(stack[-1][0], dp0)
                    stack[-1][1] = min(stack[-1][1] + dp1, min(stack[-1][1], dp1) + 1)
                elif stack[-1][2] == "|":
                    stack[-1][0] = min(stack[-1][0] + dp0, min(stack[-1][0], dp0) + 1)
                    stack[-1][1] = min(stack[-1][1], dp1)
                else:
                    stack[-1][0], stack[-1][1] = dp0, dp1
                stack[-1][2] = None
            elif e in {"&", "|"}:
                stack[-1][2] = e
        return max(stack[0][0], stack[0][1])

    def solution(self):
        return self.minOperationsToFlip(self.expression)

    def generation(self):
        question = (
            f"Given the boolean expression '{self.expression}', determine the minimum number of operations required to change its final value. "
            f"An operation consists of flipping a bit (0 to 1 or 1 to 0) or changing an operator (AND to OR or OR to AND). "
            f"Answer the minimum number of operations."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data["Question"])
    print(question_data["Answer"])
