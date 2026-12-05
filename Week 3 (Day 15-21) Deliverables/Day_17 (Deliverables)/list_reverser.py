#reverses a list without using the built-in reverse()
def reverse_list(items):
    reversed_items = []

    #start at the last index and move backwards to index 0, copying each item
    i = len(items) - 1
    while i >= 0:
        reversed_items.append(items[i])
        i = i - 1

    return reversed_items


def main():
    text = input("Enter items separated by commas: ")

    #split the input on commas and remove spaces around each item
    items = []
    for item in text.split(","):
        item = item.strip()

        #C1: skip blank items like "a,,b" or "a,b,"
        if item != "":
            items.append(item)

    #C2: no input leaves the list empty, so nothing to reverse
    if len(items) == 0:
        print("Error, no items given")
        return

    print(f"Original: {items}")
    print(f"Reversed: {reverse_list(items)}")


if __name__ == "__main__":
    main()