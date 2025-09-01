print('Oi, meu nome é Daniela Varine. ')
print('Seja Bem-vindo ao sistema de pagamento!')
valor_pedido = float(input('Qual o preço do produto? '))
op = int(input('Deseja pagar em quantas parcelas? '))


#Quantidade de parcelas de 1 a 3 / sem Juros
if(op < 4):
    valor_final = valor_pedido
    print(f'Total à pagar:{valor_final:}')

#Quantidade de parcelas de 4 a 5 / com 4% de desconto
elif(op >= 4 and op < 6):
    valor_parcela = valor_pedido * (1 + 0.04) / op
    valor_final = valor_parcela * op
    print(f'Valor da parcela: {valor_parcela:.2f}. Total à pagar:{valor_final:}')
          
#Quantidade de parcelas de 6 a 8 / com 8% de desconto
elif(op >= 6 and op < 9):
    valor_parcela = valor_pedido * (1 + 0.08) / op
    valor_final = valor_parcela * op
    print(f'Valor da parcela: {valor_parcela:.2f}./Total à pagar:{valor_final:}')

#Quantidade de parcelas de 9 a 12 / com 16% de desconto
elif(op >= 9 and op < 12):
    valor_parcela = valor_pedido * (1 + 0.16) / op
    valor_final = valor_parcela * int(op)
    print(f'Valor da parcela: {valor_parcela:.2f}./Total à pagar:{valor_final:}')



#Quantidade de parcelas de 13 / com 32% de desconto
elif(op >= 13):
    valor_parcela = valor_pedido * (1 + 0.32) / op
    valor_final = valor_parcela * op
    print(f'Valor da parcela: {valor_parcela:.2f}./Total à pagar:{valor_final:}')
elif(op == 13):
    valor_parcela = valor_pedido * (1 + 0.32) / op
    valor_final = valor_parcela * op
    print(f'Valor da parcela: {valor_parcela:.2f}./Total à pagar:{valor_final:}')


else:
    print('Opção inválida. Por favor, escolha um número de parcelas entre 1 e 13.')