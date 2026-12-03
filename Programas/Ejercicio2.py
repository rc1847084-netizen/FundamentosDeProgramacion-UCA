'''
TAREA
Una tienda da 10% de descuento si la compra es de $1,000 o mas.
Haz un programa que pida el total y muestre el descuento y el total a pagar.
Tu programa debe de dar estos resultados:

Monto | Descuento | Total
500   | 150       | 1350
1000  | 100       | 900
999   | 99        | 899
 '''

monto = float(input("Ingresar el monto de la compra"))
if monto >= 1000:
    descuento = monto * 0.10
else:
    descuento = 0

total = monto - descuento
print ("Monto:", monto)
print ("Descuento:", descuento)
print ("Total a pagar:", total)