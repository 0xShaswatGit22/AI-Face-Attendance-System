# 🤖 AI Face Attendance System

A **modern AI-powered attendance system** built using **Computer Vision and Deep Learning**.
This project automatically registers users and marks attendance using **real-time face recognition**.

---

# 🚀 Features

✅ Real-time **face recognition** using webcam
✅ **Register new users** with face images
✅ Automatic **attendance logging**
✅ **Modern GUI interface** with CustomTkinter
✅ Uses **DeepFace (ArcFace model)** for high accuracy
✅ Lightweight and easy to run locally

---

# 🧠 Technologies Used

| Technology       | Purpose                           |
| ---------------- | --------------------------------- |
| 🐍 Python        | Core programming language         |
| 👁 OpenCV        | Webcam capture & image processing |
| 🧠 DeepFace      | Face recognition (ArcFace model)  |
| 🎨 CustomTkinter | Modern GUI                        |
| 📊 Pandas        | Attendance data handling          |
| 📦 NumPy         | Numerical operations              |

---

# 📂 Project Structure

```
AI-Face-Attendance-System
│
├── dataset/             # Stored face images
│
├── register.py          # Register new user faces
├── recognize.py         # Face recognition & attendance
├── gui.py               # Main GUI interface
│
├── attendance.csv       # Attendance records
└── README.md
```

---

# ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/AI-Face-Attendance-System.git
cd AI-Face-Attendance-System
```

### 2️⃣ Install dependencies

```bash
pip install opencv-python
pip install deepface
pip install customtkinter
pip install pandas
pip install numpy
pip install pillow
```

---

# ▶️ Running the Project

Start the GUI:

```bash
python3 gui.py
```

You will see the interface:

```
AI Face Attendance

[ Register New User ]
[ Mark Attendance ]
```

---

# 📸 Register a New User

1️⃣ Click **Register New User**
2️⃣ Enter the user name in terminal
3️⃣ Press **S** to capture images
4️⃣ Face images will be stored inside `dataset/`

Example:

```
dataset/
   └── John_Doe
       ├── 0.jpg
       ├── 1.jpg
       ├── 2.jpg
```

---

# 🎯 Mark Attendance

1️⃣ Click **Mark Attendance**
2️⃣ Stand in front of the webcam
3️⃣ The system detects your face
4️⃣ Attendance is automatically recorded

---

# 📊 Attendance Output

Attendance is saved in:

```
attendance.csv
```

Example:

```
Name,Time
Shaswat,10:21:33
John,10:25:12
```

---

# 🧪 How It Works

The pipeline:

```
Camera
   ↓
Face Detection
   ↓
Face Embedding (ArcFace)
   ↓
Face Matching
   ↓
Attendance Logging
```

---

# 🔮 Future Improvements

Planned upgrades:

✨ YOLOv8 face detection
✨ Anti-spoofing (blink detection)
✨ SQLite database instead of CSV
✨ Web dashboard for attendance analytics
✨ Multi-camera support
✨ Cloud database integration

---

# 📷 Example Workflow

1️⃣ Register new user
2️⃣ Capture face images
3️⃣ Start recognition
4️⃣ Attendance marked automatically

---

# 👨‍💻 Author

**Shaswat**

AI / Robotics / Computer Vision Enthusiast

---

# ⭐ Support

If you like this project:

⭐ Star the repository
🍴 Fork the project
🚀 Contribute improvements

---

# 📜 License

This project is licensed under the **MIT License**.
