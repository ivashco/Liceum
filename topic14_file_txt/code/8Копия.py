with (
    open('data.bin', 'rb') as in_f,
    open('part.dat', 'wb') as out_f
):
    out_f.write(in_f.read()[:100])
     