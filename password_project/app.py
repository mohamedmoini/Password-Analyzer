from flask import Flask, render_template_string, request
from password_analyzer import PasswordAnalyzer, generate_password

app = Flask(__name__)

HTML_PAGE = """
<!doctype html>
<html>
<head>
    <title>Password Strength Checker</title>

    <!-- ---------- STYLES ---------- -->
    <style>
        :root {
            --bg: #f3f4f7;
            --card: #ffffff;
            --text: #111827;
            --border: #d1d5db;
        }

        body.dark {
            --bg: #0f172a;
            --card: #111827;
            --text: #e5e7eb;
            --border: #374151;
        }

        body {
            font-family: Arial, Helvetica, sans-serif;
            background: var(--bg);
            display: flex;
            justify-content: center;
            margin-top: 40px;
            color: var(--text);
            transition: .3s;
        }

        .container {
            background: var(--card);
            padding: 25px 30px;
            border-radius: 16px;
            width: 420px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.12);
            border: 1px solid var(--border);
            transition: .3s;
        }

        h1 { margin: 0; }

        input {
            width: 100%;
            padding: 10px;
            margin-top: 6px;
            border-radius: 8px;
            border: 1px solid var(--border);
            background: transparent;
            color: var(--text);
        }

        .btn {
            padding: 10px 14px;
            border-radius: 8px;
            border: none;
            cursor: pointer;
            margin-top: 8px;
        }

        .primary { background: #4f46e5; color: white; }
        .secondary { background: #0ea5e9; color: white; }
        .gray { background: #e5e7eb; }
        .dark-gray { background: #334155; color: #e5e7eb; }

        .weak { color: #dc2626; }
        .medium { color: #d97706; }
        .strong { color: #16a34a; }

        .hint { font-size: 14px; opacity: .8; }
        ul { padding-left: 18px; }
    </style>

    <!-- ---------- SCRIPTS ---------- -->
    <script>
        function togglePassword() {
            let input = document.getElementById("pw");
            input.type = (input.type === "password") ? "text" : "password";
        }

        function copyPassword() {
            let input = document.getElementById("pw");
            navigator.clipboard.writeText(input.value);
            alert("Password copied!");
        }

        function toggleTheme() {
            document.body.classList.toggle("dark");
        }
    </script>
</head>

<body>
<div class="container">

    <div style="display:flex;justify-content:space-between;align-items:center;">
        <h1>Password Strength Checker</h1>
        <button class="btn dark-gray" type="button" onclick="toggleTheme()">🌙 </button>
    </div>

    <form method="post">
        <label>Enter password:</label><br>

        <input id="pw" type="password" name="password" value="{{ password or '' }}" required>

        <button type="button" class="btn gray" onclick="togglePassword()">👁 Show / Hide</button>
        <button type="button" class="btn gray" onclick="copyPassword()">📋 Copy</button>

        <br>

        <button type="submit" class="btn primary" name="action" value="Enter">Enter</button>
        <button type="submit" class="btn secondary" name="action" value="generate">Generate Password</button>
    
        <p class="hint">
            Password rules:<br>
            • At least 8–12 characters<br>
            • Uppercase + lowercase<br>
            • Number<br>
            • Special character
        </p>
    </form>

    {% if score is not none %}
        <h2>Result</h2>
        <p><b>Score:</b> {{ score }} / 100</p>

        <p>
            <b>Strength:</b>
            <span class="{{ css_class }}">{{ strength }}</span>
        </p>

        <h3>Suggestions:</h3>
        <ul>
        {% if suggestions %}
            {% for s in suggestions %}
                <li>{{ s }}</li>
            {% endfor %}
        {% else %}
            <li>No suggestions — your password is strong!</li>
        {% endif %}
        </ul>
    {% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    score = None
    strength = None
    suggestions = []
    password = ""
    css_class = ""

    if request.method == "POST":
        action = request.form.get("action")

        if action == "generate":
            password = generate_password()
        else:
            password = request.form.get("password", "")

        analyzer = PasswordAnalyzer(password)
        score, suggestions = analyzer.analyze()

        if score >= 80:
            strength = "Strong 💪"
            css_class = "strong"
        elif score >= 50:
            strength = "Medium 🙂"
            css_class = "medium"
        else:
            strength = "Weak ❗"
            css_class = "weak"

    return render_template_string(
        HTML_PAGE,
        score=score,
        strength=strength,
        suggestions=suggestions,
        password=password,
        css_class=css_class
    )

if __name__ == "__main__":
    app.run(debug=True)
