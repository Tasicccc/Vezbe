def dek_bin(broj):
    rezultat = ""
    while broj > 0:
        ostatak = broj % 2
        rezultat += str(ostatak)
        broj //= 2
    return rezultat[::-1]