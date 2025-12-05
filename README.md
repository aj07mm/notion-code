# AI Development Quiz App

A RESTful API for managing educational quizzes on AI software development concepts, including agent design, prompt engineering, and workflow automation. Built with Django REST Framework, featuring asynchronous email notifications via Celery.

## Features

- **Quiz Management**: Create, list, and retrieve quizzes with rich text content
- **Quiz Attempts**: Start quiz attempts and submit answers
- **Scoring & Feedback**: Automatic scoring with contextual performance feedback
- **User Progress**: Track user attempts and view aggregate statistics
- **Asynchronous Notifications**: Mock email service using Celery for quiz completion notifications
- **Admin Interface**: Django admin for easy data management
- **Production-Ready**: Comprehensive error handling, validation, and testing

## Technology Stack

- **Framework**: Django 6.0 & Django REST Framework 3.16
- **Database**: SQLite (easily configurable for PostgreSQL/MySQL)
- **Async Processing**: Celery 5.6 with Redis broker
- **Testing**: Django TestCase & APITestCase
- **Python**: 3.13

## Architecture Decisions

### Asynchronous Communication
- **Pattern**: Task queue with Celery + Redis
- **Rationale**: Decouples email sending from quiz submission for reliability
- **Fault Tolerance**: Quiz submissions never fail due to email service issues
- **Retry Logic**: Automatic retries (max 3) with exponential backoff
- **Status Tracking**: EmailNotification model tracks delivery status

### Data Modeling
- Custom User model for flexibility
- Normalized schema with proper relationships
- Automatic scoring calculation via model methods
- Unique constraint on attempt-question answers to prevent duplicates

### API Design
- RESTful endpoints following Django REST Framework conventions
- Different serializers for list/detail/create operations
- Correct answers hidden in quiz detail endpoint (security)
- Comprehensive validation and error messages

### Production-Ready Practices
- **Error Handling**: Try-catch blocks with graceful degradation
- **Validation**: Input validation at serializer and model levels
- **Testing**: 15 unit tests covering core business logic
- **Documentation**: Inline comments and comprehensive README
- **Security**: Input sanitization, email validation
- **Scalability**: Stateless API design, database indexes on foreign keys

## Installation & Setup

### Prerequisites
- Python 3.13+
- Redis (for Celery)

### 1. Install Dependencies
```bash
cd ~/Desktop/notion-code
pip3 install -r requirements.txt
```

### 2. Run Migrations
```bash
python3 manage.py migrate
```

### 3. Seed Database
```bash
python3 manage.py seed_quizzes
```

This creates 3 quizzes:
- Agent Fundamentals (6 questions)
- Prompt Engineering (7 questions)
- Workflow Automation with AI (6 questions)

### 4. Create Admin User (Optional)
```bash
python3 manage.py createsuperuser
```

### 5. Start Redis (for async tasks)
```bash
redis-server
```

### 6. Start Celery Worker
```bash
cd ~/Desktop/notion-code
celery -A quiz_api worker --loglevel=info
```

### 7. Start Development Server
```bash
python3 manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### Quiz Management

#### List All Quizzes
```http
GET /api/quizzes/
```

Response:
```json
[
  {
    "id": 1,
    "title": "Agent Fundamentals",
    "description": "Test your understanding...",
    "question_count": 6,
    "created_at": "2025-12-05T10:00:00Z"
  }
]
```

#### Get Quiz Details
```http
GET /api/quizzes/{id}/
```

Returns full quiz with questions and options (correct answers hidden).

#### Create New Quiz
```http
POST /api/quizzes/
Content-Type: application/json

{
  "title": "New Quiz",
  "description": "Quiz description",
  "questions": [
    {
      "text": "Question text",
      "explanation": "Explanation text",
      "order": 1,
      "options": [
        {
          "text": "Option 1",
          "is_correct": true,
          "order": 1
        },
        {
          "text": "Option 2",
          "is_correct": false,
          "order": 2
        }
      ]
    }
  ]
}
```

### Quiz Attempts

#### Start New Attempt
```http
POST /api/attempts/
Content-Type: application/json

{
  "user": 1,
  "quiz": 1
}
```

#### Submit Answers
```http
POST /api/attempts/{id}/submit/
Content-Type: application/json

