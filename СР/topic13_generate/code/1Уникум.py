line = input()
set_line = { ''.join(set(word)) for word in line.split()}
print(set_line)
