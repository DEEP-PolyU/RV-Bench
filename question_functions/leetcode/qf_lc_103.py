import random

class Question():

    def initialization(self):
        n = random.randint(2, 5)
        self.A = sorted(random.sample(range(5, 11), n))
        self.t = random.randint(max(self.A), 10)

    def solution(self):
        class KeyDefaultDict(dict):
            def __missing__(self, key):
                return key

        g = KeyDefaultDict()

        def find(x):
            if x != g[x]:
                g[x] = find(g[x])
            return g[x]

        def connect(x, y):
            g[find(g[y])] = find(g[x])

        # Connect nodes based on LCM constraints
        [connect(a, b) for a in self.A for b in range(a, self.t + 1, a)]
        # Count connected components
        components = sum(v == g[v] for v in self.A)
        return components

    def generation(self):
        question = (
            f"Given an array of positive integers A = {self.A} and a threshold t = {self.t}, "
            f"find the number of connected components in the graph where there is an edge "
            f"between two nodes a and b if and only if the least common multiple (LCM) of a and b "
            f"is less than or equal to t."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data["Question"])
    print(question_data["Answer"])