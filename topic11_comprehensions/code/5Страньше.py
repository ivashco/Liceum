words = input().split()
curious = [word for word in words if len(set(word.lower())) < len(word)]
print('-'.join(curious))