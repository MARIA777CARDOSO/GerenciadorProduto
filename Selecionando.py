matriz=[]
quant=int(input("Quantidade de produtos: "))
mes=int(input("Quantidade de meses: "))
for i in range(quant):
    print(f"Digite os {mes} preços do {i+1}º produto")
    lista=[]
    for j in mes:
        lista.append(float(input(f"Preço no {j+1}º mês: ")))
    matriz.append(lista)

print(matriz)