A FastAPI-based microservice that recommends products ONLY from a fixed inventory.
It ensures zero hallucinations, meaning the API will never suggest an item that does not exist in the allowed product list.

🚀 Features

Accepts natural language queries.

Recommends only from the fixed inventory:

Super Widget ($10)
Mega Gadget ($50)
Premium Widget ($100)


Matches user:

Product name

Budget

Returns deterministic, clean JSON.

Provides a polite message when no items match.

Built using 100% open-source Python libraries.

🗂 Project Structure
inventory-guardrail-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py       # FastAPI application
│   ├── schemas.py    # Pydantic models (input/output)
│   └── logic.py      # Inventory matching logic
│
├── requirements.txt
└── README.md

📦 Installation
1️⃣ Clone the repository
git clone <your_repo_link>
cd inventory-guardrail-api

2️⃣ Create virtual environment
Windows:
python -m venv venv
venv\Scripts\activate

macOS/Linux:
python3 -m venv venv
source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

▶️ Running the API

Start FastAPI using Uvicorn:

uvicorn app.main:app --reload --port 8000


You should see:

Application startup complete.
Uvicorn running on http://127.0.0.1:8000

🌐 API Documentation (Swagger UI)

Open in browser:

http://localhost:8000/docs


The /recommend endpoint will appear.

📮 Example Requests & Responses
1️⃣ Request with specific product

Input

{
  "query": "I want a Super Widget"
}


Output

{
  "results": [
    {"name": "Super Widget", "price": 10}
  ],
  "message": "Product found."
}

2️⃣ Budget-based request

Input

{
  "query": "I have a budget of $20, what can I buy?"
}


Output

{
  "results": [
    {"name": "Super Widget", "price": 10}
  ],
  "message": "You can afford 1 item(s)."
}

3️⃣ When item does NOT exist

Input

{
  "query": "I need a spaceship."
}


Output

{
  "results": [],
  "message": "Sorry, we don't have that product."
}
