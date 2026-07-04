A = {4, 6, 8}
B = {1, 2, 3, 4, 5}





# Union: A va B to'plamlarining birlashmasi
C = A.union(B)
print(C)

D = B.union(A)
print(D)





#difference: A va B to'plamlarining farqi
E = A.difference(B)
print(E)

F = B.difference(A)
print(F)





#intersection: A va B to'plamlarining kesishmasi
G = A.intersection(B)
print(G)

H = B.intersection(A)
print(H)





#symmetric_difference: A va B to'plamlarining simmetrik farqi
I = A.symmetric_difference(B)  
print(I)




#issubset: A to'plami B to'plamining qismi ekanligini tekshirish
C = {8, 4, 6}

J = C.issubset(B)
print(J)




#issuperset: A to'plami B to'plamining ustki qismi ekanligini tekshirish
K = A.issuperset(B)
print(K)