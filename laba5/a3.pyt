text = input('введите текст: ')
words = text.split()
for word in words:
    if len(word) > 2:
        word = word.upper()
        print(word[0], end='')