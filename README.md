# Week 01 – LLM Tool Calling with Python

## Overview

This project demonstrates how to implement function calling (tool calling) using the Google Gemini API and Python.

Instead of simply generating text, the LLM can identify when external information is required, select an available Python function, provide the necessary arguments, and use the function's result to generate a final response.

The project implements a simple order lookup system using a collection of sample orders.

## Objectives

- Connect a Python application to the Gemini API.
- Understand LLM function calling.
- Define a tool schema with parameters.
- Execute Python functions based on LLM tool-call requests.
- Return tool execution results to the LLM.
- Generate responses grounded in actual tool results.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK (`google-genai`)
- python-dotenv
- Git and GitHub

## Project Structure

```text
week-01-tool-calling/
│
├── main.py
├── tools.py
├── orders.py
├── test_gemini.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## How It Works

The application follows a manual tool-calling workflow:

1. The user submits a question about an order.
2. Gemini analyzes the request and decides whether to call a tool.
3. Gemini returns the function name and arguments.
4. The Python application extracts the function call.
5. The corresponding Python function executes.
6. The function returns structured order information.
7. The application sends the function result back to Gemini.
8. Gemini generates a final natural-language response.

## Available Tool

### `lookup_order_status(order_id: str) -> dict`

Looks up an order using its unique order ID.

**Input:**
- `order_id`: String containing the order identifier.

**Output:**
- Order details if the order exists.
- A not-found response if the order does not exist.

## Sample Orders

The project uses six hardcoded sample orders:

| Order ID | Product | Status |
|---|---|---|
| A123 | Laptop | Shipped |
| A124 | Wireless Keyboard | Processing |
| A125 | Gaming Mouse | Delivered |
| A126 | Headphones | Out for Delivery |
| A127 | Monitor | Cancelled |
| A128 | Mechanical Keyboard | Shipped |

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd week-01-tool-calling
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Never commit your `.env` file.

### 5. Run the application

```bash
python main.py
```

## Testing and Results

The following scenarios were tested successfully:

| Test | Input | Expected Behaviour | Result |
|---|---|---|---|
| Known order | A123 | Retrieve shipped order details | Passed |
| Unknown order | A999 | Return order not found | Passed |
| General question | AI-related question | Answer without calling a tool | Passed |
| Product lookup | A124 | Retrieve Wireless Keyboard | Passed |

## Key Learnings

- Understanding the difference between normal LLM responses and tool calls.
- Defining function schemas for LLMs.
- Extracting structured function-call arguments.
- Executing external Python functions through LLM decisions.
- Returning tool results to the model.
- Handling missing data without hallucinating order information.
- Understanding the manual tool-calling workflow.

## Future Improvements

- Add a customer lookup tool.
- Implement multiple tool calls.
- Replace the hardcoded dictionary with a database.
- Add automated tests using pytest.
- Build a support-ticket triage agent using the same architecture.

## Acknowledgements

Completed as part of Week 01 of the AI Engineer Internship learning track.