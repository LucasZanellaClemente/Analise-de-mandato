import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df1 = pd.read_csv("Estado_Aurora.csv")
dfeducacao = df1[["delta_evasao_escolar", "delta_nota_educacao", "gasto_educacao_pc"]]
pd.set_option('display.max_columns', None)
print(dfeducacao)

roi_educacao = (df1["delta_nota_educacao"] + (-df1["delta_evasao_escolar"])) / df1["gasto_educacao_pc"]
print(roi_educacao)
print("-"*50)
print(f"MEDIANA : {roi_educacao.median()}")
print("-"*50)
print(f"MEDIA : {roi_educacao.mean()}")

quantidade = (df1["delta_evasao_escolar"] < 0).sum()
print(f" {quantidade}")

correlacao1 = df1["gasto_educacao_pc"].corr(df1["delta_nota_educacao"], method="spearman")
correlacao2 = df1["gasto_educacao_pc"].corr(df1["delta_evasao_escolar"], method="spearman")
print(f"Correlacao 1 {correlacao1} \n Correlacao 2 {correlacao2}") 

plt.figure(figsize=(10, 6))
dfeducacao['roi_educacao'] = roi_educacao
sns.boxplot(data = dfeducacao,y = roi_educacao)
plt.title("Distribuição do ROI em Educacao por Município")
plt.ylabel("ROI")
plt.savefig("grafico_educacao.png")
plt.show()