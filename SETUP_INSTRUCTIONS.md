# Quick Setup Instructions

## Step 1: Navigate to Project Directory
```bash
cd ~/Desktop/notion-code
```

## Step 2: Install Redis (if not already installed)

### macOS:
```bash
brew install redis
```

### Ubuntu/Debian:
```bash
sudo apt-get install redis-server
```

## Step 3: Start Redis Server
```bash
redis-server
```
Leave this terminal window running.

## Step 4: Start Celery Worker (New Terminal)
```bash
cd ~/Desktop/notion-code
celery -A quiz_api worker --loglevel=info
```
Leave this terminal window running.

## Step 5: Start Django Development Server (New Terminal)
```bash
cd ~/Desktop/notion-code
python3 manage.py runserver
```

## Step 6: Access the Application

**API Root:**
```
http://localhost:8000/api/
```

**Django Admin:**
```
http://localhost:8000/admin/
```

Create a superuser first:
```bash
python3 manage.py createsuperuser
```

## Step 7: Test the API

### Using curl:

**1. List all quizzes:**
```bash
curl http://localhost:8000/api/quizzes/
```

**2. Get quiz details (ID=1):**
```bash
curl http://localhost:8000/api/quizzes/1/
```

**3. Start a quiz attempt:**
```bash
curl -X POST http://localhost:8000/api/attempts/ \
  -H "Content-Type: application/json" \
  -d '{"user": 1, "quiz": 1}'
```

**4. Submit answers (replace attempt ID):**
```bash
curl -X POST http://localhost:8000/api/attempts/1/submit/ \
  -H "Content-Type: application/json" \
  -d '{
    "answers": [
      {"question_id": 1, "selected_option_id": 2},
      {"question_id": 2, "selected_option_id": 7},
      {"question_id": 3, "selected_option_id": 10},
      {"question_id": 4, "selected_option_id": 14},
      {"question_id": 5, "selected_option_id": 18},
      {"question_id": 6, "selected_option_id": 22}
    ]
  }'
```

**5. View user statistics:**
```bash
curl http://localhost:8000/api/users/1/statistics/
```

### Using the Browsable API:

1. Open browser: `http://localhost:8000/api/`
2. Click through the API endpoints
3. Use the built-in forms to make requests

## Troubleshooting

### Redis Connection Error
If you see "Error 61 connecting to localhost:6379":
- Make sure Redis is running: `redis-server`
- Check Redis status: `redis-cli ping` (should return "PONG")

### Port Already in Use
If port 8000 is busy:
```bash
python3 manage.py runserver 8001
```

### Database Issues
Reset database:
```bash
rm db.sqlite3
python3 manage.py migrate
python3 manage.py seed_quizzes
```

## Running Tests

```bash
python3 manage.py test quizzes
```

Expected output: `Ran 15 tests in [time]s - OK`

## Project Components

1. **Django Server** (port 8000): Handles HTTP requests
2. **Redis** (port 6379): Message broker for Celery
3. **Celery Worker**: Processes async tasks (email notifications)

All three must be running for full functionality.

## Example Scenario

See the README.md file for a complete example scenario demonstrating the full quiz workflow from listing quizzes to receiving results.

## Additional Documentation

- `README.md` - Full project documentation
- `API_DOCUMENTATION.md` - Complete API reference
- Django Admin - Visual interface for data management
