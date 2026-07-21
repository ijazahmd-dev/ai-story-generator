# AI Story Generator

A full-stack web application that leverages artificial intelligence to generate creative stories. The application is built with a React frontend (powered by Vite) and a FastAPI backend, utilizing Supabase for data management and AI services from Google (Gemini) and Groq.

## 🚀 Tech Stack

### Frontend
- **Framework:** React 19
- **Build Tool:** Vite
- **Routing:** React Router
- **HTTP Client:** Axios

### Backend
- **Framework:** FastAPI (Python)
- **Database / Auth:** Supabase
- **AI Integrations:** Google GenAI (Gemini), Groq
- **Server:** Uvicorn

## 📁 Project Structure

```text
story-generator/
├── app/                  # FastAPI backend application
│   ├── api/              # API endpoints/routers
│   ├── core/             # Core configurations
│   ├── db/               # Database setup and queries
│   ├── schemas/          # Pydantic models for data validation
│   ├── services/         # Business logic and AI integrations
│   ├── utils/            # Utility functions
│   └── main.py           # FastAPI application entry point
├── frontend/             # React Vite frontend application
│   ├── src/              # Frontend source code
│   ├── package.json      # Frontend dependencies
│   └── vite.config.js    # Vite configuration
├── requirements.txt      # Backend Python dependencies
└── render.yaml           # Deployment configuration for Render
```

## ⚙️ Environment Variables

To run this project locally, you will need to configure environment variables for both the backend and frontend. **Do not commit your actual secrets to version control.**

### Backend (`/.env`)

Create a `.env` file in the root directory (where `requirements.txt` is located) and add the following variables. Replace the placeholder values with your actual credentials:

| Variable | Description | Example / Placeholder |
|----------|-------------|-----------------------|
| `SUPABASE_URL` | The URL of your Supabase project instance. | `https://your-project.supabase.co` |
| `SUPABASE_KEY` | The public anon key or service role key for Supabase. | `your_supabase_key_here` |
| `GEMINI_API_KEY` | API key for Google Gemini AI. | `your_gemini_api_key_here` |
| `GEMINI_MODEL` | The specific Gemini model to use. | `gemini-1.5-flash` |
| `GROQ_API_KEY` | API key for Groq AI services. | `your_groq_api_key_here` |

### Frontend (`/frontend/.env`)

Create a `.env` file in the `frontend` directory and add the following variable:

| Variable | Description | Example / Placeholder |
|----------|-------------|-----------------------|
| `VITE_API_BASE_URL` | The base URL of your FastAPI backend API. | `http://127.0.0.1:8000/api` |

*(Note: When deploying to platforms like Vercel or Render, ensure you add these environment variables in their respective environment variable settings dashboards.)*

## 🛠️ Setup & Installation

### 1. Clone the repository
```bash
git clone <repository-url>
cd story-generator
```

### 2. Backend Setup
Make sure you have Python installed.

```bash
# Create a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the backend server
fastapi dev app/main.py
# OR
uvicorn app.main:app --reload
```
The backend API will typically be available at `http://127.0.0.1:8000`.

### 3. Frontend Setup
Make sure you have Node.js installed.

```bash
# Navigate to the frontend directory
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```
The frontend will typically be available at `http://localhost:5173`.
