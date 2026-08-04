# AI Health Assistant v1.0

An AI-powered health assistance web application built with **Python**, **Streamlit**, and the **Google Gemini API**.

> **Disclaimer:** This project is for educational and informational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. For serious or urgent health concerns, consult a qualified healthcare professional.

## 🚀 Features

- 🤖 AI-powered health assistance using Google Gemini
- 💬 Interactive conversational interface
- 🩺 Health-related guidance and information
- 📚 Organized application modules for different health-assistance tasks
- 🗄️ Local database support using SQLite
- 📄 Document/PDF-related functionality
- 🖥️ Streamlit-based web interface
- ⚙️ Modular Python project structure
- 🔐 Environment-based API key configuration

## 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **Google Gemini API**
- **SQLite**
- **PyPDF2**
- **HTML/CSS** through Streamlit components

## 📁 Project Structure

```text
AI-Health-Assistant-v1.0/
│
├── assets/              # Images and other application assets
├── config/              # Configuration files
├── data/                # Application data
├── database/            # Database-related code
├── modules/             # Core application modules
├── utils/               # Utility/helper functions
├── app.py               # Main Streamlit application
├── health_assistant.db  # SQLite database
├── requirements.txt     # Python dependencies
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/SupriyaMalakar007/AI-Health-Assistant-v1.0.git
cd AI-Health-Assistant-v1.0
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 API Configuration

This application uses the Google Gemini API.

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

**Never commit your API key to GitHub.**

Make sure `.env` is included in `.gitignore`.

## ▶️ Run the Application

Start the Streamlit application with:

```bash
streamlit run app.py
```

The application will normally be available at:

```text
http://localhost:8501
```

## 🗃️ Database

The project uses SQLite for local data storage.

The database file is:

```text
health_assistant.db
```

If the project includes database initialization functionality, run the corresponding initialization script before starting the application.

## 🔒 Security Notes

- Keep API keys and other secrets outside the source code.
- Do not upload `.env` files containing credentials.
- Do not expose private user health information.
- Validate AI-generated information before relying on it.
- This project should not be used as a replacement for professional medical care.

## ⚠️ Medical Disclaimer

AI-generated health information can be incomplete, inaccurate, or inappropriate for a specific individual.

**Do not use this application for emergency medical decisions.**

If you are experiencing a medical emergency, contact your local emergency service or seek immediate professional medical attention.

## 🎯 Version

**AI Health Assistant v1.0**

Initial public version of the project.

## 👨‍💻 Author

**Supriya Malakar**

GitHub: [@SupriyaMalakar007](https://github.com/SupriyaMalakar007)

## 📄 License

This project does not currently specify a license.

If you want others to legally reuse, modify, or distribute the code, consider adding an appropriate open-source license.
