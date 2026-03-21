import random
from math import factorial
from collections import Counter

class Question():

    def initialization(self):

        words = ["cat", "dog", "bat", "rat", "hat", "mat", "pat", "sat", "fat", "vat"]
        self.sentence = " ".join(random.choices(words, k=random.randint(2, 5)))

    def solution(self):
        res = 1
        for w in self.sentence.split(" "):
            cnt = Counter(w)
            prem = factorial(len(w))
            for rep in cnt.values():
                prem = prem // factorial(rep)
            res = res * prem % 1000000007
        return res

    def generation(self):
        question = (
            f"Given the sentence: '{self.sentence}', count the number of distinct anagrams of the sentence. "
            f"An anagram is a rearrangement of letters to form a new word or phrase. "
            f"Return the result modulo 10^9 + 7."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
