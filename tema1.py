#ex 1
# def suma_numere():
#     n=100
#     suma=n*(n+1)//2
#     print("suma numerelor de la 1 la 100 este: ",suma)
# suma_numere()    

#ex 2
# def produs_numere():
#     produs=1
#     for i in range(1,11):
#         produs*=i
#     print("produsul primelor 10 numere naturale este: ",produs)
# produs_numere()

#ex3
# def numere_impare():
#     imp=1
#     for i in range(1,21):
#         print("primele 20 de nr impare sunt: ",imp)
#         imp+=2
# numere_impare()

#ex 4
# def cmmdc(n,m):
#     while n!=m:
#         if n>m:
#             n-=m
#         else:
#             m-=n
#     print("cel mai mare divizor comun este: ",n)
# n=int(input("introduceti primul numar "))
# m=int(input("introduceti cel de al doile numar "))
# cmmdc(n,m)

#ex 5
# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     print("factorialul numarului este: ",fact)
# n=int(input("introduceti numarul caruia vreti sa ii aflati factorialul "))
# factorial(n)

#ex 6
# def numar_prim():
#     ok=True
#     if n<2:
#         ok=False #0 si 1 nu pot fi numere prime
#     for d in range(2,n):
#         if n%d==0:
#             ok=False
#     if(ok):
#         print ("este prim")
#     else:
#         print("nu este prim")
# n=int(input("introduceti numarul: "))
# numar_prim()

#ex 7
# def ziua_saptamanii():
#     if n<1 or n>7:
#         print("nu exista ziua in saptamana")
#     if n==1:
#         print("luni")
#     if n==2:
#         print("marti")
#     if n==3:
#         print("miercuri")
#     if n==4:
#         print("joi")
#     if n==5:
#         print("vineri")
#     if n==6:
#         print ("sambata")
#     if n==7:
#         print("duminica")
# n=int(input("introduceti numarul zilei: "))
# ziua_saptamanii()
  
#ex 8
# def numar(n):
#     if n%2==0:
#         print("numarul este par")
#     else:
#         print("numarul este impar")
# n=int(input("introduceti numarul: "))
# numar(n)

#ex 9
# def an_bisect(n):
#     if n%4==0 and n%100!=0:
#         print("este an bisect")
#     else:
#         print("nu este an bisect")
# n=int(input("introduceti anul: "))
# an_bisect(n)

#ex 10
# def suma(a,b):
#     s=a+b
#     print("suma celor 2 numerele este",s)
# a=int(input("introduceti primul numar: "))
# b=int(input("introduceti al doilea numar: "))  
# suma(a,b)

#ex 11
# def numar(n):
#     if n>0:
#         print("numarul este pozitiv")
#     else:
#         print("numarul este negativ")
# n=int(input("introduceti numarul: "))
# numar(n)

#ex 12
# def fibonacci(n):
#     a=0
#     b=1
#     while a<n:
#        print(a," ")
#        c=a+b
#        a=b
#        b=c
# n=int(input("introduceti pana la ce numar vreti sa se afiseze sirul lui fibonacci: "))
# fibonacci(n)

#ex 13
# def lista_numere(n):
#     v=[]
#     s=0
#     for i in range (n):
#        val = int (input("introduceti valoarea: "))
#        v.append(val)
#        s=s+val
#     m=s/n
#     print("suma numerelor din lista este: ",s)
#     print("media numerelor din lista este: ",m)
# n=int(input("introduceti nr de elemente: "))
# lista_numere(n)

#ex 14
# def lista_numere(n):
#     v=[]
#     for i in range (n):
#        val = int (input("introduceti valoarea: "))
#        v.append(val)  
#     min=max=v[0]
#     for nr in v:

#         if nr<min:
#            min=nr
#         if nr> max:
#            max=nr
#     print("valoarea minima este: ",min)
#     print("valoarea maxima este: ",max)
# n=int(input("introduceti nr de elemente: "))
# lista_numere(n)

#ex 15
# def bubble_sort():
#     v=[]
#     for i in range (n):
#        val = int (input("introduceti valoarea: "))
#        v.append(val) 
#     ok=0
#     aux=0
#     while not ok:
#         ok=1
#         for i in range (n-1):
#             if v[i]>v[i+1]:
#                 aux=v[i]
#                 v[i]=v[i+1]
#                 v[i+1]=aux
#                 ok=0
#     print("lista este: ",v)
# n=int(input("introduceti nr de elemente: "))
# bubble_sort()
        
#ex16
# def ec_grad2():
#     d=b**2-4*a*c
#     x1=(-b+pow(d,2))/(2*a)
#     x2=(-b-pow(d,2))/(2*a)
#     print("Solutiile sunt: x1=",x1,",x2:",x2)
# a=int(input("Introduceti numarul: "))
# b=int(input("Introduceti numarul: "))
# c=int(input("Introduceti numarul: "))
# ec_grad2()

#ex17
# def unghiuri():
#     if x+y+z==180:
#         print("unghurile pot forma un triunghi")
#     else:
#         print("unghiurile nu pot forma un triunghi")
# x=int(input("introduceti valorea primului unghi: "))
# y=int(input("introduceti valorea celui de al doilea unghi: "))
# z=int(input("introduceti valorea celui de al treilea unghi: "))
# unghiuri()

    
        
