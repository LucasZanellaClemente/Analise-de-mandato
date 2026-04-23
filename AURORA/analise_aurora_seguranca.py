import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df1 = pd.read_csv("Estado_Aurora.csv")
dfseguranca = df1[["delta_homicidios", "delta_criminalidade", "gasto_seguranca_pc"]]
pd.set_option('display.max_columns', None)
print(dfseguranca)
roi_seguranca = (-df1["delta_criminalidade"] + (-df1["delta_homicidios"])) / df1["gasto_seguranca_pc"]
print(f"Mediana : {roi_seguranca.median()}\n Media : {roi_seguranca.mean()}")

quantidade_municipio = (df1["delta_criminalidade"] < 0 ).sum()
quantidade_municipio2 = (df1["delta_homicidios"] < 0 ).sum()
print(f"delta criminalidade por municipio {quantidade_municipio} \n delta homicidio por municipio {quantidade_municipio2}")


correlacao1 = df1["gasto_seguranca_pc"].corr(df1["delta_criminalidade"], method="spearman")
correlacao2 = df1["gasto_seguranca_pc"].corr(df1["delta_homicidios"], method="spearman")
print(f"correlacao {correlacao1}\n correlacao{correlacao2}")

plt.figure(figsize=(10, 6))
dfseguranca['roi_seguranca'] = roi_seguranca
sns.boxplot(data = dfseguranca,y = roi_seguranca)
plt.title("Distribuição do ROI em segurança por Município")
plt.ylabel("ROI")
plt.savefig("grafico_seguranca.png")
plt.show()