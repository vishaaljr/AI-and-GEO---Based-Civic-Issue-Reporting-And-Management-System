# 🏙️ CityPulse - Citizen Issue Portal (Civic App)

**CityPulse** is a comprehensive civic engagement platform built as a Final Year Project. It bridges the gap between citizens and municipal authorities by streamlining the process of reporting, tracking, and resolving local civic issues (such as potholes, broken streetlights, or sanitation problems).

The platform consists of three main components working seamlessly together:
1. **Citizen Mobile App** (Flutter)
2. **Admin Dashboard** (React / Vite)
3. **Smart Backend System** (FastAPI with ML & AI integration)

---

## 🌟 Key Features

### Citizen Mobile App
- **Issue Reporting**: Capture photos of civic issues directly using the device camera.
- **Geolocation**: Automatic GPS coordinate extraction for accurate reporting.
- **Status Tracking**: Citizens can view the real-time status of their submitted complaints.

### Admin Dashboard
- **Interactive Map Interface**: Visualize reported issues on a map using Leaflet.
- **Analytics & Charts**: View resolution metrics and issue categorization statistics.
- **Neumorphic UI**: A modern, clean, and responsive user interface with slick animations (Framer Motion).
- **Issue Management**: Instantly update complaint statuses and notify users.

### Smart Backend System
- **Automated Issue Classification**: Utilizes **TensorFlow** and **OpenCV** to analyze images and categorize the type of problem.
- **AI-Powered Insights**: Integrates **Google Gemini** and **Groq** to analyze reports and generate intelligent summaries or actions.
- **Cloud Storage**: Secure image hosting using **Cloudinary**.
- **Database**: Robust data management natively hooked into **Supabase** (PostgreSQL).

---

## 🛠️ Tech Stack

### 📱 Mobile App (Civic-App)
- **Framework**: Flutter (Dart)
- **State Management**: Riverpod
- **Mapping**: flutter_map, latlong2
- **Hardware Integration**: geolocator, image_picker

### 💻 Admin Frontend (Admin frontend)
- **Library**: React 19 (built with Vite)
- **Styling/Animations**: Framer Motion, Vanilla CSS (Neumorphism)
- **Data Viz & Mapping**: Recharts, React-Leaflet
- **Routing**: React Router DOM

### ⚙️ Backend (backend)
- **Framework**: FastAPI (Python)
- **Database**: Supabase (PostgreSQL)
- **ML/AI**: TensorFlow, OpenCV, Google Generative AI, Groq
- **Image Processing**: Pillow, Cloudinary

---

## 🚀 Getting Started

### Prerequisites
Before running the application, ensure you have the following installed on your machine:
- **Node.js** (v18+) & **npm** (for the Admin frontend)
- **Python** (v3.9+) (for the Backend)
- **Flutter SDK** (for the Mobile App)
- **Git**

---

## 🔐 Environment Variables (.env) Setup

Proper environment configuration is critical to make the backend talk to the database, AI services, and cloud storage.

1. Navigate to the `backend` directory.
2. Create a file named `.env` (if it does not exist) or update the existing one.
3. Fill in the following secrets:

```env
# Supabase Configuration (Database & Auth)
SUPABASE_URL=https://your-supabase-project.supabase.co
SUPABASE_KEY=your-supabase-anon-key

# Generative AI APIs
GEMINI_API_KEY=your-google-gemini-api-key
GROQ_API_KEY=your-groq-api-key

# Cloudinary Integration (Image Storage)
CLOUD_NAME=your-cloudinary-cloud-name
CLOUD_API_KEY=your-cloudinary-api-key
CLOUD_API_SECRET=your-cloudinary-api-secret
```

> **IMPORTANT**: Never commit your real `.env` file to public version control (e.g., GitHub). Make sure `.env` is listed in your `.gitignore`. If you are handing this project in for a final year evaluation, safely provide these API keys to your evaluator or use test/development keys.

---

## ⚙️ Installation & Running the Project

### 1. Setting up the Backend
Run the backend first, as both the frontend and mobile apps depend on its APIs.

```bash
cd backend

# Create a virtual environment (recommended)
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the FastAPI server
uvicorn main:app --reload
```
The backend API will run on `http://127.0.0.1:8000`. You can test the API endpoints by visiting `http://127.0.0.1:8000/docs` (Swagger UI).

### 2. Setting up the Admin Frontend
Open a new terminal window to start the React dashboard.

```bash
cd "Admin frontend"

# Install Node modules
npm install

# Start the development server
npm run dev
```
The application will provide a local host URL (typically `http://localhost:5173/`).

### 3. Setting up the Mobile App (Civic-App)
Open another terminal to compile and run the Flutter application.

```bash
cd Civic-App

# Get all Flutter packages
flutter pub get

# Run on a connected device or emulator
flutter run
```

---

## 📂 Project Structure

```text
Civic app/
├── Admin frontend/         # React dashboard for administrators
│   ├── src/                # Components, Pages, and UI assets
│   ├── package.json        
│   └── vite.config.js      
├── backend/                # FastAPI backend & ML logic
│   ├── .env                # Environment variables (Credentials)
│   ├── requirements.txt    # Python dependencies
│   └── ...                 
└── Civic-App/              # Citizen Mobile application
    ├── lib/                # Flutter source code (Dart)
    ├── pubspec.yaml        # Flutter dependencies
    └── ...                 
```

---

## 🎯 Final Year Project Notes
- **Evaluation Demo**: Ensure that your Supabase instance is active and your API keys (Gemini, Groq, Cloudinary) have enough quota before live demonstrations.
- **Scalability**: The backend separation using APIs allows scaling the mobile app and dashboard independently.
- **AI Innovations**: Be prepared to explain how the ML classification (TensorFlow/OpenCV) parses civic issues versus how the LLMs (Gemini/Groq) handle contextual reasoning.

---
*Developed as a Final Year Project to build smarter, more responsive cities. 🌍*
