def palindrom(n):

    c=n
    ogl=0
    while n!=0:
        ogl=ogl*10+n%10
        n = n //10
    if c==ogl:
         print ("este palindrom")
    else:
        print("nu este palindrom")  

n=int(input("introduceti numarul "))
palindrom(n)   