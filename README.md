# 🎭 Face Recognition Attendance System

A Python-based Face Recognition Attendance System that detects and recognizes registered faces using a webcam and automatically records attendance in a CSV file.

---

## ✨ Features

- 📷 Real-time face detection using webcam
- 🧠 Face recognition using the `face_recognition` library
- 📝 Automatic attendance logging
- 📅 Saves name, date, and time in a CSV file
- ⚡ Fast and easy to use
- 💻 Built with Python and OpenCV

---

## 🛠️ Technologies Used

- Python 3
- OpenCV
- face_recognition
- NumPy
- CSV
- Datetime

---

## 📂 Project Structure

```
Face_Attendance/
│── Images/
│   ├── Manav.jpg
│   ├── Rahul.jpg
│   └── Priya.jpg
│
│── Attendance.csv
│── main.py
│── README.md
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/manavexists/face_recognition.git
```

Move into the project folder:

```bash
cd face_recognition
```

Install the required libraries:

```bash
pip install opencv-python
pip install face-recognition
pip install numpy
```

---

## ▶️ Usage

1. Add images of registered people to the **Images** folder.
2. Rename each image with the person's name.
3. Run the program:

```bash
python main.py
```

4. The webcam will start.
5. When a registered face is detected, attendance will automatically be saved to **Attendance.csv**.

---

## 📄 Attendance Format

```
Name,Time,Date
Manav,09:15:42,03-07-2026
Rahul,09:18:10,03-07-2026
```

---

## 📌 Future Improvements

- GUI Interface
- Database Integration
- Unknown Face Detection
- Email Notifications
- Multiple Camera Support
- Cloud Attendance Storage

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Manav Koli**

GitHub: https://github.com/manavexists
