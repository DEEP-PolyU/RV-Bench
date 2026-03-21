import random

class Question():

    def initialization(self):
        # Generate random positions for the king, queen, and target on an 8x8 chessboard (1 ≤ a, b, c, d, e, f ≤ 8)
        self.king_x, self.king_y = random.randint(1, 8), random.randint(1, 8)
        self.queen_x, self.queen_y = random.randint(1, 8), random.randint(1, 8)
        self.target_x, self.target_y = random.randint(1, 8), random.randint(1, 8)

    def solution(self):
        # Logic for finding the minimum moves to capture the queen
        def min_moves(a, b, c, d, e, f):
            if a == e:  # Same column
                if c == a and ((b < d and d < f) or (f < d and d < b)):
                    return 2
                return 1
            if b == f:  # Same row
                if b == d and ((a < c and c < e) or (e < c and c < a)):
                    return 2
                return 1
            x = abs(e - c)
            y = abs(f - d)
            if x == y:  # Same diagonal
                u = abs(a - c)
                v = abs(b - d)
                if u == v and u < x:
                    if ((c < a and a < e) or (e < a and a < c)) and ((d < b and b < f) or (f < b and b < d)):
                        return 2
                return 1
            return 2

        return min_moves(
            self.king_x, self.king_y, self.queen_x, self.queen_y, self.target_x, self.target_y
        )

    def generation(self):

        question = (
            f"On an 8x8 chessboard, a king is at position ({self.king_x}, {self.king_y}), "
            f"a queen is at position ({self.queen_x}, {self.queen_y}), and the target position "
            f"to capture the queen is ({self.target_x}, {self.target_y}). "
            f"Find the minimum number of moves the king needs to capture the queen."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}