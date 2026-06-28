# 🚦 Smart Traffic Management System

A smart city traffic monitoring and control platform that helps traffic authorities and citizens monitor congestion, analyze junction traffic, receive real-time alerts, and optimize route planning.

---

## 📌 Project Overview

Urban traffic congestion causes delays, fuel wastage, and emergency response issues.  
This project provides a centralized platform to:

- Monitor traffic at multiple junctions
- Detect congestion levels
- Visualize traffic analytics
- Send real-time alerts
- Recommend alternate routes
- Assist traffic authorities in better decision making

---

## ✨ Features

### 👤 Role-Based Access
- Traffic Authority Dashboard
- Public/User Dashboard

### 🏙️ Multi-City Support
Users first select a city, then choose a junction to monitor.

Supported cities include:
- Visakhapatnam
- Vijayawada
- Guntur
- Tirupati
- Nellore
- Kurnool
- Rajahmundry
- Kakinada
- Kadapa
- Anantapur

---

### 📍 Junction Selection
Each city contains multiple junctions with:
- Junction Name
- Latitude
- Longitude
- Traffic Metadata

---

### 🗺️ Interactive Map
- Map-based junction visualization
- Click markers to select junction
- Location-aware traffic monitoring

---

### 🚗 Real-Time Traffic Monitoring
Monitor:
- Vehicle Count
- Waiting Time
- Congestion Level

Traffic is classified as:
- 🟢 Low
- 🟡 Medium
- 🔴 High

---

### 📊 Traffic Analytics Dashboard
Visual insights using charts:
- Traffic volume analysis
- Junction-wise comparison
- Waiting time analysis
- System efficiency metrics

---

### 📧 Smart Email Alerts
Automatic email alerts for:
- Heavy congestion
- Traffic anomalies
- Critical delays

Example alert:

```text
Smart Traffic Alert
Heavy traffic detected at Benz Circle
Time: 14:35:22
```

---

### 🛣️ Route Recommendation
Suggests alternate routes to reduce congestion and improve travel time.

---

### 🔊 Voice Assistant
Provides spoken traffic updates for accessibility and hands-free usage.

Example:
> Heavy congestion detected at Benz Circle. Please use alternate routes.

---

## 🛠 Tech Stack

### Backend
- Python
- Flask

### Frontend
- HTML
- CSS
- JavaScript
- Jinja Templates

### Visualization
- Chart.js

### Maps
- Leaflet.js
- OpenStreetMap

### Data Storage
- CSV Files

### Notifications
- SMTP Email Alerts

---

## 📂 Project Structure

```bash
Smart Traffic Management/
│
├── app.py
├── requirements.txt
│
├── data/
│   ├── traffic_data.csv
│   └── city_junctions.csv
│
├── services/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── templates/
    ├── index.html
    ├── login.html
    ├── select_city.html
    ├── select_junction.html
    ├── admin/
    └── user/
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/smart-traffic-management.git
cd smart-traffic-management
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows:
```bash
venv\Scripts\activate
```

Linux / Mac:
```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```python app

---

## ▶️ Run Project

```bash
python app.py
```

Visit:

```text
http://127.0.0.1:5000
```

---

## Future Enhancements

Planned improvements:
- AI-based adaptive signal timing
- Emergency vehicle prioritization
- Accident detection
- Weather-aware traffic prediction
- Machine learning congestion forecasting
- Computer vision vehicle counting using CCTV
- Graph-based route optimization (Dijkstra / A*)

---

## Academic Relevance

This project demonstrates concepts from:
- Smart City Solutions
- Web Development
- Data Visualization
- Traffic Analytics
- Real-Time Monitoring Systems
- Human-Computer Interaction

---

## 👩‍💻 Developer

**Veda sri Kalla**  
B.Tech , IIT Dhanbad  

GitHub: https://github.com/vedasiri

---

## ⭐ Support

If you found this project useful, consider giving it a star ⭐