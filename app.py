from flask import Flask, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("setu.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create table
conn = get_db()
conn.execute("CREATE TABLE IF NOT EXISTS patients (id INTEGER PRIMARY KEY, name TEXT, age INTEGER, village TEXT, phone TEXT)")
conn.commit()
conn.close()

@app.route("/", methods=["GET", "POST"])
def home():
    search = request.args.get("search", "")
    conn = get_db()
    if search:
        patients = conn.execute("SELECT * FROM patients WHERE name LIKE ? OR village LIKE ?", (f"%{search}%", f"%{search}%")).fetchall()
    else:
        patients = conn.execute("SELECT * FROM patients").fetchall()
    conn.close()

    rows = ""
    for p in patients:
        rows += f"<tr><td>{p['id']}</td><td>{p['name']}</td><td>{p['age']}</td><td>{p['village']}</td><td>{p['phone']}</td></tr>"
    if not rows:
        rows = "<tr><td colspan='5' style='text-align:center;'>No patients found</td></tr>"

    return f"""
    <html><head><title>SETU - TB Care</title>
    <style>
    body{{font-family:Arial;background:#e8f5e9;padding:20px}}
    .box{{max-width:800px;margin:auto;background:white;padding:25px;border-radius:15px;box-shadow:0 4px 15px #ccc}}
    h1{{color:#1b5e20;text-align:center}} h2{{color:#2e7d32}}
    input{{padding:10px;margin:5px;width:22%;border:1px solid #ccc;border-radius:8px}}
    button{{padding:10px 20px;background:#2e7d32;color:white;border:none;border-radius:8px;cursor:pointer}}
    table{{width:100%;border-collapse:collapse;margin-top:15px}}
    th{{background:#2e7d32;color:white;padding:10px}} td{{padding:10px;border-bottom:1px solid #ddd;text-align:center}}
    .search{{width:70%}}
    </style></head>
    <body><div class="box">
    <h1>🏥 SETU - TB Care System</h1>
    <p style="text-align:center;color:green;">Database Working Successfully!</p>
    <h2>➕ Add New Patient</h2>
    <form method="POST" action="/add">
    <input name="name" placeholder="Name" required>
    <input name="age" placeholder="Age" required>
    <input name="village" placeholder="Village" required>
    <input name="phone" placeholder="Phone" required>
    <button>Add Patient</button>
    </form>
    <h2>🔍 Search Patient</h2>
    <form method="GET" action="/">
    <input class="search" name="search" placeholder="Search by Name or Village..." value="{search}">
    <button>Search</button> <a href="/"><button type="button">Clear</button></a>
    </form>
    <h2>📋 Patients List ({len(patients)})</h2>
    <table><tr><th>ID</th><th>Name</th><th>Age</th><th>Village</th><th>Phone</th></tr>{rows}</table>
    </div></body></html>
    """

@app.route("/add", methods=["POST"])
def add():
    conn = get_db()
    conn.execute("INSERT INTO patients (name, age, village, phone) VALUES (?,?,?,?)",
                 (request.form["name"], request.form["age"], request.form["village"], request.form["phone"]))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)