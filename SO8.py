#Receba o valor de um depósito em poupança. Calcule e mostre o valor após 1 mês de aplicação sabendo que rende 1,3% a. m.
#Declarar.
print ("Exercicio_08")
capital = float(input("Digite o capital:"))
valor_novo = capital * (1 + 0.013)**1
print ("Valor novo:", round (valor_novo))
#Fim.