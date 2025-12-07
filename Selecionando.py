matriz=[]
quant=int(input("Quantidade de produtos: "))
mes=int(input("Quantidade de meses: "))
nomes=[]
for i in range(quant):
    nome=input(f"Digite o nome do {i+1}º produto")
    nomes.append(nome)
    print(f"Digite os {mes} preços do(a) {nome} ")
    lista=[]
    for j in mes:
        lista.append(float(input(f"Preço no {j+1}º mês: ")))
    matriz.append(lista)

media=[]
for a in matriz:
    media.append(sum(a)/len(a))
maior_media=max(media)
menor_media=min(media)

print("-----Resumo-----")
for cont in range (quant):
    print(f"{nomes[cont]}-> Média ({media[cont]:.2f})")
print(f"A maior média foi: {maior_media:.2f}")
