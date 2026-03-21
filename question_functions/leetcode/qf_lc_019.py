import random
from itertools import permutations

class Question():
    def initialization(self):
        candidates = [
            (["SEND", "MORE"], "MONEY"),
            (["EARTH", "WATER"], "WORLD"),
            (["BASE", "BALL"], "GAMES"),
            (["LEAD", "CODE"], "WORK"),
            (["SMART", "LOGIC"], "THINK"),
            (["SIX","SEVEN","SEVEN"], "TWENTY"),
            (["LEET","CODE"], "POINT")
        ]
        self.words, self.result = random.choice(candidates)

    def solution(self):
        def is_solvable(words, result):
            unique_chars = set("".join(words) + result)
            if len(unique_chars) > 10:
                return False

            leading_chars = {word[0] for word in words + [result]}

            for perm in permutations(range(10), len(unique_chars)):
                char_to_digit = dict(zip(unique_chars, perm))
                if any(char_to_digit[char] == 0 for char in leading_chars):
                    continue
                word_sum = sum(int("".join(str(char_to_digit[c]) for c in word)) for word in words)
                result_value = int("".join(str(char_to_digit[c]) for c in result))
                if word_sum == result_value:
                    return True
            return False

        return is_solvable(self.words, self.result)

    def generation(self):
        question = (f"In a verbal arithmetic puzzle, each letter represents a unique digit (0-9). Given the words "
                    f"{self.words} and the result {self.result}, find a mapping of letters to digits such that the sum "
                    f"of the numbers represented by the words equals the number represented by the result. "
                    f"Answer True if the equation is solvable, otherwise answer False.")

        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
