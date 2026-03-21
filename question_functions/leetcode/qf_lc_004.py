import random

class Question():

    def initialization(self):
        self.rows = random.randint(1, 5)
        self.cols = random.randint(1, 5)
        self.rCenter = random.randint(0, self.rows - 1)
        self.cCenter = random.randint(0, self.cols - 1)

    def solution(self):
        distance_dict = {}
        for r in range(self.rows):
            for c in range(self.cols):
                distance = abs(r - self.rCenter) + abs(c - self.cCenter)
                if distance in distance_dict:
                    distance_dict[distance].append([r, c])
                else:
                    distance_dict[distance] = [[r, c]]

        sorted_keys = sorted(distance_dict.keys())
        sorted_dict = {x: distance_dict[x] for x in sorted_keys}

        ans = []
        for value in sorted_dict.values():
            ans.extend(value)
        return ans

    def generation(self):
        question = (f"Given a matrix with {self.rows} rows and {self.cols} columns, and a center cell at ({self.rCenter}"
                    f", {self.cCenter}), return all cells of the matrix in the order of their distance from the center "
                    f"cell. The distance between two cells (r1, c1) and (r2, c2) is |r1 - r2| + |c1 - c2|.")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data["Question"])
    print(question_data["Answer"])