#!/usr/bin/env python3
"""Hangman game with word frequency solver."""
import random
from collections import Counter
WORDS=["python","algorithm","computer","function","variable","database","network","security","abstract","compile"]
def new_game(word=None):
    if word is None: word=random.choice(WORDS)
    return {"word":word,"guessed":set(),"wrong":0,"max_wrong":6}
def guess(game,letter):
    letter=letter.lower();game["guessed"].add(letter)
    if letter not in game["word"]: game["wrong"]+=1
    return letter in game["word"]
def display(game):
    return " ".join(c if c in game["guessed"] else "_" for c in game["word"])
def is_won(game): return all(c in game["guessed"] for c in game["word"])
def is_lost(game): return game["wrong"]>=game["max_wrong"]
def ai_guess(game,wordlist=None):
    if wordlist is None: wordlist=WORDS
    pattern=display(game).replace(" ","")
    possible=[w for w in wordlist if len(w)==len(game["word"]) and all(
        (p=="_" and c not in game["guessed"]) or (p!="_" and p==c) for p,c in zip(pattern,w))]
    if not possible: return "e"
    freq=Counter()
    for w in possible:
        for c in set(w):
            if c not in game["guessed"]: freq[c]+=1
    return freq.most_common(1)[0][0] if freq else "a"
if __name__=="__main__":
    random.seed(42);g=new_game("python")
    while not is_won(g) and not is_lost(g):
        letter=ai_guess(g);guess(g,letter)
    print(f"Word: {g['word']}, Display: {display(g)}, Wrong: {g['wrong']}")
    assert is_won(g);print("Hangman OK")
