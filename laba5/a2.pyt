import re
text = input('введите текст: ')

while '(' in text or ')' in text:
    left = text.find('(')
    right = text.find(')')
    if left == -1:
        left = right + 1
    if right == -1:
        right = left 
    text = text.replace(text[left -1:right + 1], '')

sentences = re.split(r'(?<=[.?!]) ', text)
for sentence in sentences:
    print(sentence.strip())