import random

class Question():

    def initialization(self):
        # Initialize the number of cars (n) within a reasonable range
        self.n = random.randint(2, 5)  # Number of cars between 2 and 5
        while True:
            # Generate random positions and speeds for the cars
            self.positions = sorted([random.randint(1, 20) for _ in range(self.n)])
            self.speeds = [random.randint(1, 10) for _ in range(self.n)]
            # Ensure at least one pair of cars will collide
            if any(self.speeds[i] > self.speeds[i + 1] for i in range(self.n - 1)):
                break
        # Combine positions and speeds into a list of tuples
        self.cars = list(zip(self.positions, self.speeds))

    def getCollisionTimes(self, A):
        stack = []
        n = len(A)
        res = [-1] * n
        for i in range(n-1, -1, -1):
            p, s = A[i]
            while stack and (s <= A[stack[-1]][1] or (A[stack[-1]][0] - p) / (s - A[stack[-1]][1]) >= res[stack[-1]] > 0):
                stack.pop()
            if stack:
                res[i] = (A[stack[-1]][0] - p) / (s - A[stack[-1]][1])
            stack.append(i)
        return res

    def solution(self):
        return self.getCollisionTimes(self.cars)

    def generation(self):
        self.initialization()
        question = f"There are {self.n} cars traveling in the same direction along a one-lane road. " \
                   f"The positions and speeds of the cars are given as follows: {self.cars}. " \
                   f"Each car will catch up to the next car ahead of it, forming a car fleet. " \
                   f"Answer an array of the time each car will collide with the next car ahead of it, " \
                   f"or -1 if it will never collide."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
