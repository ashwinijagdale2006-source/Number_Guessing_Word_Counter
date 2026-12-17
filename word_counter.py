
from collections import Counter
import string

def word_counter():

    print("\n===== WORD COUNTER =====")

    file_name = input("Enter text file name: ")

    try:
        with open(file_name, "r", encoding="utf-8") as file:
            text = file.read()

        # Remove punctuation and convert to lowercase
        text = text.lower()
        text = text.translate(str.maketrans("", "", string.punctuation))

        words = text.split()

        total_words = len(words)
        word_count = Counter(words)

        print("\nTotal Words:", total_words)

        print("\n===== TOP 10 MOST COMMON WORDS =====")

        for word, count in word_count.most_common(10):
            print(word, ":", count)

    except FileNotFoundError:
        print("Error: File not found!")

    except Exception as e:
        print("An error occurred:", e)


if __name__ == "__main__":
    word_counter()
