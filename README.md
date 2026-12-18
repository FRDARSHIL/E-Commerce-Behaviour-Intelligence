# 🛍️ E-Commerce Behaviour Intelligence & Purchase Prediction

### Understand Customer Behaviour. Predict Purchase Intent. Discover Insights.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Domain-Data%20Science-purple" />
  <img src="https://img.shields.io/badge/Status-Deployed-success" />
</p>

<p align="center">
  <strong>Introducing NEXUS</strong> — an interactive e-commerce analytics and purchase prediction platform that transforms browsing-session data into meaningful business intelligence.
</p>

<p align="center">
  <a href="https://e-commerce-behaviour-intelligence-hcpqxeap2uas4uoc9rty9h.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_LAUNCH_NEXUS-Live_Application-FF4B4B?style=for-the-badge" />
  </a>
  <a href="https://github.com/FRDARSHIL/E-Commerce-Behaviour-Intelligence">
    <img src="https://img.shields.io/badge/GitHub-View_Repository-181717?style=for-the-badge&logo=github" />
  </a>
</p>

---

## 🌐 What is NEXUS?

In the world of e-commerce, every click, page visit, and browsing session tells a story.

But can browsing behaviour help us understand whether a visitor is likely to make a purchase?

**NEXUS explores that question.**

This project combines Exploratory Data Analysis, statistical analysis, Machine Learning, and unsupervised learning to uncover patterns in online shopping behaviour and predict purchase intention.

It brings the complete analytical workflow into one interactive Streamlit application.

## ✨ Key Features

| Feature | Description |
|---|---|
| 📊 Interactive Dashboard | Explore important dataset statistics and behavioural insights. |
| 🎯 Purchase Predictor | Predict the likelihood of a shopping session resulting in a purchase. |
| 🤖 Model Comparison | Compare Logistic Regression, Decision Tree, and Random Forest. |
| 🧠 Behavioural Clustering | Discover behavioural segments using K-Means clustering. |
| 📈 Feature Importance | Understand which variables contribute most to predictive performance. |
| 🔍 Exploratory Analysis | Investigate purchase patterns across visitor types, months, and behavioural attributes. |

## 📸 Inside NEXUS

**An interactive experience for exploring e-commerce behaviour and predictive insights.**

> Add your actual Streamlit screenshots here to showcase the application.

### 🖥️ Dashboard Overview

<p align="center">
  <img src="Nexus_ReadMe_ss/Overview1.png" width="49%">
  <img src="Nexus_ReadMe_ss/Overview2.png" width="49%">
</p>

### 🎯 Purchase Predictor
<p align="center">
  <img src="Nexus_ReadMe_ss/Predictor1.png" width="70%">
</p>

### 🎯 Purchase Prediction
<p align="center">
  <img src="Nexus_ReadMe_ss/Prediction1.png" width="49%">
  <img src="Nexus_ReadMe_ss/Prediction1.png" width="49%">
</p>

### 📊 Model Analytics 
<p align="center">
  <img src="Nexus_ReadMe_ss/Analytics1.png" width="49%">
  <img src="Nexus_ReadMe_ss/Analytics2.png" width="49%">
</p>

## 📂 Dataset at a Glance

**Dataset:** Online Shoppers Purchasing Intention Dataset  
**Source:** UCI Machine Learning Repository

| Dataset Information | Value |
|---|---:|
| Total Sessions | 12,330 |
| Total Columns | 18 |
| Input Features | 17 |
| Target Variable | Revenue |
| Target Classes | Purchase / No Purchase |

The dataset contains session-level information such as:

- Administrative, informational, and product-related page visits.
- Time spent browsing different page categories.
- Bounce Rates and Exit Rates.
- Visitor Type and Traffic Type.
- Month, Weekend, and SpecialDay.
- Revenue — the purchase outcome.

## ⚙️ Technology Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python" height="48" />
  <img src="https://skillicons.dev/icons?i=jupyter" height="48" />
  <img src="https://skillicons.dev/icons?i=sklearn" height="48" />
  <img src="https://skillicons.dev/icons?i=pandas" height="48" />
  <img src="https://skillicons.dev/icons?i=numpy" height="48" />
  <img src="https://skillicons.dev/icons?i=matplotlib" height="48" />
  <img src="https://skillicons.dev/icons?i=streamlit" height="48" />
</p>

| Area | Tools |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Classification | Logistic Regression, Decision Tree, Random Forest |
| Clustering | K-Means |
| Deployment | Streamlit |
| Development | Jupyter Notebook |

## 🔬 Project Workflow

The project follows a structured Data Science lifecycle:

```text
       Raw E-Commerce Dataset
                 │
                 ▼
       Data Understanding
                 │
                 ▼
       Data Preprocessing
                 │
                 ▼
        Feature Engineering
                 │
                 ▼
 Exploratory Data Analysis (EDA)
                 │
                 ▼
       Statistical Analysis
                 │
                 ▼
       Machine Learning
          ┌──────┴──────┐
          ▼             ▼
     Classification  Clustering
          │             │
          ▼             ▼
    Model Evaluation  Segmentation
          │             │
          └──────┬──────┘
                 ▼
         Streamlit App
                 │
                 ▼
             NEXUS 🚀
```

### 🧪 Machine Learning Models

Three classification algorithms were evaluated:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

The project also uses K-Means clustering to explore differences between behavioural groups.

### 📊 Model Performance

The Random Forest model was selected based on comparative evaluation.

| Metric | Random Forest |
|---|---:|
| Test Accuracy | **71.78%** |
