import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df1 = pd.read_csv("Estado_Aurora.csv")
dfsocial = df1[["delta_pobreza", "delta_extrema_pobreza", "programa_social_pc"]]
pd.set_option('display.max_columns', None)
print(dfsocial)
roi_social = (-df1["delta_pobreza"] + (-df1["delta_extrema_pobreza"])) / df1["programa_social_pc"]
print(f"Mediana : {roi_social.median()}\n Media : {roi_social.mean()}")

quantidade_municipio = (df1["delta_pobreza"] < 0 ).sum()
quantidade_municipio2 = (df1["delta_extrema_pobreza"] < 0 ).sum()
print(f"delta pobreza por municipio {quantidade_municipio} \n delta pobreza extrema por municipio {quantidade_municipio2}")

correlacao1 = df1["programa_social_pc"].corr(df1["delta_pobreza"], method="spearman")
correlacao2 = df1["programa_social_pc"].corr(df1["delta_extrema_pobreza"], method="spearman")

print(f"correlacao {correlacao1}\n correlacao{correlacao2}")

plt.figure(figsize=(10, 6))
dfsocial['roi_social'] = roi_social
sns.boxplot(data = dfsocial,y = roi_social)
plt.title("Distribuição do ROI social por Município")
plt.ylabel("ROI")
plt.savefig("grafico_social.png")
plt.show()