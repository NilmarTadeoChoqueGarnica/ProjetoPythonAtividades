#Receba a quantidade de horas trabalhadas, o valor por hora, o percentual de desconto e o número de descendentes. Calcule o salário que serão as horas trabalhadas x o valor por hora. Calcule o salário líquido (= Salário Bruto – desconto). A cada dependente será acrescido R$ 100 no Salário Líquido. Exiba o salário a receber.
#Declarar.
print ("Exercicio_16")
hora = float(input("Digite as horas executadas:"))
valor_hora = float(input("Digite o valor pela hora:"))
percentual = float(input("Digite o pencentual em decimal:"))
descendentes = float(input("Digite o numero de descendentes:"))
salario_bruto = (hora * valor_hora)
salario_liquido = ((salario_bruto - (salario_bruto * percentual)) * descendentes * 100)
print ("Mostre o salario a receber:", salario_liquido)
#Fim.