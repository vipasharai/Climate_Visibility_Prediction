# 🌍 Climate Visibility Prediction System

A professional End-to-End Machine Learning project developed as part of the MCA (Data Science) curriculum. This system predicts atmospheric visibility based on environmental factors and is deployed using modern cloud-native technologies.

## 🚀 Live Demo
The application is currently hosted on **AWS EC2**:
🔗 [View Live Project](https://climate-visibility-prediction-1-4vvf.onrender.com)

## 🛠️ Tech Stack
- **Frontend:** HTML5, CSS3, Jinja2
- **Backend:** FastAPI (Python)
- **Machine Learning:** Scikit-learn (Random Forest Regressor)
- **Database:** MongoDB Atlas
- **DevOps:** Docker, AWS EC2

## 📋 Features
- **Real-time Prediction:** Get visibility forecasts instantly based on temperature, humidity, and wind speed.
- **Cloud Infrastructure:** Fully containerized using Docker for platform-independent execution.
- **Data Persistence:** Automatically logs every prediction into a MongoDB cluster.
- **Responsive UI:** Clean and simple web interface for end-users.

## 🏗️ Architecture
The system follows a containerized microservice architecture:
1. User inputs weather data.
2. FastAPI processes the request and runs the ML inference.
3. Results are displayed on the UI and saved to MongoDB.
4. The entire stack is managed within a Docker container on an AWS Ubuntu instance.

## 📂 Project Structure
```text
├── Notebooks/          # Data Analysis & Model Training
├── model/              # Saved .pkl model files
├── templates/          # HTML Frontend files
├── app.py              # FastAPI Backend logic
├── requirements.txt    # Project dependencies
└── Dockerfile          # Container configuration
