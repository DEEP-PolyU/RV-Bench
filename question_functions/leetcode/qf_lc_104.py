import random
from itertools import combinations
from typing import List, Tuple

class Question():

    def initialization(self):
        self.grid_size = random.randint(10, 20)

        x1, y1 = random.randint(0, self.grid_size - 1), random.randint(0, self.grid_size - 1)
        x2, y2 = random.randint(x1 + 1, self.grid_size), random.randint(y1 + 1, self.grid_size)

        rectangle_corners = [(x1, y1), (x1, y2), (x2, y1), (x2, y2)]

        total_points = random.randint(4, 6)

        additional_points = [
            (random.randint(0, self.grid_size), random.randint(0, self.grid_size))
            for _ in range(total_points - 4)
        ]

        additional_points = [
            point for point in additional_points if point not in rectangle_corners
        ]

        self.points = rectangle_corners + additional_points[:total_points - 4]

    def is_rectangle(self, nums: Tuple[Tuple[int, int], ...]) -> bool:
        nums = sorted(nums)
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = nums

        return (x1, y1) != (x2, y2) and (x3, y3) != (x4, y4) and x1 == x2 and x3 == x4 and y1 == y3 and y2 == y4

    def find_area(self, nums: Tuple[Tuple[int, int], ...]) -> int:
        if not self.is_rectangle(nums):
            return -1

        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = sorted(nums)

        for point in self.points:
            if point in nums:
                continue
            px, py = point
            if x1 < px < x3 and y1 < py < y2:
                return -1

        width = abs(x3 - x1)
        height = abs(y2 - y1)
        return width * height

    def solution(self):
        max_area = -1
        for nums in combinations(self.points, 4):
            area = self.find_area(nums)
            max_area = max(max_area, area)
        return max_area

    def generation(self):
        self.initialization()
        question = f"Given the points: {self.points}, find the maximum area of a rectangle that can be formed such that no points lie strictly inside the rectangle."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
