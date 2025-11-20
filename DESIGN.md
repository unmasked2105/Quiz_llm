# Design Document - LLM Analysis Quiz

This document explains the design choices made for the LLM Analysis Quiz project. Use this to prepare for your Viva.

## Architecture

### API Framework: FastAPI
- **Choice**: FastAPI was chosen over Flask or Django.
- **Reasoning**: 
  - **Async Support**: The project requires handling long-running tasks (solving quizzes) without blocking the server. FastAPI's native `async/await` support is perfect for this.
  - **Performance**: It is one of the fastest Python web frameworks.
  - **Data Validation**: Pydantic integration ensures that incoming JSON payloads (email, secret, url) are validated automatically.

### Browser Automation: Playwright
- **Choice**: Playwright was chosen over Selenium.
- **Reasoning**:
  - **Reliability**: Playwright handles dynamic content and waiting for elements (auto-waiting) much better than Selenium, reducing "flaky" scripts.
  - **Speed**: It is generally faster and supports headless execution out of the box.
  - **Modern Web Support**: Better support for modern web features which might be present in the quiz pages.

### LLM Integration: Google Gemini 2.5 Flash
- **Choice**: Gemini 2.5 Flash.
- **Reasoning**:
  - **Cost/Performance**: "Flash" models are optimized for speed and low cost, which is ideal for a high-volume or time-sensitive task like a 3-minute quiz.
  - **Context Window**: Large context window allows feeding entire HTML pages (within reason) to the model for analysis.
  - **Tool Use**: Good capabilities for following instructions to output JSON or Python code.

### Pattern: Code Interpreter / ReAct
- **Design**: The solver uses a "Code Interpreter" pattern.
- **Reasoning**:
  - Data analysis tasks often require exact calculations (e.g., "sum of column A"). LLMs are bad at math but good at writing code.
  - By allowing the LLM to write Python code and executing it, we get the best of both worlds: the LLM's reasoning to understand the task and Python's precision for the calculation.

### Background Tasks
- **Design**: The `/run` endpoint uses `BackgroundTasks`.
- **Reasoning**: The request must return a 200 OK immediately (or quickly) to acknowledge receipt, while the actual solving process takes time. Blocking the request would likely timeout the caller.

## Potential Improvements
- **Error Handling**: More robust retry logic for network failures.
- **Security**: Sandboxing the `exec()` call (currently running with full privileges, which is risky in production but acceptable for this controlled academic project).
- **Scalability**: Using a task queue like Celery/Redis for production loads instead of in-memory background tasks.
