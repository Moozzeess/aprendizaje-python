user_word = input('Introduce una palabra: ').upper()

for letter in user_word:
    if letter == 'A':
        continue
    if letter == 'E':
        continue
    if letter == 'I':
        continue
    if letter == 'O':
        continue
    if letter == 'U':
        continue
    
    print(letter, end=' ')