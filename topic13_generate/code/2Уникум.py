# line = input()
# dict_line = {word: ''.join(set(word)) for word in line.split()}
# print(dict_line)
    print({word: "".join(set(word.lower())) for word in input().split()})