'''una tienda da 10 % de descuento si la compra es de $1000 o mas. haz un programa que 
pidael total de la compra y muestre el descuento y el total a pagar 

tu programa debera tener estos resultados:
monto. | descuento.|  total. 
500    | 150       |  1350 
1000   | 100       |  900
999    | 99        |  899
'''


compra = float(input("Ingresa el total de la compra: "))

if compra >= 1000:
    descuento = compra * 0.10
    total = compra - descuento
else:
    descuento = 0
    total = compra

print("Monto de compra:", compra)
print("Descuento:", descuento)
print("Total a pagar:", total)
