#Receba os coeficientes A, B e C de uma equação do 2º grau (AX²+BX+C=0). Calcule e mostreas raízes reais (considerar que a equação possui 2 raízes reais). 
#Declarar.
print ("Exercicio_05")
coeficiente_A = float(input("Digite o valor A:"))
coeficiente_B = float(input("Digite o valor B:"))
coeficiente_C = float(input("Digite o valor C:"))
delta = coeficiente_B **2 - 4 * coeficiente_A * coeficiente_C
raiz_01 = (-coeficiente_B + delta **0.5) / (2 * coeficiente_A)
raiz_02 = (-coeficiente_B - delta **0.5) / (2 * coeficiente_A)
print ("Raiz 1:", raiz_01)
print ("Raiz 2:", raiz_02)
#Fim.