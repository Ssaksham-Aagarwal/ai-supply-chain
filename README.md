# AI Supply Chain Traceability System

## 📌 Overview
This project is an AI-based system that tracks products across the entire supply chain lifecycle. It ensures transparency, authenticity, and fraud detection.

---

## 🎯 Problem Statement
Modern supply chains suffer from:
- Lack of visibility
- Counterfeit products
- Fragmented data
- Low consumer trust

---

## 🚀 Solution
This system provides:
- End-to-end product tracking
- Real-time updates
- AI-based anomaly detection
- Consumer transparency via dashboard

---

## 🧠 Features
- 🔍 Track product journey (manufacturer → distributor → retailer)
- 🧠 Detect anomalies using Machine Learning
- 📊 Centralized data tracking
- 📱 User-friendly interface
- ⚡ Near real-time updates

---

## 🏗️ Architecture

Frontend → React  
Backend → Flask (Python API)  
AI Engine → Scikit-learn (Isolation Forest)  
Database → PostgreSQL  

---

## 🔄 Workflow

1. Manufacturer creates product
2. Each stakeholder updates product location
3. System logs history
4. AI detects suspicious patterns
5. User tracks product using ID

---

## 📦 API Endpoints

### Create Product
POST /product

### Update Product
POST /product/{id}/update

### Get Product
GET /product/{id}

### Detect Anomaly
GET /detect/{id}

---

## 🧪 Example Use Case

User enters product ID →  
System shows:
- Origin
- Movement history
- Authenticity status

---

## 🛠️ Tech Stack
- Python (Flask)
- React.js
- Scikit-learn
- PostgreSQL

---

## 📄 Setup
See INSTALL.md

---

## 📌 Future Improvements
- QR Code integration
- Blockchain for immutability
- Authentication system
- Cloud deployment

---

## 👨‍💻 Author
Your Name