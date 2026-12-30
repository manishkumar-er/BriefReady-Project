from flask import Flask, request, jsonify
from flask_cors import CORS
import re

app = Flask(__name__)
CORS(app)

MISSING_FIELDS = [
    ("Target audience", "Who is the intended audience or user?"),
    ("Pages / features", "Which exact pages and features are required?"),
    ("Deadline", "What is the exact delivery date?"),
    ("Budget confirmation", "What is the confirmed project budget?"),
    ("Design direction", "Are there reference websites, branding rules or design preferences?"),
    ("Content and assets", "Who will provide text, images and other content?"),
    ("Maintenance", "Is post-launch support or maintenance required?")
]

UNCLEAR_PATTERNS = [
    r"\basap\b", r"\bsoon\b", r"\bquickly\b", r"\bmodern\b",
    r"\bsimple\b", r"\buser[- ]friendly\b", r"\bprofessional\b",
    r"\bcheap\b", r"\bhigh[- ]quality\b", r"\bfast\b", r"\broughly\b",
    r"\baround\b", r"\bmaybe\b", r"\bpossibly\b"
]

def analyze_message(message):
    # This demo deliberately uses simple, explainable rules.
    # It does not claim to understand every sentence like an LLM.
    sentences = [s.strip(" -•\n\t") for s in re.split(r"(?<=[.!?])\s+|\n+", message) if s.strip()]
    confirmed, unclear = [], []

    for sentence in sentences:
        lower = sentence.lower()
        if any(re.search(pattern, lower) for pattern in UNCLEAR_PATTERNS):
            unclear.append(sentence)
        elif len(sentence.split()) >= 3:
            confirmed.append(sentence)

    # Remove exact duplicates while preserving order.
    confirmed = list(dict.fromkeys(confirmed))
    unclear = list(dict.fromkeys(unclear))

    lower_message = message.lower()
    missing, questions = [], []
    for field, question in MISSING_FIELDS:
        keywords = {
            "Target audience": ["audience", "users", "customers", "students", "visitors"],
            "Pages / features": ["page", "feature", "booking", "login", "dashboard", "menu"],
            "Deadline": ["deadline", "by ", "date", "within", "days", "weeks"],
            "Budget confirmation": ["budget", "₹", "rs.", "inr", "rupees"],
            "Design direction": ["design", "color", "colour", "reference", "brand", "logo"],
            "Content and assets": ["content", "images", "photos", "text", "assets"],
            "Maintenance": ["maintenance", "support", "updates", "hosting"]
        }[field]
        if not any(word in lower_message for word in keywords):
            missing.append(field)
            questions.append(question)

    total = len(confirmed) + len(unclear) + len(missing)
    score = round((len(confirmed) / total) * 100) if total else 0

    brief = "\n".join([
        "PROJECT BRIEF",
        "",
        "Project overview:",
        "Based only on the client message provided. Confirm the details below with the client.",
        "",
        "CONFIRMED (review before approval):",
        *([f"- {item}" for item in confirmed] if confirmed else ["- No clear requirements extracted."]),
        "",
        "UNCLEAR (needs clarification):",
        *([f"- {item}" for item in unclear] if unclear else ["- No unclear wording flagged by the demo rules."]),
        "",
        "MISSING INFORMATION:",
        *([f"- {item}" for item in missing] if missing else ["- No standard fields flagged as missing."])
    ])

    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
        "questions": questions,
        "readiness_score": score,
        "project_brief": brief
    }

@app.get("/")
def home():
    return jsonify({"message": "BriefReady API is running."})

@app.post("/api/analyze")
def analyze():
    data = request.get_json(silent=True) or {}
    message = data.get("client_message", "")
    if not isinstance(message, str) or len(message.strip()) < 20:
        return jsonify({"error": "Please provide a client message with at least 20 characters."}), 400
    if len(message) > 12000:
        return jsonify({"error": "Message is too long. Please keep it under 12,000 characters."}), 400
    return jsonify(analyze_message(message.strip()))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
