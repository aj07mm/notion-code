# API Documentation

## Base URL
```
http://localhost:8000/api/
```

## API Endpoints Reference

### 1. Quiz Management

#### 1.1 List All Quizzes
Retrieve all available quizzes with basic information.

**Endpoint:** `GET /api/quizzes/`

**Response:**
```json
[
  {
    "id": 1,
    "title": "Agent Fundamentals",
    "description": "Test your understanding of AI agent architecture...",
    "question_count": 6,
    "created_at": "2025-12-05T10:00:00Z"
  },
  {
    "id": 2,
    "title": "Prompt Engineering",
    "description": "Master the art and science of crafting effective prompts...",
    "question_count": 7,
    "created_at": "2025-12-05T10:00:00Z"
  }
]
```

**Status Codes:**
- `200 OK` - Success

---

#### 1.2 Get Quiz Details
Retrieve full quiz details including all questions and options (correct answers are NOT included).

**Endpoint:** `GET /api/quizzes/{id}/`

**Path Parameters:**
- `id` (integer) - Quiz ID

**Response:**
```json
{
  "id": 1,
  "title": "Agent Fundamentals",
  "description": "Test your understanding...",
  "questions": [
    {
      "id": 1,
      "text": "What is the primary role of an AI agent?",
      "options": [
        {
          "id": 1,
          "text": "To store data in databases",
          "order": 1
        },
        {
          "id": 2,
          "text": "To autonomously perceive and act on its environment",
          "order": 2
        }
      ],
      "order": 1
    }
  ],
  "question_count": 6,
  "created_at": "2025-12-05T10:00:00Z"
}
```

**Status Codes:**
- `200 OK` - Success
- `404 Not Found` - Quiz not found

**Notes:**
- Correct answers are intentionally hidden for security
- Options do NOT include `is_correct` field

---

#### 1.3 Create New Quiz
Create a new quiz with questions and options.

**Endpoint:** `POST /api/quizzes/`

**Request Body:**
```json
{
  "title": "Advanced AI Concepts",
  "description": "Test your knowledge of advanced AI topics",
  "questions": [
    {
      "text": "What is reinforcement learning?",
      "explanation": "Reinforcement learning is a type of machine learning...",
      "order": 1,
      "options": [
        {
          "text": "Learning through rewards and penalties",
          "is_correct": true,
          "order": 1
        },
        {
          "text": "Learning from labeled datasets",
          "is_correct": false,
          "order": 2
        },
        {
          "text": "Learning without any data",
          "is_correct": false,
          "order": 3
        }
      ]
    }
  ]
}
```

**Response:**
```json
{
  "id": 4,
  "title": "Advanced AI Concepts",
  "description": "Test your knowledge of advanced AI topics",
  "questions": [...],
  "question_count": 1,
  "created_at": "2025-12-05T15:30:00Z"
}
```

**Status Codes:**
- `201 Created` - Quiz created successfully
- `400 Bad Request` - Validation error

---

### 2. User Management

#### 2.1 Create User
Register a new user in the system.

**Endpoint:** `POST /api/users/`

**Request Body:**
```json
{
  "name": "Jane Smith",
  "email": "jane.smith@example.com"
}
```

**Response:**
```json
{
  "id": 2,
  "name": "Jane Smith",
  "email": "jane.smith@example.com",
  "created_at": "2025-12-05T15:30:00Z"
}
```

**Status Codes:**
- `201 Created` - User created successfully
- `400 Bad Request` - Validation error (e.g., duplicate email)

---

#### 2.2 Get User Details
Retrieve user information.

**Endpoint:** `GET /api/users/{id}/`

**Path Parameters:**
- `id` (integer) - User ID

