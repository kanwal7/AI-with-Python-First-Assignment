def my_split(sentence, separator):
    items = []
    current = ""
    for char in sentence:
        if char == separator:
            items.append(current)
            current = ""
        else:
            current += char
    items.append(current)  
    return items


def my_join(items, separator):
    result = ""
    for i in range(len(items)):
        result += items[i]
        if i < len(items) - 1:
            result += separator
    return result


def main():
    sentence = input("Please enter sentence:")
    parts = my_split(sentence, " ")
    joined = my_join(parts, ",")
    print(joined)
    for item in parts:
        print(item)


if __name__ == "__main__":
    main()
