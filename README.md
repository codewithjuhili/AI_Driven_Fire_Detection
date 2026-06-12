# 🔥 AI Driven Fire Detection System

An intelligent real-time fire detection system built using **Flask**, **Python**, **OpenCV**, and **Computer Vision** to identify fire and smoke from a live camera feed. The application includes a secure **Admin Login System** and **Detection History Management** for monitoring past fire events.

## 🚀 Features

* 🔥 Real-time fire detection using OpenCV
* 📹 Live webcam monitoring
* 🚨 Automatic alarm and voice alert when fire is detected
* 👤 Secure Admin Login for authorized access
* 📜 Detection History dashboard
* 💾 Persistent storage of fire detection logs
* 🎨 Modern and responsive user interface
* 🛡️ Session-based authentication for admin pages
* 📊 Fire intensity classification (Low / Medium / High)
* ⚡ Fast and lightweight Flask backend

## 🛠️ Technologies Used

* Python
* Flask
* OpenCV
* NumPy
* HTML5
* CSS3
* JavaScript
* SQLite (for persistent detection history)
* Pyttsx3 (Voice Alerts)
* Playsound (Alarm Notifications)

## 📂 Project Structure

```text
AI_Driven_Fire_Detection/
│── static/
│   ├── admin.jpg
│   ├── fire_alarm.mp3
│── templates/
│   ├── index.html
│   ├── dashboard.html
│   ├── history.html
│   ├── login.html
│── utils/
│   └── detection.py
│── app.py
│── requirements.txt
│── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/codewithjuhili/AI_Driven_Fire_Detection.git
```

2. Navigate to the project folder:

```bash
cd AI_Driven_Fire_Detection
```

3. Create and activate a virtual environment:

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
python app.py
```

6. Open your browser and visit:

```
http://127.0.0.1:5000
```

## 🔐 Admin Panel

Only authenticated administrators can access the Detection History page.

Example default credentials (if configured):

* **Username:** `admin`
* **Password:** `admin123`

## 📸 Key Modules

* Home Page
* Dashboard
* Live Fire Detection
* Admin Authentication
* Detection History
* About Page
* Contact Page

## 🎯 Future Enhancements

* Email and SMS notifications
* WhatsApp emergency alerts
* IoT integration with fire suppression hardware
* Deep learning-based fire detection models (YOLO/SSD)
* Cloud database support
* Multi-camera monitoring
* Analytics dashboard with charts and reports

## 🤝 Contributing

Contributions, feature requests, and improvements are welcome. Feel free to fork the repository and submit a pull request.

## 📄 License

This project is intended for educational and research purposes. Customize the license according to your needs before production deployment.

## 👩‍💻 Developer

**Juhili Chandanshive**

GitHub: https://github.com/codewithjuhili

---

⭐ If you found this project useful, consider giving it a star on GitHub!