**Response:**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "created_at": "2025-12-05T10:00:00Z"
}
```

**Status Codes:**
- `200 OK` - Success
- `404 Not Found` - User not found

---

#### 2.3 Get User's Quiz Attempts
Retrieve all quiz attempts for a specific user.

**Endpoint:** `GET /api/users/{id}/attempts/`

**Path Parameters:**
- `id` (integer) - User ID

**Response:**
```json
[
  {
    "id": 1,
    "quiz_title": "Agent Fundamentals",
    "status": "completed",
    "score": 5,
    "total_questions": 6,
    "percentage": "83.33",
    "started_at": "2025-12-05T10:00:00Z",
    "completed_at": "2025-12-05T10:15:00Z"
  },
  {
    "id": 2,
    "quiz_title": "Prompt Engineering",
    "status": "in_progress",
    "score": null,
    "total_questions": 0,
    "percentage": null,
    "started_at": "2025-12-05T11:00:00Z",
    "completed_at": null
  }
]
```

**Status Codes:**
- `200 OK` - Success
- `404 Not Found` - User not found

---

#### 2.4 Get User Statistics
Retrieve aggregate statistics for a user.

**Endpoint:** `GET /api/users/{id}/statistics/`

**Path Parameters:**
- `id` (integer) - User ID

**Response:**
```json
{
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "created_at": "2025-12-05T10:00:00Z"
  },
  "total_attempts": 5,
  "completed_attempts": 5,
  "average_score": 4.6,
  "average_percentage": 76.67
}
```

**Status Codes:**
- `200 OK` - Success
- `404 Not Found` - User not found

**Notes:**
- Statistics only include completed attempts
- Averages are rounded to 2 decimal places

---

### 3. Quiz Attempts

#### 3.1 Start New Quiz Attempt
Initiate a new quiz attempt for a user.

**Endpoint:** `POST /api/attempts/`

**Request Body:**
```json
{
  "user": 1,
  "quiz": 1
}
```

**Response:**
```json
{
  "id": 5,
  "user": 1,
  "quiz": 1,
  "quiz_details": {
    "id": 1,
    "title": "Agent Fundamentals",
    "description": "Test your understanding...",
    "questions": [
      {
        "id": 1,
        "text": "What is the primary role of an AI agent?",
        "options": [
          {
            "id": 1,
            "text": "To store data in databases",
            "order": 1
          },
          {
            "id": 2,
            "text": "To autonomously perceive and act on its environment",
            "order": 2
          }
        ],
        "order": 1
      }
    ],
    "question_count": 6,
    "created_at": "2025-12-05T10:00:00Z"
  },
  "status": "in_progress",
  "started_at": "2025-12-05T15:30:00Z"
}
```

**Status Codes:**
- `201 Created` - Attempt created successfully
- `400 Bad Request` - Validation error (invalid user or quiz ID)

**Notes:**
- Creates a new attempt in `in_progress` status
- Returns full quiz details for convenience
- Multiple attempts can be created for the same user/quiz combination

---

#### 3.2 Submit Quiz Answers
Submit answers for a quiz attempt and receive results.

**Endpoint:** `POST /api/attempts/{id}/submit/`

**Path Parameters:**
- `id` (integer) - Attempt ID

**Request Body:**
```json
{
  "answers": [
    {
      "question_id": 1,
      "selected_option_id": 2
    },
    {
      "question_id": 2,
      "selected_option_id": 7
    },
    {
      "question_id": 3,
      "selected_option_id": 10
    }
  ]
}
```

**Response:**
```json
{
  "id": 5,
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "created_at": "2025-12-05T10:00:00Z"
  },
  "quiz": {
    "id": 1,
    "title": "Agent Fundamentals",
    "description": "Test your understanding...",
    "question_count": 6,
    "created_at": "2025-12-05T10:00:00Z"
  },
  "status": "completed",
  "score": 5,
  "total_questions": 6,
  "percentage": "83.33",
  "feedback": "Excellent work! You have a strong understanding of AI development concepts.",
  "started_at": "2025-12-05T15:30:00Z",
  "completed_at": "2025-12-05T15:45:00Z",
  "answers": [
    {
      "id": 1,
      "question": {
        "id": 1,
        "text": "What is the primary role of an AI agent?",
        "explanation": "AI agents act as autonomous decision-makers...",
        "options": [
          {
            "id": 1,
            "text": "To store data in databases",
            "is_correct": false,
            "order": 1
          },
          {
            "id": 2,
            "text": "To autonomously perceive and act on its environment",
            "is_correct": true,
            "order": 2
          }
        ],
        "order": 1
      },
      "selected_option": {
        "id": 2,
        "text": "To autonomously perceive and act on its environment",
        "is_correct": true,
        "order": 2
      },
      "is_correct": true,
      "answered_at": "2025-12-05T15:45:00Z"
    }
  ]
}
```

**Status Codes:**
- `200 OK` - Answers submitted successfully
- `400 Bad Request` - Validation error or attempt already completed
- `404 Not Found` - Attempt not found

**Feedback Messages:**
- **Score ≥ 80%**: "Excellent work! You have a strong understanding of AI development concepts."
- **Score 60-79%**: "Good job! You're getting there. Review the explanations to strengthen your knowledge."
- **Score < 60%**: "Keep learning! Review the material and try again to improve your understanding."

**Asynchronous Behavior:**
- Triggers email notification task (non-blocking)
- Quiz submission never fails due to email service issues
- Email status can be checked in Django Admin

**Validation:**
- Questions must belong to the attempt's quiz
- Options must belong to the specified question
- Duplicate answers for the same question are updated (not rejected)

---

#### 3.3 Get Attempt Details
Retrieve detailed results of a specific attempt.

**Endpoint:** `GET /api/attempts/{id}/`

**Path Parameters:**
- `id` (integer) - Attempt ID

**Response:**
```json
{
  "id": 5,
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "created_at": "2025-12-05T10:00:00Z"
  },
  "quiz": {
    "id": 1,
    "title": "Agent Fundamentals",
    "description": "Test your understanding...",
    "question_count": 6,
    "created_at": "2025-12-05T10:00:00Z"
  },
  "status": "completed",
  "score": 5,
  "total_questions": 6,
  "percentage": "83.33",
  "feedback": "Excellent work!...",
  "started_at": "2025-12-05T15:30:00Z",
  "completed_at": "2025-12-05T15:45:00Z",
  "answers": [...]
}
```

**Status Codes:**
- `200 OK` - Success
- `404 Not Found` - Attempt not found

**Notes:**
- For `in_progress` attempts, answers array may be empty
- Correct answers are included in the response (post-submission)

---

## Example Usage Scenario

### Complete Quiz Flow

```bash
# 1. List available quizzes
curl http://localhost:8000/api/quizzes/

