from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

COMMON_PASSWORDS = ["password", "123456", "azerty", "qwerty", "admin"]

# --- Password Check Functions ---
def check_length(password):
    return len(password) >= 12

def check_uppercase(password):
    return any(c.isupper() for c in password)

def check_lowercase(password):
    return any(c.islower() for c in password)

def check_digit(password):
    return any(c.isdigit() for c in password)

def check_special(password):
    special_chars = "!@#$%&*"
    return any(c in special_chars for c in password)

def check_common(password):
    return password.lower() not in COMMON_PASSWORDS

# --- Routes ---

@app.route("/")
def home():
    # Bechn y'affichi el page index.html eli fi wast folder "templates"
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check_password():
    data = request.get_json()
    password = data.get("password", "")

    results = {
        "length": check_length(password),
        "uppercase": check_uppercase(password),
        "lowercase": check_lowercase(password),
        "digit": check_digit(password),
        "special": check_special(password),
        "not_common": check_common(password)
    }

    score = sum(results.values())

    if score <= 1:
        strength = "😣 Weak Password"
        css_class = "weak"
    elif score <= 3:
        strength = "😐 Medium Password"
        css_class = "medium"
    else:
        strength = "🥰 Gooood"
        css_class = "strong"

    return jsonify({
        "strength": strength,
        "class": css_class,
        "score": score,
        "details": results
    })

# --- El ligne el sehrya ---
if __name__ == '__main__':
    app.run(debug=True)