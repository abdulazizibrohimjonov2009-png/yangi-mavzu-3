main_test = {
    "Ali", "Vali", "Hasan",
    "Aziz", "Diyor", "Jasur"
}
bonus_test = {
    "Hasan", "Aziz",
    "Kamol", "Jasur", "Asad"
}
 
B = bonus_test.union(main_test)
print(B)
only_bonus = bonus_test.difference(main_test)
print(only_bonus)