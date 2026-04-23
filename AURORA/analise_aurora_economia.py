import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df1 = pd.read_csv("Estado_Aurora.csv")
dfeconomia = df1[["delta_pib_pc", "delta_renda_media","delta_massa_salarial" ,"incentivo_empresarial_pc"]]
pd.set_option('display.max_columns', None)
print(dfeconomia)
roi_economia = (df1["delta_renda_media"] + df1["delta_pib_pc"] )/ df1["incentivo_empresarial_pc"]
print(f"Mediana : {roi_economia.median()}\n Media : {roi_economia.mean()}")

quantidade_municipio1 = (df1["delta_renda_media"] > 0).sum()
quantidade_municipio2 = (df1["delta_pib_pc"] > 0).sum()

print(f"renda media por municipio {quantidade_municipio1}\n pib pc por municipio {quantidade_municipio2}")

correlacao1 = df1["incentivo_empresarial_pc"].corr(df1["delta_renda_media"], method="spearman")
correlacao2 = df1["incentivo_empresarial_pc"].corr(df1["delta_pib_pc"], method="spearman")

print(f"correlacao {correlacao1}\n correlacao{correlacao2}")

plt.figure(figsize=(10, 6))
dfeconomia['roi_economia'] = roi_economia
sns.boxplot(data = dfeconomia,y = roi_economia)
plt.title("Distribuição do ROI em economia por Município")
plt.ylabel("ROI")
plt.savefig("grafico_economia.png")
plt.show()
