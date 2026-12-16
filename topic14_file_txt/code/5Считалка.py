with (
    open('poem.txt', "r", encoding="utf-8") as f_in,
    open('counting.txt', "w", encoding="utf-8") as f_out,
):
    i = 1
    for line in f_in:
        print(i, '-', line.strip(), file=f_out)
        i += 1

    
