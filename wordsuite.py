import json
import os
import random


file_dir = os.path.dirname(os.path.abspath(__file__))
wordsuite_json = os.path.join(file_dir, "wordsuite.json")

def main():
    intro()
    while True:
        try:
            action = int(input("Choose from 1-7: "))
        except ValueError:
            print("Error! Invalid input. Please try again.")
        else:
            wordsuite = load_wordsuite()
            if action == 1:
                add_word(wordsuite)
                save_wordsuite(wordsuite)
            elif action == 2:
                view_wordsuite(wordsuite)
                remove_word(wordsuite)
                save_wordsuite(wordsuite)
            elif action == 3:
                view_wordsuite(wordsuite)
                update_word(wordsuite)
                save_wordsuite(wordsuite)
            elif action == 4:
                search_word(wordsuite)
            elif action == 5:
                view_wordsuite(wordsuite)
            elif action == 6:
                quiz(wordsuite)
            elif action == 7:
                break
            else:
                print("Error! Invalid input. Please try again.")
                

def intro():
    print("=== WordSuite ===")
    print("1. add word")
    print("2. remove word")
    print("3. update word")
    print("4. search word")
    print("5. view wordsuite")
    print("6. quiz mode")
    print("7. exit")


def load_wordsuite():
    if not os.path.exists(wordsuite_json):
        return []
    try:
        with open(wordsuite_json, "r") as file:
            return json.load(file)
    except:
        return []


def add_word(wordsuite):
    word = input("Enter word: ").strip().lower()
    meaning = input("Enter meaning: ").strip().lower()
    if not word or not meaning:
        print("Error! You must input a word and its meaning. Please try again.")
        return
    wordsuite.append({"word": word, "meaning": meaning})
    print(f"Added {word} to the suite.")


def remove_word(wordsuite):
    word = input("Enter word to remove: ").strip().lower()
    if not word:
        print("Error! Empty word. Please try again.")
        return
    index = 0
    for row in wordsuite:
        if row["word"] == word:
            removed = wordsuite.pop(index)
            print(f"Removed {removed["word"]}.")
            return
        index += 1
    print(f"Error! {word} not on the suite.")


def update_word(wordsuite):
    update = input("What would you like to update? WORD/MEANING: ").strip().lower()
    if update == "word":
        word = input("Enter word to update: ").strip().lower()
        updated_word = input("Enter updated word: ")
        for row in wordsuite:
            if row["word"] == word:
                row["word"] = updated_word
                return
        print(f"Error! {word} not on the suite.")
        return
    elif update == "meaning":
        word = input("Enter word to update: ").strip().lower()
        updated_meaning = input(f"Enter updated meaning of {word}: ")
        for row in wordsuite:
            if row["word"] == word:
                row["meaning"] = updated_meaning
                return
        print(f"Error! {word} not on the suite.")
        return
    print("Error! Please enter either word or meaning.")
        

def save_wordsuite(wordsuite):
    with open(wordsuite_json, "w") as file:
        json.dump(wordsuite, file, indent=2)


def view_wordsuite(wordsuite):
    sorted_wordsuite = sorted(wordsuite, key=lambda x: x["word"])
    for i, row in enumerate(sorted_wordsuite, start=1):
        print(f'{i}. {row["word"]}: {row["meaning"]}')


def search_word(wordsuite):
    word = input("Enter word to search: ").strip().lower()
    for row in wordsuite:
        if row["word"] == word:
            print("Word found!")
            print(f'{row["word"]}: {row["meaning"]}')
            return
    print(f"Sorry, {word} is not on the suite.")


def quiz(wordsuite):
    question = random.choice(wordsuite)
    print(f'What word means "{question["meaning"]}"?')
    answer = input("Answer: ").strip().lower()
    if answer == question["word"]:
        print("You're correct! How smart!")
        return
    print("You're wrong. Better luck next time!")


if __name__ == "__main__":
    main()