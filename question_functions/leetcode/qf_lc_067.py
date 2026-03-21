import random

class Question():

    def initialization(self):
        # Generate a random number of rows and columns within a reasonable range
        self.num_rows = random.randint(2, 6)  # Number of rows: 2 to 10
        self.num_cols = random.randint(2, 6)  # Number of columns: 2 to 10
        # Generate a random bank (list of binary strings)
        self.bank = []
        for _ in range(self.num_rows):
            row = ''.join(random.choice('01') for _ in range(self.num_cols))
            self.bank.append(row)

    def numberOfBeams(self, bank):
        ans = prev = 0
        for s in bank:
            c = s.count('1')
            if c:
                ans += prev * c
                prev = c
        return ans

    def solution(self):
        return self.numberOfBeams(self.bank)

    def generation(self):
        question = (
            f"Given a bank represented as a list of binary strings, calculate the total number of laser beams between rows. "
            f"Each '1' in a row represents a security device, and a laser beam exists between two devices in different rows if there are no devices in the rows between them. "
            f"The bank is as follows:\n"
        )
        for row in self.bank:
            question += f"- {row}\n"
        question += "Return the total number of laser beams."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
