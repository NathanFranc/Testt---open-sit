#Trabalhando com lista
#Vamos criar um script para
#armazenar a lista de compras do mes

compras = [f"Arroz",   # 1 | -7
           "Feijão",   # 2 | -6
           "Ovo",      # 3 | -5
           "Carne",    # 4 | -4
           "Cerveija", # 5 | -3 
           "Macarrâo", # 6 | -2
           "Cafe"]     # 7 | -1

#print(compras)

# como acessar os intens da lista
print(f"Vou comprar: {compras[4]}")

#lista[inicio:fim:passo] slice
print(compras[-2:])  # retorna os 2 ultimos numeros
print(compras[::-1]) # Inverte a lista