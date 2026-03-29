#!/usr/bin/env python3
"""hangman - Hangman game engine."""
import sys,argparse,json,random
WORDS=["python","algorithm","computer","database","network","security","function","variable","compiler","interface","abstract","protocol","terminal","keyboard","monitor"]
def play_auto(word,strategy="freq"):
    freq="etaoinshrdlcumwfgypbvkjxqz"
    guessed=set();wrong=0;max_wrong=6;state=["_"]*len(word)
    moves=[]
    for letter in freq:
        if wrong>=max_wrong:break
        if "_" not in state:break
        guessed.add(letter)
        if letter in word:
            for i,c in enumerate(word):
                if c==letter:state[i]=letter
            moves.append({"guess":letter,"hit":True,"state":"".join(state)})
        else:
            wrong+=1;moves.append({"guess":letter,"hit":False,"wrong":wrong})
    return {"word":word,"solved":"_" not in state,"wrong_guesses":wrong,"moves":moves}
def main():
    p=argparse.ArgumentParser(description="Hangman")
    p.add_argument("--word",help="Word to guess")
    p.add_argument("--games",type=int,default=1)
    args=p.parse_args()
    results=[]
    for _ in range(args.games):
        word=args.word or random.choice(WORDS)
        results.append(play_auto(word.lower()))
    wins=sum(1 for r in results if r["solved"])
    print(json.dumps({"games":len(results),"wins":wins,"losses":len(results)-wins,"results":results[:5]},indent=2))
if __name__=="__main__":main()
