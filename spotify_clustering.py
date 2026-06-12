import pandas as pd
import numpy as np

from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler
from sklearn.decomposition import PCA
from sklearn.datasets import make_blobs

from sklearn.metrics import silhouette_score

import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option('display.float_format', '{:.9f}'.format) 

from sklearn import set_config
set_config(transform_output="pandas")

# =========================
# LOAD DATA
# =========================

df = pd.read_csv("3_spotify_5000_songs.csv")

df.head()

# CLEAN COLUMN NAMES
df.columns = (
    df.columns
    .str.strip()
    .str.replace("\n", "", regex=True)
    .str.replace(r"\s+", " ", regex=True)
)

print("\nDATASET COLUMNS:")
print(df.columns.tolist())

# =========================
# FEATURES
# =========================

features = [
    "danceability",
    "energy",
    "acousticness",
    "tempo",
    "valence"
]

# SELECT FEATURES
X = df[features]

print("\nSELECTED FEATURES:")
print(X.head())

# =========================
# SCALE DATA
# =========================


# ORIGINAL DATA
plt.figure(figsize=(12,5))

plt.subplot(1,2,1)

plt.scatter(
    df["danceability"],
    df["tempo"],
    alpha=0.5
)

plt.title("WITHOUT SCALING")
plt.xlabel("danceability")
plt.ylabel("tempo")

# =========================
# WITH SCALING
# =========================

scaler = MinMaxScaler()

scaled = scaler.fit_transform(
    df[["danceability", "tempo"]]
)

plt.subplot(1,2,2)

plt.scatter(
    scaled[:,0],
    scaled[:,1],
    alpha=0.5
)

plt.title("WITH STANDARD SCALING")
plt.xlabel("danceability")
plt.ylabel("tempo")

plt.tight_layout()
plt.show()

# =========================
# PCA
# =========================

# pca = PCA(n_components=2)

# X_pca = pca.fit_transform(X_scaled)

# print("\nPCA SHAPE:")
# print(X_pca.shape)

# print("\nEXPLAINED VARIANCE:")
# print(pca.explained_variance_ratio_)

# # =========================
# # ELBOW METHOD
# # =========================

# inertia_list = []

# for k in range(1, 10):

#     kmeans = KMeans(
#         n_clusters=k,
#         random_state=42,
#         n_init=10
#     )

#     kmeans.fit(X_pca)

#     inertia_list.append(kmeans.inertia_)

# plt.plot(range(1, 10), inertia_list, marker='o')

# plt.xlabel("Number of Clusters")
# plt.ylabel("Inertia")
# plt.title("Elbow Method")

# plt.show()

# # =========================
# # SILHOUETTE SCORE
# # =========================

# sil_scores = []

# for k in range(2, 10):

#     kmeans = KMeans(
#         n_clusters=k,
#         random_state=42,
#         n_init=10
#     )

#     labels = kmeans.fit_predict(X_pca)

#     score = silhouette_score(
#         X_pca,
#         labels
#     )

#     sil_scores.append(score)

# plt.plot(range(2, 10), sil_scores, marker='o')

# plt.xlabel("Number of Clusters")
# plt.ylabel("Silhouette Score")
# plt.title("Silhouette Scores")

# plt.show()

# # =========================
# # FINAL KMEANS
# # =========================

# kmeans = KMeans(
#     n_clusters=3,
#     random_state=42,
#     n_init=10
# )

# df["cluster"] = kmeans.fit_predict(X_pca)

# # =========================
# # CLUSTER MEANS
# # =========================

# cluster_means = df.groupby("cluster")[features].mean()

# print("\nCLUSTER MEANS:")
# print(cluster_means)

# # =========================
# # SONGS IN EACH CLUSTER
# # =========================

# print("\nDATA WITH CLUSTERS:")

# print(
#     df[["name", "artist", "cluster"]]
# )

# # =========================
# # PCA VISUALIZATION
# # =========================

# plt.figure(figsize=(8,6))

# plt.scatter(
#     X_pca[:,0],
#     X_pca[:,1],
#     c=df["cluster"]
# )

# plt.xlabel("Principal Component 1")
# plt.ylabel("Principal Component 2")
# plt.title("Song Clusters with PCA")

# plt.show()