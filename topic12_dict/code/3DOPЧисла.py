n = int(input())
dict_codes = []
for _ in range(n):
    numb, from_base = input().split()
    codes = {from_base: numb}
    to_bases = [int(b) for b in input().split()]
    if int(from_base) == 10:
        numb = int(numb)
    else:
        numb = int(numb, base=int(from_base))    
    for to_base in to_bases:
        digits = []
        num = numb
        while num != 0:
            num, rem = divmod(num, to_base)
            digits.append(str(rem))
        codes[str(to_base)] = ''.join(reversed(digits))
    dict_codes.append(codes)    
print(dict_codes)
