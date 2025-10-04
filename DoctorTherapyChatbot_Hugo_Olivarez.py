"""
File: DoctorTherapyChatbot_StartingCode.py

Conducts an interactive session of nondirective psychotherapy.
"""

import random

from seaborn.utils import to_utf8

hedges = ("Please tell me more.",
          "Many of my patients tell me the same thing.",
          "Please continue.",
          "Can you elaborate on that a bit more?",
          "Hmmm break that down a bit more for me.")

qualifiers = ("Why do you say that ",
              "You seem to think that ",
              "Can you explain why ",
              "Is there a reason that ",
              "Is it good or bad that ")

replacements = {"i":"you", "me":"you", "my":"your",
                "we":"you", "us":"you", "mine":"yours",
                "am":"are", "you":"i", "are":"am"}

def reply(sentence):
    """Implements two different reply strategies."""
    probability = random.randint(1, 4)
    if probability == 1:
        # Just hedge: choice() is a function that randomly picks one of the elements from a list or tuple.
        answer = random.choice(hedges)
    else:
        # Transform the current input
        answer = random.choice(qualifiers) + changePerson(sentence)
    return answer

def changePerson(sentence):
    """Replaces first person pronouns with second person pronouns."""
    words = sentence.split()
    replyWords = []
    #Set starting position for universal use
    position = 0
    for word in words:
        #If-then statement replacing "are" after "you" with "am"
        if word == "are" and words[position -1] != "you":
            replyWords.append(word)
        else:
            replyWords.append(replacements.get(word, word))
        #Advance on position to replace
        position = position + 1
    return " ".join(replyWords)


def main():
    """Handles the interaction between patient and doctor."""
    print("Good morning, I hope you are well today.")
    print("What can I do for you?")
    while True:
        sentence = input("\n>> ")
        sentence = sentence.lower()
        if sentence.upper() == "QUIT":
            print("Have a nice day!")
            break
        print(reply(sentence))

main()