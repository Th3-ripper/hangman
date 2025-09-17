from sys import exit
import random
from english_words import english_words_set


class Game:
    random_val = {1, 2, 3, 4, 5, 6}
    words_list = tuple(english_words_set)
    max_penality = 12
    penality = 0
    word_to_guess = ""
    penality_text = "penality"
    dash = []
    guessed = ""

    def __init__(self, max_penality=None):
        self.max_penality = max_penality if max_penality is not None else self.max_penality
        self.word_to_guess = self.get_random_word()
        self.dash = ["_"] * len(self.word_to_guess)
        self.guessed = ""

    def loose(self, penality: int) -> None:
        if penality >= self.max_penality:
            print("======== You lose! ========")
            print(f"The word to guess was: '{self.word_to_guess}'")
            exit()

    def get_random_word(self) -> str:
        return random.choice(self.words_list).upper()

    def void_word_to_guess(self) -> None:
       
        if len(self.guessed) == 1 and self.guessed in self.word_to_guess:
            for i, c in enumerate(self.word_to_guess):
                if c == self.guessed:
                    self.dash[i] = c

        line = "".join(self.dash)
        print(f"{line} / {self.penality} {self.penality_text}")

        
        if line == self.word_to_guess:
            print("You found the correct word:", self.word_to_guess, f"- {self.penality} {self.penality_text}")
            exit()

    def compute_penality(self, word: str) -> None:
        self.penality_text = "penality" if self.penality < 1 else "penalities"

        if len(word) > 1 and word != self.word_to_guess:
            self.penality += 5
            print(f"'{word}': incorrect guess")

        elif len(word) == 1 and word not in self.word_to_guess:
            self.penality += 1
            print(f"No '{word}' found")

        elif len(word) == 1 and word in self.word_to_guess:
            print(f"Found one '{word}'")

        elif word == self.word_to_guess:
            print("You found the correct word:", self.word_to_guess, f"- {self.penality} {self.penality_text}")
            exit()

        self.loose(self.penality)

    def game_loop(self):
        while True:
            self.void_word_to_guess()
            self.guessed = input("$> ").upper()

            if self.guessed == "@":
                print("Game aborted.")
                break

            self.compute_penality(self.guessed)


