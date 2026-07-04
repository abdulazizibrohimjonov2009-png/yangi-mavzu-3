sonlar = [1, 3, 5, 6, 7, 8, 1, 3, 5, 7, 8]
for son in sonlar:
    if son % 2 == 0:
        sonlar.remove(son)
print(sonlar)
sonlar_set = set(sonlar)
print(sonlar_set)