# 2. Get quiz details
curl http://localhost:8000/api/quizzes/1/

# 3. Create or get user
curl -X POST http://localhost:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Test User", "email": "test@example.com"}'

# 4. Start quiz attempt
curl -X POST http://localhost:8000/api/attempts/ \
  -H "Content-Type: application/json" \
  -d '{"user": 1, "quiz": 1}'

# 5. Submit answers
curl -X POST http://localhost:8000/api/attempts/1/submit/ \
  -H "Content-Type: application/json" \
  -d '{
    "answers": [
      {"question_id": 1, "selected_option_id": 2},
      {"question_id": 2, "selected_option_id": 7},
      {"question_id": 3, "selected_option_id": 10}
    ]
  }'

# 6. View user's quiz history
curl http://localhost:8000/api/users/1/attempts/

# 7. View user statistics
curl http://localhost:8000/api/users/1/statistics/
```

---

## Error Responses

All error responses follow this format:

```json
{
  "field_name": [
    "Error message"
  ]
}
```

### Common Error Codes

- `400 Bad Request` - Validation error, malformed request
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

### Example Validation Errors

**Invalid Email:**
```json
{
  "email": [
    "Enter a valid email address."
  ]
}
```

**Missing Required Field:**
```json
{
  "answers": [
    "This field is required."
  ]
}
```

**Attempt Already Completed:**
```json
{
  "error": "This attempt has already been completed."
}
```

---

## Rate Limiting

Currently not implemented. For production, consider:
- 100 requests per minute per IP
- Stricter limits on quiz submission endpoints

---

## Pagination

List endpoints support pagination (default: 10 items per page).

**Query Parameters:**
- `page` (integer) - Page number

**Example:**
```bash
curl http://localhost:8000/api/quizzes/?page=2
```

**Response Structure:**
```json
{
  "count": 25,
  "next": "http://localhost:8000/api/quizzes/?page=3",
  "previous": "http://localhost:8000/api/quizzes/?page=1",
  "results": [...]
}
```

---

## Testing with curl

See `test_api.sh` for a complete test script demonstrating all endpoints.

---

## Browsable API

Django REST Framework provides a browsable API at:
```
http://localhost:8000/api/
```

Navigate with a web browser to interact with the API using a user-friendly interface.
