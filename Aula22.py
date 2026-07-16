import pandas as pd
import numpy as np
# Dados fornecidos
dados = {
'vendas': [10, 15, 20, 25, 30, 35, 40, 45, 50, 55],
'custo': [5, 8, 12, 18, 22, 28, 32, 38, 42, 48]
 }
df = pd.DataFrame(dados)
arr = np.array([10, 15, 20, 25, 30, 35, 40, 45, 50, 55])

# Coluna Vendas

Variância_populacional_vendas = df['vendas'].var(ddof=0)
Variância_amostral_vendas = df['vendas'].var(ddof=1)
Média_vendas = df['vendas'].mean()
Desvio_padrão_populacional_vendas = df['vendas'].std(ddof=0)
Desvio_padrão_amostral_vendas = df['vendas'].std(ddof=1)
Coeficiente_de_variação_vendas = (df['vendas'].std(ddof=1)) / df ['vendas'].mean() * 100
Distância_variação_vendas = (Média_vendas ** 2)


print("--------------------Vendas--------------------")

print(f"Variância_populacional_vendas: {Variância_populacional_vendas}")
print(f"Variância_amostral_vendas: {Variância_amostral_vendas}")
print(f"Média_vendas: {Média_vendas}")
print(f"Desvio_padrão_populacional_vendas: {Desvio_padrão_populacional_vendas}")
print(f"Desvio_padrão_amostral_vendas: {Desvio_padrão_amostral_vendas}")
print(f"Coeficiente_de_variação_vendas: {Coeficiente_de_variação_vendas}")
print(f"Distância_variação_vendas: {Distância_variação_vendas}")


print("-----------------------Custo-----------------")

# Coluna Custo 
Variância_populacional_custo = df['custo'].var(ddof=0)
Variância_amostral_custo = df['custo'].var(ddof=1)
Média_custo = df['custo'].mean()
Desvio_padrão_populacional_custo = df['custo'].std(ddof=0)
Desvio_padrão_amostral_custo = df['custo'].std(ddof=1)
Coeficiente_de_variação_custo = (df['custo'].std(ddof=0)) / df ['custo'].mean() * 100
Distância_variação_custo = Distância_custo = (Média_custo ** 2)


print(f"Variância_populacional_custo: {Variância_populacional_custo}")
print(f"Variância_amostral_custo: {Variância_amostral_custo}")
print(f"Média_custo: {Média_custo}")
print(f"Desvio_padrão_populacional_custo: {Desvio_padrão_populacional_custo}")
print(f"Desvio_padrão_amostral_custo: {Desvio_padrão_amostral_custo}")
print(f"Coeficiente_de_variação_custo: {Coeficiente_de_variação_custo}")
print(f"Distância_variação_custo: {Distância_custo}")


print("------------------------------------------")


arr = np.array([10, 15, 20, 25, 30, 35, 40, 45, 50, 55])

# Numpy
Variância_populacional = np.std(arr)
Variância_amostral = np.var(arr,ddof=1)
Média = np.mean(arr)
Desvio_padrão_populacional = np.std(arr)
Desvio_padrão_amostral = np.std(arr, ddof=1)
Coeficiente_de_variação = np.std(arr) / np.mean(arr) * 100




