# Customer Segmentation using K-Means Clustering

## Overview

This project uses the K-Means Clustering algorithm to segment retail store customers based on their purchasing behavior. Customers are grouped according to their **Annual Income** and **Spending Score**, helping businesses identify different customer categories and create targeted marketing strategies.

## Features

* Data preprocessing and analysis
* Customer segmentation using K-Means Clustering
* Elbow Method to determine the optimal number of clusters
* Cluster visualization using Matplotlib
* Flask web application for customer cluster prediction
* User-friendly HTML and CSS interface

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-Learn
* Flask
* HTML
* CSS
* Joblib

## Dataset

Dataset used: **Mall Customers Dataset**

Features:

* CustomerID
* Gender
* Age
* Annual Income (k$)
* Spending Score (1-100)

## Project Workflow

1. Load and explore the dataset.
2. Select relevant features:

   * Annual Income (k$)
   * Spending Score (1-100)
3. Visualize customer distribution.
4. Apply the Elbow Method to find the optimal number of clusters.
5. Train the K-Means model.
6. Analyze cluster centers.
7. Segment customers into different groups.
8. Save the trained model using Joblib.
9. Build a Flask web application for cluster prediction.

## Customer Segments Identified

### Cluster 0 – Average Customers

* Average Income
* Average Spending

### Cluster 1 – VIP Customers

* High Income
* High Spending

### Cluster 2 – Low Income, High Spending

* Lower Income
* High Purchasing Activity

### Cluster 3 – High Income, Low Spending

* High Income
* Low Spending

### Cluster 4 – Budget Customers

* Low Income
* Low Spending

## Results

The Elbow Method suggested **5 clusters** as the optimal number of customer segments. The K-Means algorithm successfully grouped 200 customers into meaningful categories based on spending behavior and income levels.

## Flask Application

The web application allows users to:

* Enter Annual Income
* Enter Spending Score
* Predict Customer Cluster
* View Customer Category

## Project Structure

```text
Customer-Segmentation/
│
├── app.py
├── kmeans_model.pkl
├── Mall_Customers.csv
├── Customer_Segmentation.ipynb
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md
```

## Future Improvements

* Interactive cluster visualization
* Customer recommendation system
* Advanced segmentation using additional features
* Deployment on Render or Railway

## Author

Developed as part of the Machine Learning Internship Program.
