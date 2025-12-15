# this script converts letters into binary

ascii_dict = {chr(i): i for i in range(128)}

while True:
    word = input()
    if word == "break":
        break
    else:
        final = ""
        word.split()
        for letter in word:
            binary = list(bin(ascii_dict[letter]))
            binary.pop(1)
            for number in binary:
                final += number
        print(final)
