toys1 = set(input())
toys2 = set(input())
toys3 = set(input())
only_toys1 = toys1 - (toys2 | toys3)
only_toys2 = toys2 - (toys1 | toys3)
only_toys3 = toys3 - (toys1 | toys2)
print(*(only_toys1 | only_toys2 | only_toys3), sep='')

