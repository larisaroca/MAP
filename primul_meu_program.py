# x=10
# if x>10 :
#     print("x>5")
# else:
#     print("x<5")

#do while simulat
# i=1
# while True :
#     print("Do while simulat: ",i)
#     i=i+1
#     if i>5:
#         break

#while 
# i=1
# while i<=5:
#     print("bucla while: ",i)
#     i+=1

#citim de a tastatura un nr
# n=int(input("introduceti numarul "))
# for i in range(1,n+1,1):
#     print("i= ",i)

#citirea valorilor din lista v
# n=int(input("introdu nr de elemente"))
# v= []
# for i in range (n):
#     val = int (input("introdu valoarea "))
#     v.append(val)

# for i in range (n):
#     print(v[i]," ")


# nume=input("introdu numele tau: ")
# print(nume+" e timpul sa iei o pauza")


#sirul lui fibonacci
#primul elem este 0 
#al 2 lea e este 1
#fiecare termen urm este suma celor doua el anterioare
#0 1 1 2 3 5 8 13 21 34

# n=input("introduceti numarul de termeni ")
# a=0
# b=1
# count=0
# while count < n :
#     print(a," ")
#     c=a+b
#     a=b
#     b=c
#     count =+1


#verificam daca sum cifrelor unui numar este un nr PAR

# def verifica_suma_cifrelor(numar):
#     suma_cifre =0
#     copie = numar 
#     while copie > 0 :
#         cifra = copie % 10 
#         suma_cifre+=cifra
#         copie =copie // 10
#     print("suma cifrelor este ", suma_cifre)
#     if suma_cifre % 2==0:
#         print ("suma cifrelor este para")
#     else:
#         print("suma cifrelor este impara")

# numar=int(input ("introdu numarul: "))
# verifica_suma_cifrelor(numar)    

#verificati daca un numar este palindrom

# def palindrom(n):

#     c=n
#     ogl=0
#     while n!=0:
#         ogl=ogl*10+n%10
#         n = n //10
#     if c==ogl:
#          print ("este palindrom")
#     else:
#         print("nu este palindrom")  

# n=int(input("introduceti numarul "))
# palindrom(n)  