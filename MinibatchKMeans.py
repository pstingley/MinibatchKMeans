# MinibatchKMeans.py (KMeans with minibatches)
# This program generates synthetic data and then displays it as a cluster 
# diagram with different clusters color-coded differently using Minibatch KMeans.
# Use for streaming data, large data for high precision
# Unsupervised Learning, Pattern Recognition, Optimization, Adaptation to data
# KMeans is a classic example of unsupervised machine learning used to find groupings or hidden
# patterns in data without supervision. It's widely used in applications like customer segmentation,
# image compression, and anomaly detection.

import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import MiniBatchKMeans
from sklearn.datasets import make_blobs
import os

# Set the LOKY_MAX_CPU_COUNT environment variable to manage warnings
os.environ["LOKY_MAX_CPU_COUNT"] = "4"  # Replace "4" with your actual number of physical cores

# Generate synthetic data with make_blobs
np.random.seed(0)
X, y_true = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=0)

# Visualize the generated data
# plt.scatter(X[:, 0], X[:, 1], s=50, c='gray')
# plt.title("Synthetic Data for KMeans Clustering")
# plt.show()

# Set up Minibatch KMeans with 4 clusters (to match the 4 generated centers)
minibatch_kmeans = MiniBatchKMeans(n_clusters=4, random_state=0, batch_size=20)
minibatch_kmeans.fit(X)

# Get the cluster centers and labels
centers = minibatch_kmeans.cluster_centers_
labels = minibatch_kmeans.labels_

# Plot the clusters with distinct colors
plt.scatter(X[:, 0], X[:, 1], c=labels, s=50, cmap='viridis', label='Clusters')
plt.scatter(centers[:, 0], centers[:, 1], c='red', s=200, alpha=0.75, marker='X', label='Centers')
plt.title("Minibatch KMeans Clustering Results with Different Colors for Each Cluster")
plt.legend()
plt.show()

# Print the cluster centers
print("Cluster Centers:\n", centers)
