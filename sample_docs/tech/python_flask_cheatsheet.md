# Python & Flask Cheatsheet

## Python Basics

### Data Types
- int, float, str, bool, list, tuple, dict, set

### List Comprehension
```python
squares = [x**2 for x in range(10)]
even = [x for x in range(20) if x % 2 == 0]
```

### Dictionary Operations
```python
d = {"name": "Alice", "age": 30}
d.get("name", "Unknown")       # safe get
d.update({"city": "Mumbai"})   # merge
keys = list(d.keys())
values = list(d.values())
```

### File Handling
```python
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()

with open("output.txt", "w") as f:
    f.write("Hello World")
```

### Exception Handling
```python
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unexpected: {e}")
finally:
    print("Always runs")
```

---

## Flask Quick Reference

### Minimal App
```python
from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World"

@app.route("/api/data", methods=["GET", "POST"])
def data():
    if request.method == "POST":
        body = request.get_json()
        return jsonify({"received": body})
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=True)
```

### URL Parameters
```python
@app.route("/user/<int:user_id>")
def get_user(user_id):
    return jsonify({"id": user_id})

@app.route("/search")
def search():
    q = request.args.get("q", "")
    return jsonify({"query": q})
```

### CORS Setup
```python
from flask_cors import CORS
CORS(app)
```

### Error Handlers
```python
@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Server error"}), 500
```

---

## Common Python Libraries

| Library      | Use Case                        |
|--------------|---------------------------------|
| requests     | HTTP calls                      |
| pandas       | Data manipulation               |
| numpy        | Numerical computing             |
| flask        | Web framework                   |
| sqlalchemy   | ORM / database                  |
| pdfplumber   | PDF text extraction             |
| python-docx  | Word document parsing           |
| watchdog     | File system monitoring          |
| pytest       | Unit testing                    |
| dotenv       | Environment variable management |

---

## Virtual Environment

```bash
python -m venv venv
source venv/bin/activate       # Mac/Linux
venv\Scripts\activate          # Windows
pip install -r requirements.txt
pip freeze > requirements.txt
deactivate
```

---

## Useful One-liners

```python
# Flatten a list
flat = [x for sub in nested for x in sub]

# Sort dict by value
sorted_d = dict(sorted(d.items(), key=lambda x: x[1]))

# Read CSV without pandas
import csv
with open("data.csv") as f:
    rows = list(csv.DictReader(f))

# Current timestamp
from datetime import datetime
ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
```
