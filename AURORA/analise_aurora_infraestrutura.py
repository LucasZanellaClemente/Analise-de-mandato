import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df1 = pd.read_csv("Estado_Aurora.csv")
dfinfraestrutura = df1[["delta_saneamento", "delta_internet","delta_pavimentacao" ,"obras_infra_pc"]]
pd.set_option('display.max_columns', None)
print(dfinfraestrutura)
roi_infraestrutura = (df1["delta_saneamento"] + df1["delta_internet"] + df1["delta_pavimentacao"] )/ df1["obras_infra_pc"]
print(f"Mediana : {roi_infraestrutura.median()}\n Media : {roi_infraestrutura.mean()}")

quantidade_municipio1 = (df1["delta_saneamento"] > 0 ).sum()
quantidade_municipio2 = (df1["delta_pavimentacao"] > 0 ).sum()
quantidade_municipio3 = (df1["delta_internet"] > 0 ).sum()

print(f"delta saneamento por municipios > 0 {quantidade_municipio1}\n delta pavimentacao {quantidade_municipio2} \n delta internet {quantidade_municipio3}")

correlacao1 = df1["obras_infra_pc"].corr(df1["delta_saneamento"], method="spearman")
correlacao2 = df1["obras_infra_pc"].corr(df1["delta_pavimentacao"], method="spearman")
correlacao3 = df1["obras_infra_pc"].corr(df1["delta_internet"], method="spearman")


print(f"Correlacao 1 {correlacao1} \n Correlacao 2 {correlacao2}, \n correlacao 3 {correlacao3}") 

plt.figure(figsize=(10, 6))
dfinfraestrutura['roi_infraestrutura'] = roi_infraestrutura
sns.boxplot(data = dfinfraestrutura,y = roi_infraestrutura)
plt.title("Distribuição do ROI em infraestrutura por Município")
plt.ylabel("ROI")
plt.savefig("grafico_infraestrutura.png")
plt.show()

