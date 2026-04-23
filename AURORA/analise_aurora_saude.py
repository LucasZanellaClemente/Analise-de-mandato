import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df1 = pd.read_csv("Estado_Aurora.csv")
#print(df1.head())
dfsaude = df1[["delta_cobertura_saude", "delta_mortalidade_infantil", "delta_expectativa_vida", "gasto_saude_pc"]]
pd.set_option('display.max_columns', None)
#print(dfsaude)

roi_saude = (dfsaude["delta_cobertura_saude"] + (-dfsaude["delta_mortalidade_infantil"]) + dfsaude["delta_expectativa_vida"])/ dfsaude["gasto_saude_pc"]
"""retorno médio do governo para cada real investido em saúde"""

print(df1["delta_mortalidade_infantil"])
mortalidade = (df1["delta_mortalidade_infantil"] > 0).sum()
expectativa = (df1["delta_expectativa_vida"] > 0).sum()
print("-"*50)
print(f"numero de municipios delta com a mortalidade infantil acima de 0 são : {mortalidade} (delta maior que 0 == perigoso)")
print("-"*50)
print(f" retorno médio do governo para cada real investido em saúde (mediana) : {roi_saude.median()}")
print("-"*50)
print(f" retorno médio do governo para cada real investido em saúde (media) : {roi_saude.mean()}")
plt.figure(figsize=(10, 6))
dfsaude['roi_saude'] = roi_saude
sns.boxplot(data = dfsaude,y = roi_saude)
plt.title("Distribuição do ROI em Saúde por Município")
plt.ylabel("ROI")

print("-"*50)
print(f" expectativas de vidas positivas por municipio {expectativa}")

correlacao1 = df1["gasto_saude_pc"].corr(df1["delta_cobertura_saude"], method="spearman")
correlacao2 = df1["gasto_saude_pc"].corr(df1["delta_mortalidade_infantil"], method="spearman")
correlacao3 = df1["gasto_saude_pc"].corr(df1["delta_expectativa_vida"], method="spearman")
print(correlacao1)
print(correlacao2)
print(correlacao3)
plt.savefig("grafico_saude.png")
plt.show()