substr = input()
newstr = input()
text = input()
while text != '':
    text = text.replace(substr, newstr)
    print(text)
    text = input()
