import string

#counts how many times each word appears in a sentence using a dictionary
def count_words(words):
    counts = {}

    #if the word is already in dictionary add, else start it at 1
    for word in words:
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1

    return counts

def main():
    text = input("Enter a sentence: ")

    #C1: list comprehension that treats lowercase = uppercase (same word) and removes punctuation
    words = [word.lower().strip(string.punctuation) for word in text.split()]

    #list comprehension that keeps only non-blank words, so words that were only punctuation are dropped
    words = [word for word in words if word != ""]

    #C2: empty input or only punctuation leaves no words to count
    if len(words) == 0:
        print("Error, no words given")
        return

    counts = count_words(words)

    #print each word with its count
    for word in counts:
        print(f"{word}: {counts[word]}")

if __name__ == "__main__":
    main()