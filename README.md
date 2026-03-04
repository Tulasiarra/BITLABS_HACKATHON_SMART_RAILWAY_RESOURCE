# 🚆 Smart Railway Resource Planning System

## 📌 Problem Overview
A data-driven system to optimize railway resources by predicting passenger demand and recommending better coach allocation.

## 🎯 Objectives
- Predict passenger demand
- Reduce overcrowding
- Improve resource utilization
- Enable proactive planning

## 🛠 Tech Stack
- Python
- Pandas
- Scikit-learn
- Streamlit
- Plotly

## ▶ How to Run

1. Generate Dataset
   python data_generator.py

2. Train Model
   python train_model.py

3. Run Dashboard
   streamlit run app.py

## 💡 Recommendation Logic
- >120% capacity → Add Special Train
- >90% capacity → Add Extra Coaches
- Otherwise → Resources sufficient