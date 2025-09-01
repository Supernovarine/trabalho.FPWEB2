print("------ Bem-vindo a Loja de Marmitas do Daniela Varine ---------") 
print("------------------------------Cardápio--------------------------") 
print("----------------------------------------------------------------") 
print("----| Tamanho | Bife Acebolado(BA) | Filé de Frango(FF) |---") 
print("----|    P    |      R$ 16.00      |      R$ 15.00      |---") 
print("----|    M    |      R$ 18.00      |      R$ 17.00      |---") 
print("----|    G    |      R$ 22.00      |      R$ 21.00      |---") 
print("----------------------------------------------------------------") 

total = 0
while True: 

    sabor = input("Digite o sabor desejado (BA/FF): ").upper() 
    if sabor != "BA" and sabor != "FF": 
        print("Sabor inválido. Tente novamente.") 
        continue 

    tamanho = input("Digite o tamanho desejado (P/M/G): ").upper() 
    if tamanho not in ["P", "M", "G"]: 
        print("Tamanho inválido. Tente novamente.") 
        continue 

    if sabor == "BA": 
        if tamanho == "P": 
            preco = 16 
        elif tamanho == "M": 
            preco = 18 
        else:  # G
            preco = 22 
    
    elif sabor == "FF":
        if tamanho == "P":
            preco = 15
        elif tamanho == "M":
            preco = 17
        else:  # G
            preco = 21
    
    total += preco 

    mais = input("Deseja pedir mais alguma coisa? (S/N): ").upper() 
    if mais != "S": 
        break 

print(f"\nValor total do pedido: R${total}") 