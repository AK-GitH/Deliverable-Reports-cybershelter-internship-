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

    #split the sentence into words on spaces
    words = []
    for word in text.split():

        #C1: treat lowercase = uppercase (same word) and remove punctuation
        word = word.lower().strip(string.punctuation)

        if word != "":
            words.append(word)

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