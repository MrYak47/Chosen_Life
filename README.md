# Chosen Life - A Choose Your Own Adventure Story Game

An interactive story game built with FastAPI backend and React frontend.

## Project Structure

```
Chosen Life/
├── backend/          # FastAPI backend
│   ├── app/         # Application code
│   ├── requirements.txt
│   ├── .env
│   └── main.py      # (to be created)
├── frontend/        # React frontend
│   ├── src/        # React components and pages
│   ├── public/      # Static files
│   ├── package.json
│   └── .env.local
└── README.md
```

## Getting Started

### Backend Setup

1. Navigate to the backend folder:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure your `.env` file with your settings

5. Run the server:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend folder:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Configure `.env.local` with API URL

4. Start the development server:
   ```bash
   npm start
   ```

## Technology Stack

- **Backend**: FastAPI, SQLAlchemy, Pydantic
- **Frontend**: React, React Router, Axios

## Features (To Be Implemented)

- Interactive story branching system
- User progress tracking
- Multiple story paths
- Character progression
