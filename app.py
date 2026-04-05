from flask import Flask, render_template, request, jsonify
import requests
import PyPDF2
from io import BytesIO

app = Flask(__name__)

# Store conversation
chat_history = []

# Ollama API URL
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"

# 🔥 Generate response from Llama
def generate_response(prompt):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        if response.status_code != 200:
            return "⚠️ Error from Ollama API"

        data = response.json()
        return data.get("response", "").strip()

    except Exception as e:
        print("ERROR:", e)
        return "⚠️ Cannot connect to Ollama"

# 🌐 Home
@app.route("/")
def home():
    return render_template("index.html")

# 💬 Chat API
@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_msg = request.form.get("message", "").strip()
        file = request.files.get("file")

        content = user_msg

        # 📎 FILE SUPPORT (ADDED)
        if file and file.filename != "":
            print("File received:", file.filename)

            if file.filename.lower().endswith(".pdf"):
                reader = PyPDF2.PdfReader(BytesIO(file.read()))
                text = ""

                for page in reader.pages:
                    text += page.extract_text() or ""

                content += f"\n\nDocument Content:\n{text[:1500]}"

            else:
                try:
                    file_text = file.read().decode("utf-8")
                    content += f"\n\nFile Content:\n{file_text[:1000]}"
                except:
                    content += f"\n\nUploaded file: {file.filename}"

        if not content.strip():
            return jsonify({"reply": "⚠️ Please enter a message or upload a file"})

        # 🧠 MEMORY
        chat_history.append(f"User: {content}")
        context = "\n".join(chat_history[-6:])

        prompt = f"""
You are a professional AI assistant.

Rules:
- Give accurate and direct answers
- No jokes unless asked
- For math, give exact result only

Conversation:
{context}

Assistant:
"""

        reply = generate_response(prompt)

        chat_history.append(f"Assistant: {reply}")

        return jsonify({"reply": reply})

    except Exception as e:
        print("CHAT ERROR:", e)
        return jsonify({"reply": "⚠️ Server error occurred"})

# ▶️ Run
if __name__ == "__main__":
    print("🚀 Running at http://127.0.0.1:5000")
    app.run(debug=True)