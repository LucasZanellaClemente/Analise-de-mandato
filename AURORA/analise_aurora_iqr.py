import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import iqr

mediana_economia = 2.0290025849721074
mediana_educacao = 0.0006839578049126038
mediana_infraestrutura = 0.013294984523546903
mediana_saude = 0.003590977840501622
mediana_seguranca = 0.0026082217814473512
mediana_social = 0.0071043981880869345

rois = np.array([mediana_saude, mediana_educacao, mediana_seguranca, mediana_social, mediana_infraestrutura, mediana_economia])

rois_normalizados = (rois - rois.min()) / (rois.max() - rois.min())
areas = ["Saude", "Educacao", "Seguranca", "Social", "Infraestrutura", "Economia"]

resultado_iqr = iqr(rois_normalizados)
print(resultado_iqr)

cores = ["blue", "red", "green", "orange", "pink", "grey"]
plt.bar(areas, rois_normalizados, color=cores)
plt.title("6 ROIs")
plt.ylabel("ROI Normalizado")
plt.xticks(rotation = 30)
plt.savefig("grafico_iqr.png")
plt.show()