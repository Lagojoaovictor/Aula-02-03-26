# Programador Joao Lago
# Data 02/03/26
# UMC
# Cálculo de lucro e margem de lucro
# Margem de lucro
# Entrada de dados
V = float(input("Entre com o valor de venda em R$: "))
C = float(input("Entre com o custo do produto em R$: "))
# Processamento
L=V-C
ML=(L/C)*100
# Saída
print("Valor do produto em R$: ", V)
print("Valor de custo do produto em R$: ", C)
print("Lucro em R$: ", L)
print("Margem de lucro em %: ", ML)