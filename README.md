# Weather AI Assistant (Full Stack)

A minimal full-stack application with a React frontend and FastAPI backend, integrating LangChain and OpenRouter for an AI assistant with weather tool capabilities.

## Structure

- `backend/`: FastAPI application (Python)
- `frontend/`: React application (JavaScript + Vite)

## Prerequisites

- Python 3.8+
- Node.js & npm (for frontend)
- OpenRouter API Key

## Setup & Running

### 1. Backend

Navigate to the backend directory:
```bash
cd backend
```

Create a virtual environment (optional) and install dependencies:
```bash
pip install -r requirements.txt
```

Configure Environment:
- Rename `.env.example` to `.env`
- Add your OpenRouter API Key in `.env`: `OPENROUTER_API_KEY=sk-or-...`

Run the server:
```bash
uvicorn main:app --reload
```
The API will be available at `http://localhost:8000`.

### 2. Frontend

Navigate to the frontend directory:
```bash
cd frontend
```

Install dependencies:
```bash
npm install
```

Run the development server:
```bash
npm run dev
```
Access the app at `http://localhost:5173` (or the port shown in terminal).

## Usage

1. Open the frontend in your browser.
2. Type a message like "What is the weather in London?"
3. Click "Send".
4. The AI will respond with real-time weather data.

## Features

- **Agentic AI**: Uses LangChain to decide when to call the weather tool.
- **Real-time Weather**: Fetches data from Open-Meteo API.
- **Clean UI**: Simple React interface.
