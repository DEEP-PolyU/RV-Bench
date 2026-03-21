import random
import math

class Question():

    def initialization(self):
        # Generate a random number of circles (1 to 3) with random centers and radii
        self.num_circles = random.randint(1, 3)  # Number of circles: 1 to 3
        self.circles = []
        for _ in range(self.num_circles):
            x = random.randint(-10, 10)  # x-coordinate: -10 to 10
            y = random.randint(-10, 10)  # y-coordinate: -10 to 10
            r = random.randint(1, 10)    # Radius: 1 to 10
            self.circles.append([x, y, r])

    def countLatticePoints(self, circles):
        intervals = [[] for _ in range(201)]  # x ranges from -100 to 100
        for x, y, r in circles:
            for i in range(-r, r + 1):
                d = math.floor(math.sqrt(r**2 - i**2))
                # Add [start, 0] and [end, 1] to the list of intervals
                intervals[x + i + 100].append([y - d, 0])  # Shift x by 100 to handle negative indices
                intervals[x + i + 100].append([y + d, 1])
        res = 0

        for l in intervals:
            if l:
                l.sort()
                # Count of open intervals
                count = 0
                for i, ind in l:
                    if count == 0:
                        s = i
                    if ind == 0:
                        count += 1
                    else:
                        count -= 1
                        if count == 0:
                            res += i - s + 1
        return res

    def solution(self):
        return self.countLatticePoints(self.circles)

    def generation(self):
        question = (
            f"Given {self.num_circles} circle(s) with the following properties:\n"
        )
        for i, circle in enumerate(self.circles):
            question += (
                f"- Circle {i + 1}: Center at ({circle[0]}, {circle[1]}), Radius = {circle[2]}\n"
            )
        question += (
            f"Count the number of lattice points (points with integer coordinates) that lie inside or on the boundary of the circle(s)."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
