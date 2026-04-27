# NutriSense AI 🥗

NutriSense AI is a smart, AI-powered nutritional assistant designed to help you make healthier food choices. Built with FastAPI and powered by Google's Gemini LLM.

## 1. 🌟 Introduction & Project Value
NutriSense AI bridges the gap between what you are craving and what your body needs. It analyzes the meals you log and suggests healthier alternatives and habits tailored to you.

## 2. 🚀 Core Features
- **Meal Logging**: Instantly analyze logged meals and receive nutritional evaluation.
- **Healthy Swaps**: Craving junk food? Input what you want to eat, and NutriSense will provide a smart, healthier alternative.
- **Fast & Responsive UI**: A beautiful, premium, glass-morphism web interface giving instant AI response.

## 3. 🛠️ Technology Stack
- **Backend API**: FastAPI (Python 3.11)
- **AI Integration**: Google Gemini (`google-generativeai`)
- **Database**: SQLite with SQLAlchemy (Asynchronous)
- **Frontend**: HTML5, Vanilla JS, CSS3
- **DevOps**: Docker

## 4. 📋 Prerequisites
- Python 3.11+
- A Google Gemini API Key

## 5. ⚙️ Installation & Setup Guide

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/nutrisense-ai.git
   cd nutrisense-ai
   ```

2. **Set up virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Create a `.env` file in the root directory:
   ```env
   GEMINI_API_KEY=your_google_gemini_api_key_here
   ```

## 6. 📖 Usage & API Endpoints

**Start the server:**
```bash
uvicorn app.main:app --reload
```
The API will be available at `http://127.0.0.1:8000`. 
Open `frontend/index.html` in your browser to view the application UI.

**Important Endpoints:**
- `POST /meals/log`: Analyzes the provided meal string using AI.
- `POST /suggestions/healthy-swap`: Provides a healthier alternative to a craving.

Check out the interactive Swagger UI at `http://127.0.0.1:8000/docs`.

## 7. 🐳 Docker & Cloud Deployment

**Build the Docker image:**
```bash
docker build -t nutrisense-ai .
```

**Run the container:**
```bash
docker run -p 8000:8000 --env-file .env nutrisense-ai
```

The application is pre-configured and ready to be deployed on Google Cloud Run.

## 8. 🤝 Contributing & License
Contributions, issues, and feature requests are welcome! 
Distributed under the MIT License.
