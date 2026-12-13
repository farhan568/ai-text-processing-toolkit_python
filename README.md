# AI Text Processing Toolkit

An AI-powered text processing API built with Python, FastAPI, and Groq. The toolkit provides text summarization, rewriting, sentiment analysis foundations, and streaming LLM responses through a REST API.

## Features

- **Text Summarization:** Generate concise summaries while preserving important information.
- **Text Rewriting:** Rewrite text using different tones, including professional, casual, friendly, and formal.
- **Sentiment Analysis:** Analyze sentiment using structured Pydantic output.
- **LLM Integration:** Connect to Groq through the OpenAI-compatible API.
- **Streaming Responses:** Support synchronous streaming, asynchronous streaming, and Server-Sent Events (SSE).
- **Structured Outputs:** Parse and validate LLM responses using Pydantic.
- **Error Handling:** Handle provider errors, retries, refusals, and invalid responses.
- **Request Tracing:** Generate unique request IDs for tracking API requests.
- **Usage Metrics:** Track token usage, latency, and estimated LLM costs.
- **API Authentication:** Protect text-processing endpoints using API key authentication.

## Tech Stack

- Python
- FastAPI
- Groq API
- OpenAI Python SDK
- Pydantic
- Tenacity
- Uvicorn
- python-dotenv

## Project Structure

```text
ai-text-processing-toolkit/
├── src/
│   └── ai_text_processing_toolkit/
│       ├── __init__.py
│       ├── main.py
│       ├── api.py
│       ├── config.py
│       ├── llm_client.py
│       ├── text_service.py
│       ├── schemas.py
│       ├── exceptions.py
│       ├── dependencies.py
│       ├── logging_config.py
│       ├── cost_calculator.py
│       ├── prompts/
│       │   ├── __init__.py
│       │   └── text_prompts.py
│       └── routers/
│           ├── __init__.py
│           ├── health.py
│           └── text.py
├── .env.example
├── .gitignore
└── pyproject.toml
```

## Getting Started

### Prerequisites

- Python 3.14 or a compatible version specified in `pyproject.toml`.
- [uv](https://docs.astral.sh/uv/)
- A Groq API key.

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd ai-text-processing-toolkit
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
LLM_API_KEY=your_groq_api_key
LLM_BASE_URL=https://api.groq.com/openai/v1
LLM_MODEL=your_groq_model

APP_API_KEY=your_application_api_key
```

Replace the placeholder values with your actual credentials and a Groq model available to your account.

Never commit your `.env` file or expose your API keys publicly.

### 4. Start the development server

```bash
uv run fastapi dev src/ai_text_processing_toolkit/api.py
```

The API will be available at:

```text
http://127.0.0.1:8000
```

### 5. Explore the API documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| GET | `/` | Welcome message | Public |
| GET | `/health` | Health check | Public |
| POST | `/api/summarize` | Summarize text | Required |
| POST | `/api/rewrite` | Rewrite text | Required |
| POST | `/api/stream` | Stream generated text | Required |
| POST | `/api/stream-async` | Asynchronously stream generated text | Required |
| POST | `/api/stream-sse` | Stream responses using SSE | Required |

All protected endpoints require an `X-API-Key` request header.

### Example: Summarize Text

**Request**

```http
POST /api/summarize
Content-Type: application/json
X-API-Key: your_application_api_key
```

```json
{
  "text": "Artificial intelligence is transforming software development by helping developers automate repetitive tasks, generate code, and build intelligent applications."
}
```

**Example response**

```json
{
  "summary": "Artificial intelligence is transforming software development through automation, code generation, and intelligent applications."
}
```

### Example: Rewrite Text

**Request**

```http
POST /api/rewrite
Content-Type: application/json
X-API-Key: your_application_api_key
```

```json
{
  "text": "Hey, I need you to check this document.",
  "tone": "professional"
}
```

**Example response**

```json
{
  "rewritten_text": "Hello, could you please review this document?"
}
```

*Responses are illustrative; actual generated content may vary.*

## Architecture

The project follows a modular, layered structure:

- **API Layer:** FastAPI application, middleware, exception handlers, and router registration.
- **Router Layer:** Defines HTTP endpoints and request handling.
- **Service Layer:** Contains text-processing business logic.
- **LLM Client Layer:** Handles communication with the Groq API.
- **Prompt Layer:** Maintains reusable prompt templates.
- **Schema Layer:** Defines request and response models using Pydantic.
- **Dependencies:** Provides shared dependencies such as API key verification and request ID retrieval.

## Error Handling and Reliability

The toolkit includes several reliability mechanisms:

- Retry transient provider failures using Tenacity.
- Exponential backoff with randomized delays.
- Custom exceptions for AI service and response errors.
- Pydantic validation for structured LLM responses.
- Refusal and empty-response handling.
- Request IDs for correlating logs.
- Token usage and latency tracking.

## Learning Outcomes

This project was built to practice practical AI engineering concepts, including:

- Integrating hosted LLM APIs.
- Designing reusable prompt templates.
- Building AI-powered REST APIs.
- Handling provider failures and retries.
- Working with structured LLM outputs.
- Implementing synchronous and asynchronous streaming.
- Tracking token usage and estimated costs.
- Applying API authentication and request tracing.

## Future Improvements

Potential extensions include:

- Automated evaluation of generated responses.
- Rate limiting and request quotas.
- Persistent usage analytics.
- More advanced structured-output support.
- Deployment with Docker and cloud hosting.

## License

This project is available under the MIT License. Add a `LICENSE` file if you choose to distribute it under that license.