from flask import Flask, request, render_template_string, jsonify
from interpreteDos import run_source_capture  

app = Flask(__name__)

html = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>MiniLang</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Fira+Code&display=swap');

    body {
      font-family: 'Fira Code', monospace;
      background-color: #1a1b26;
      color: #c0caf5;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 40px;
    }

    h1 {
      font-size: 36px;
      color: #7aa2f7;
      margin-bottom: 20px;
      text-shadow: 1px 1px 5px #2ac3de;
    }

    .editor-container {
      display: flex;
      gap: 20px;
      width: 95%;
      max-width: 1000px;
    }

    .card {
      background-color: #24283b;
      border: 1px solid #7aa2f7;
      border-radius: 12px;
      box-shadow: 0 0 10px #7aa2f7;
      padding: 25px;
      flex: 1;
      display: flex;
      flex-direction: column;
    }

    textarea {
      flex: 1;
      height: 250px; /* Más grande */
      resize: vertical;
      padding: 20px;
      border-radius: 12px;
      border: 1px solid #7aa2f7;
      background-color: #1f2335;
      color: #c0caf5;
      font-family: 'Fira Code', monospace;
      font-size: 17px;
      box-shadow: inset 0 0 10px #7aa2f7;
    }

    .output-container {
      flex: 1;
      max-height: 400px; /* Más alto */
      overflow-y: auto;
      background-color: #1f2335;
      padding: 20px;
      border-radius: 12px;
      border: 1px solid #7aa2f7;
      box-shadow: 0 0 10px #7aa2f7;
      color: #c0caf5;
      font-family: 'Fira Code', monospace;
      font-size: 17px;
    }

    button {
      margin-top: 20px;
      padding: 14px 30px;
      font-size: 17px;
      background-color: #7aa2f7;
      color: #1a1b26;
      border: none;
      border-radius: 12px;
      cursor: pointer;
      box-shadow: 0 0 12px #7aa2f7;
      transition: all 0.3s ease;
    }

    button:hover {
      background-color: #9ece6a;
      box-shadow: 0 0 15px #9ece6a;
      transform: translateY(-2px);
    }

    label {
      margin-bottom: 10px;
      font-size: 18px;
      color: #b4f9f8;
    }

  </style>
</head>
<body>
  <h1>MiniLang</h1>

  <div class="editor-container">
    <div class="card">
      <label>Editor:</label>
      <textarea id="code">print(1 + 2)</textarea>
      <button onclick="runCode()">Ejecutar</button>
    </div>

    <div class="card output-container">
      <label>Output:</label>
      <pre id="output"></pre>
    </div>
  </div>

  <script>
    async function runCode() {
      const code = document.getElementById("code").value;
      const res = await fetch("/run", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({code})
      });
      const data = await res.json();
      document.getElementById("output").textContent = data.output || data.error;
    }
  </script>
</body>
</html>
"""



@app.route("/")
def index():
    return render_template_string(html)

@app.route("/run", methods=["POST"])
def run_code():
    data = request.get_json()
    code = data.get("code", "")
    try:
        output = run_source_capture(code)
        return jsonify({"output": output})
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

