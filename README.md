# BriefReady — Frontend + Backend starter

A beginner-friendly full-stack starter for the BriefReady hackathon project.

## Features
- Landing page and client request input
- Frontend sends the request to a Flask REST API
- Backend separates statements into Confirmed and Unclear using simple rules
- Flags common missing project information
- Generates clarification questions and an editable project brief
- Displays a basic readiness indicator

## Project structure
```text
BriefReady/
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── backend/
│   ├── app.py
│   └── requirements.txt
└── README.md
```

## Run the backend
1. Install Python 3.
2. Open a terminal in the `backend` folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:
   `pip install -r requirements.txt`
5. Start the server:
   `python app.py`

The API runs at `http://127.0.0.1:5000`.

## Run the frontend
Open `frontend/index.html` in your browser. Keep the backend terminal running, then paste a client request and press **Analyze request**.

If your browser blocks requests from a local file, run a local frontend server from the project folder:
`python -m http.server 5500`
Then open `http://127.0.0.1:5500/frontend/`.

## Important limitation
This is a working demo starter, not a complete AI product. The backend uses transparent keyword/rule-based logic. It can misclassify sentences and cannot reliably detect every contradiction. The readiness percentage is a simple demo indicator, not a validated project-quality score. Review all output against the original client message.

## Next development steps
- Add Gemini API integration on the backend (keep API key in environment variables; never put it in frontend JavaScript).
- Add exact source-quote verification and contradiction checks.
- Add save/export features and automated tests.
