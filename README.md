# 🛡️ Web Application for DoS Attack Detection Using Machine Learning

> A Machine Learning based Flask web application that detects **Denial of Service (DoS) attacks** using the **NSL-KDD dataset** and a **Random Forest Classifier**.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-green)
![Dataset](https://img.shields.io/badge/Dataset-NSL--KDD-orange)

---

# 📌 Project Overview

Denial of Service (DoS) attacks overwhelm a server with excessive requests, making services unavailable to legitimate users.

This project implements a Machine Learning-based detection system that classifies network traffic as either **Normal Traffic** or **DoS Attack**. The trained model is deployed using **Flask**, allowing users to enter network traffic parameters through a simple web interface and receive predictions instantly.

---

# ✨ Features

- 🚀 Machine Learning based DoS Detection
- 🌐 Flask Web Application
- 🤖 Random Forest Classifier
- 📊 NSL-KDD Dataset
- ⚡ Real-Time Prediction
- 🎨 Clean and Responsive User Interface
- 🔒 Feature Encoding and Scaling
- 📈 Fast and Accurate Classification

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Flask | Web Framework |
| HTML5 | Frontend |
| CSS3 | Styling |
| Scikit-learn | Machine Learning |
| Pandas | Data Processing |
| NumPy | Numerical Computing |
| Pickle | Model Serialization |

---

# 📂 Dataset

This project uses the **NSL-KDD Dataset**, an improved version of the KDD Cup 1999 intrusion detection dataset.

### Dataset Files

- KDDTrain+
- KDDTest+

### Selected Features

- Duration
- Protocol Type
- Service
- Connection Status (Flag)
- Client Data Sent (Source Bytes)
- Server Data Returned (Destination Bytes)

### Target Classes

- ✅ Normal Traffic
- 🚨 DoS Attack

---

# 🧠 Machine Learning Workflow

1. Data Collection
2. Data Preprocessing
3. Feature Selection
4. Label Encoding
5. Feature Scaling
6. Model Training using Random Forest
7. Model Evaluation
8. Flask Deployment

---

# 🔄 System Workflow

```text
User Input
     │
     ▼
Flask Web Application
     │
     ▼
Label Encoding
     │
     ▼
Feature Scaling
     │
     ▼
Random Forest Model
     │
     ▼
Prediction
     │
     ▼
Display Result
```

---

# 📸 Project Screenshots

## 🏠 Home Page

![Home Page](Screenshots/Home%20page.png)

---

## ✅ Normal Traffic Detection

![Normal Traffic](Screenshots/Normal.png)

---

## 🚨 DoS Attack Detection

![Attack Detected](Screenshots/Attack%20Detected.png)

---

# 📁 Project Structure

```text
DoS-Attack-Detection/
│
├── app.py
├── requirements.txt
├── README.md
│
├── dataset/
│   ├── KDDTrain+
│   └── KDDTest+
│
├── model/
│   ├── dos_model.pkl
│   ├── scaler.pkl
│   ├── le_protocol.pkl
│   ├── le_service.pkl
│   └── le_flag.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── Screenshots/
│   ├── Home page.png
│   ├── Normal.png
│   └── Attack Detected.png
│
└── requirements.txt
```

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/DoS-Attack-Detection.git
cd DoS-Attack-Detection
```

---

## 2️⃣ Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Run the Flask Application

```bash
python app.py
```

---

## 4️⃣ Open in Browser

```
http://127.0.0.1:5000
```

---

# 📊 Machine Learning Model

| Property | Value |
|----------|-------|
| Algorithm | Random Forest Classifier |
| Dataset | NSL-KDD |
| Problem Type | Binary Classification |
| Classes | Normal / DoS Attack |
| Preprocessing | Label Encoding + Standard Scaling |

---

# 🎯 Advantages

- Detects DoS attacks quickly
- Easy-to-use web interface
- Lightweight and fast prediction
- Suitable for academic learning
- Easily extendable to real-time systems

---

# 🚀 Future Enhancements

- Live Network Packet Capture
- Real-Time Traffic Monitoring
- Deep Learning Models
- Detection of Multiple Attack Types
- Cloud Deployment (AWS)
- Interactive Analytics Dashboard

---

# 👨‍💻 Author

**Vivek Patil**

B.Tech in Artificial Intelligence & Machine Learning

---

# 🙏 Acknowledgement

This project was developed as part of an academic cybersecurity learning project to understand intrusion detection systems and the practical deployment of machine learning models using Flask.

---

# 📜 License

This project is licensed under the MIT License.

---

⭐ If you like this project, don't forget to **Star** this repository.