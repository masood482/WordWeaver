# WordWeaver Backend

Django REST API backend for WordWeaver application.

## Running the Server

The backend runs on **port 8002** (to avoid conflicts with other services).

### Quick Start

```bash
# Using the startup script (recommended)
./start_server.sh

# Or manually
python manage.py runserver 8002
```

The API will be available at: `http://localhost:8002/api`

## Configuration

- **Port**: 8002
- **Frontend CORS**: Configured to accept requests from `localhost:3000`
- **Settings**: Uses `wordweaver.settings.development` by default