{
  "answers": [
    {
      "question_id": 1,
      "selected_option_id": 2
    },
    {
      "question_id": 2,
      "selected_option_id": 5
    }
  ]
}
```

Response includes:
- Score and percentage
- Contextual feedback
- Question-by-question breakdown with explanations
- Triggers async email notification

#### Get Attempt Details
```http
GET /api/attempts/{id}/
```

### User Management

#### Create User
```http
POST /api/users/
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com"
}
```

#### Get User's Attempts
```http
GET /api/users/{id}/attempts/
```

#### Get User Statistics
```http
GET /api/users/{id}/statistics/
```

Returns:
- Total attempts
- Completed attempts
- Average score
- Average percentage

## Asynchronous Email Notifications

### Implementation Details

When a quiz is completed:
1. Attempt is marked as completed with score
2. Email task is queued asynchronously (2-second delay)
3. Quiz submission returns immediately
4. Celery worker processes the email task
5. Mock email service simulates 90% success rate
6. Failed emails are retried (max 3 attempts)
7. EmailNotification model tracks status

### Mock Email Service

The email service is mocked to simulate:
- 90% success rate
- Retry logic with exponential backoff
- Status tracking (pending, sent, failed)
- Error message logging

### Viewing Email Status

Email notifications can be viewed in Django Admin at `/admin/quizzes/emailnotification/`

## Testing

### Run All Tests
```bash
python3 manage.py test quizzes
```

### Test Coverage
- Quiz model functionality
- Attempt scoring logic (all correct, partial, all wrong)
- Feedback generation (high/medium/low scores)
- Answer auto-marking
- API endpoints (list, retrieve, create, submit)
- User statistics calculation

All 15 tests pass successfully.

## Admin Interface

Access at `http://localhost:8000/admin/`

Features:
- Manage quizzes, questions, and options
- View user attempts and answers
- Monitor email notification status
- Inline editing for related models

## Project Structure

```
notion-code/
├── quiz_api/              # Project settings
│   ├── __init__.py
│   ├── settings.py        # Django settings
│   ├── celery.py          # Celery configuration
│   ├── urls.py            # URL routing
│   └── wsgi.py
├── quizzes/               # Main app
│   ├── models.py          # Data models
│   ├── serializers.py     # DRF serializers
│   ├── views.py           # API views
│   ├── tasks.py           # Celery tasks
│   ├── urls.py            # App URLs
│   ├── admin.py           # Admin interface
│   ├── tests.py           # Unit tests
│   └── management/
│       └── commands/
│           └── seed_quizzes.py  # Database seeding
├── manage.py
├── db.sqlite3
└── README.md
```

## Design Patterns & Best Practices

### Separation of Concerns
- Models handle data and business logic
- Serializers handle data transformation
- Views handle request/response logic
- Tasks handle async operations

### Error Handling
- Comprehensive validation in serializers
- Try-catch blocks in views and tasks
- Graceful degradation (quiz submission never fails)
- Meaningful error messages

### Security
- Email validation
- Input sanitization
- Correct answers hidden in quiz detail endpoint
- CSRF protection enabled
- Query parameterization (SQL injection prevention)

### Scalability
- Stateless API design
- Database indexes on foreign keys
- Async processing for long-running tasks
- Connection pooling ready (in production settings)

### Code Quality
- Type hints via model field definitions
- Comprehensive docstrings
- Consistent naming conventions
- DRY principles

## Performance Considerations

- **Database**: Indexes on foreign keys, select_related/prefetch_related for N+1 prevention
- **API**: Pagination enabled (10 items per page)
- **Caching**: Ready for Redis caching layer (cache quiz details, user stats)
- **Async**: Email processing doesn't block API responses

## Trade-offs & Decisions

### SQLite vs PostgreSQL
- **Chose**: SQLite for development simplicity
- **Production**: Easy migration to PostgreSQL (change settings.DATABASES)

### Celery vs Django Background Tasks
- **Chose**: Celery for robust retry logic and monitoring
- **Trade-off**: Requires Redis, but provides production-grade async processing

### Custom User Model vs Django Auth
- **Chose**: Custom User model for flexibility
- **Rationale**: Simple requirements (name, email), no authentication needed

### Rich Text vs Plain Text
- **Chose**: TextField for rich text support
- **Future**: Can integrate CKEditor or similar for WYSIWYG editing

## Future Enhancements

- **Authentication**: Add JWT authentication for users
- **Caching**: Implement Redis caching for frequently accessed quizzes
- **Real Email**: Integrate SendGrid/AWS SES for actual email sending
- **Analytics**: Add detailed analytics dashboard
- **Webhooks**: Support webhook notifications for quiz completion
- **Rate Limiting**: Add throttling for API endpoints
- **API Versioning**: Implement versioned API (v1, v2)

## Monitoring & Debugging

### Celery Monitoring
```bash
# View task status
celery -A quiz_api inspect active

# View registered tasks
celery -A quiz_api inspect registered
```

### Django Shell
```bash
python3 manage.py shell

# Test email task
from quizzes.tasks import send_quiz_completion_email
result = send_quiz_completion_email.delay(1)
```

## License

This project is for educational purposes.

## Contact

For questions or issues, please contact the development team.
