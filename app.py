#from flask import Flask, render_template
import os
import random

#app = Flask(__name__)

proverb_quotes = [
    " A bad penny always turns up ",
    " A barking dog never bites ",
    " A bird in the hand is worth two in the bush ",
    " A cat may look at a king ",
    " A chain is only as strong as its weakest link ",
    " A change is as good as a rest ",
    " A dog is a man’s best friend ",
    " A drowning man will clutch at a straw ",
    " A fish always rots from the head down ",
    " A fool and his money are soon parted ",
    " A friend in need is a friend indeed ",
    " A golden key can open any door ",
    " A good beginning makes a good ending ",
    " A good man is hard to find ",
    " A house divided against itself cannot stand ",
]

def main():
    proverb = random.choice(proverb_quotes)
    print(proverb)

if __name__ == "__main__":
    main()