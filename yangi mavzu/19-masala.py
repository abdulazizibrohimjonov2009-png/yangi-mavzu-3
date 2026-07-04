marvel = {
    "Ali", "Vali", "Hasan",
    "Aziz", "Kamol"
}
dc = {
    "Hasan", "Aziz",
    "Jasur", "Asad", "Kamol"
}

C = marvel.intersection(dc)
B = marvel.difference(dc)
F = marvel.union(dc)
print(C)
print(B)
print(F)