# Customer Segmentation Using Machine Learning

## Project Overview

This project uses unsupervised machine learning to
divide customers into five groups based on their
annual income and spending behavior.

## Dataset

Mall Customer Segmentation Dataset from Kaggle.

- Number of customers: 200
- Number of features: 5

Dataset link:
https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python

## Project Workflow

1. Data Loading
2. Exploratory Data Analysis
3. Data Cleaning
4. Feature Selection
5. Feature Scaling
6. K-Means Clustering
7. Gaussian Mixture Model
8. Model Evaluation
9. Model Export
10. Streamlit Application

## Selected Features

- Annual Income
- Spending Score

## Model Performance

| Model | Silhouette Score | Davies-Bouldin Score |
|---|---|---|
| K-Means | 0.5547 | 0.5722 |
| GMM | 0.5537 | 0.5760 |

These internal evaluation scores were calculated
on the available dataset.

K-Means was selected as the final model.

## Customer Segments

- Average Customers
- Premium Customers
- High Spenders, Low Income
- High Income, Low Spenders
- Budget Customers

## Application Features

- Customer Prediction
- Analytics Dashboard
- Customer Distribution
- Segment Characteristics
- Model Comparison

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit

## How to Run

Use Python 3.12 and install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

To reproduce the training experiments, download
Mall_Customers.csv from Kaggle and place it inside
the data folder, then run customer_segmentation.ipynb.

## Conclusion

The project successfully identified five customer
segments and provides an interactive application
for customer segmentation and business analytics.
## Live Demo

[Open Customer Segmentation App](https://customer-segmentation-nourhan.streamlit.app)