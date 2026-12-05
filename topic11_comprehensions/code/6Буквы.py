words = input().split()
letters = [ord(s) for word in words for s in word if s.isalpha()]
print(sum(letters))