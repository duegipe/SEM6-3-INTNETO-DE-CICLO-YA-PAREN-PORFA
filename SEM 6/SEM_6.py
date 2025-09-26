
def EJER3():
    n= int(input("Ingrese el valor de n: "))
    suma =0
    print()
    for i in range(1,n+1):
        print(i)
        if(i%2 == 0 ):
         suma+=i
    print("\nSuma de pares: ",suma)
def EJER4():
     cant = int(input("Ingrese la cantidad de numeros:"));
     p = im = c = 0
     print()
     for i in range (1,cant+1):
         num = int(input(f"Ingrese numero{i}: "))

         if num == 0:
             c+=1
         elif num %2 == 0:
             p+=1
         else:
             im+=1


     print("\nCantidad de pares: ",p)
     print("Cantidad de impares ",im)   
     print("Cantidad de ceros: ",c)
def EJER5():
      valor = int(input("Ingrese el numero de la tabla: "))
      i=1
      while valor <=0:
          valor=int(input("error. Ingrese el numero de la tabla"))
          print()
      while i<=12:
     
          print(f"{valor} x {i}= {valor*i}")
          i+=1
def EJER6():
    sp = si = 0 
    while True:

     num=int(input("Ingrese número(0 salir): "))

     if num <0:
        print("Error. No se permite negativos!")
        continue

     if num == 0:
                print("\nGracias por utilizar el sistema.Precione enter para salir.")
                break

     if num% 2 ==0:
            sp+=num

     else:

      si+=num #si = si+num

      print("\nSuma de pares: ",sp)
      print("Suma de impares: ",si)
      print("\nGracias por utilizar el sistema.Sitema presione enter para salir. ")
def EJER7():
        
    f =int(input("Ingrese la cantidad de filas: "))
    c =int(input("Ingrese la cantidad de columnas: "))

    print()

    i= 0
    while i <= f:
           j=0
           while j <= c:
               print("*",end =" ")
               j+=1

           print()
           i+=1

       
EJER7()