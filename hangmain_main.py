import tkinter as tk
import random
import string

# Predefined word list
WORDS = ["python", "hangman", "developer", "testing", "framework", "quality", "automation"]

 # Create the main application window
class HangmanGame:
    def __init__(self, root):
        self.root = root
        root.title("Hangman Game")
        self.root.config(bg="#f0f8ff")
        root.geometry("400x400")

        # Game state
        self.secret_word = random.choice(WORDS).upper()
        self.guessed_letters = set()
        self.max_attempts = 6
        self.wrong_attempts = 0

        # GUI Elements
        self.word_label = tk.Label(root, text=self.display_word(), font=("Helvetica", 20, "bold"),bg="#f0f8ff", fg="#2e3f8f")
        self.word_label.pack(pady=20)

        self.info_label = tk.Label(root, text=f"Attempts left: {self.max_attempts}", font=("Helvetica", 14),bg="#f0f8ff", fg="#444")
        self.info_label.pack(pady=10)

        self.entry = tk.Entry(root, font=("Helvetica", 16))
        self.entry.pack(pady=10)

        self.guess_button = tk.Button(root, text="Guess", command=self.guess, font=("Helvetica", 14,"bold"), bg="#4caf50", fg="white",width=10)
        self.guess_button.pack(pady=5)

        self.result_label = tk.Label(root, text="", font=("Helvetica", 14),bg="#f0f8ff", fg="#d9534f")
        self.result_label.pack(pady=10)

    def display_word(self):
        "Show underscores for unguessed letters"
        return " ".join([letter if letter in self.guessed_letters else "_" for letter in self.secret_word])

    def guess(self):
        "Handle a guessed letter"
        letter = self.entry.get().upper().strip()
        self.entry.delete(0, tk.END)

        if len(letter) != 1 or letter not in string.ascii_uppercase:
            self.result_label.config(text="Enter a single valid letter.")
            return

        if letter in self.guessed_letters:
            self.result_label.config(text=f"You already guessed '{letter}'.")
            return

        self.guessed_letters.add(letter)

        if letter in self.secret_word:
            self.result_label.config(text=f"Good guess! '{letter}' is in the word.")
        else:
            self.wrong_attempts += 1
            self.result_label.config(text=f"Wrong guess! '{letter}' is not in the word.")

        # Update display
        self.word_label.config(text=self.display_word())
        self.info_label.config(text=f"Attempts left: {self.max_attempts - self.wrong_attempts}")

        # Check win/lose
        if all(l in self.guessed_letters for l in self.secret_word):
            self.result_label.config(text="Congratulations! You won!")
            self.guess_button.config(state="disabled")
        elif self.wrong_attempts >= self.max_attempts:
            self.result_label.config(text=f"Game Over! The word was {self.secret_word}")
            self.guess_button.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()
