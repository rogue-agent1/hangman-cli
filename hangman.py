import argparse, random

WORDS = "python algorithm binary compile debug execute function iterate lambda object pattern recursion structure variable abstract boolean".split()
STAGES = [
    "  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]

def main():
    p = argparse.ArgumentParser(description="Hangman game")
    p.add_argument("--word")
    p.add_argument("--seed", type=int)
    args = p.parse_args()
    if args.seed: random.seed(args.seed)
    word = (args.word or random.choice(WORDS)).lower()
    guessed, wrong = set(), 0
    while wrong < 6:
        display = " ".join(c if c in guessed else "_" for c in word)
        print(f"\n{STAGES[wrong]}\n\n  {display}\n")
        if all(c in guessed for c in word):
            print(f"You win! The word was: {word}"); return
        try:
            g = input("Guess: ").lower().strip()
        except EOFError: break
        if len(g) != 1 or not g.isalpha(): continue
        if g in guessed: print("Already guessed!"); continue
        guessed.add(g)
        if g not in word: wrong += 1; print(f"Wrong! ({6-wrong} left)")
    print(f"{STAGES[6]}\nYou lose! The word was: {word}")

if __name__ == "__main__":
    main()
