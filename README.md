# WordWeaver

A language processing application with Django backend and React frontend.

## Quick Start

### Backend (Django)
```bash
cd backend
./start_server.sh
```
Server runs on: `http://localhost:8002`

### Frontend (React + Vite)
```bash
cd frontend
npm run dev
```
Server runs on: `http://localhost:3000`

## Port Configuration

- **Backend API**: Port 8002 (`http://localhost:8002/api`)
- **Frontend**: Port 3000 (`http://localhost:3000`)

These ports are configured to avoid conflicts with other services.

## Project Structure

```
WordWeaver/
├── backend/          # Django REST API
│   ├── manage.py
│   ├── start_server.sh
│   └── wordweaver/   # Django project settings
├── frontend/         # React + TypeScript + Vite
│   ├── src/
│   └── vite.config.ts
└── requirements/     # Python dependencies
```
