from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from database import init_db, get_db
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "studenttest-manager-dev-key")

@app.before_request
def setup_database():
    init_db()

def login_required():
    return session.get("user_id") is not None

@app.route("/", methods=["GET"])
def index():
    if login_required():
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        db = get_db()
        user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("dashboard"))
        flash("Usuario o contraseña incorrectos.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
def dashboard():
    if not login_required():
        return redirect(url_for("login"))
    db = get_db()
    total = db.execute("SELECT COUNT(*) AS n FROM students").fetchone()["n"]
    return render_template("dashboard.html", total=total)

@app.route("/students")
def students():
    if not login_required():
        return redirect(url_for("login"))
    q = request.args.get("q", "").strip()
    db = get_db()
    if q:
        rows = db.execute(
            "SELECT * FROM students WHERE name LIKE ? OR email LIKE ? ORDER BY id DESC",
            (f"%{q}%", f"%{q}%")
        ).fetchall()
    else:
        rows = db.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    return render_template("students.html", students=rows, q=q)

@app.route("/students/new", methods=["GET", "POST"])
def create_student():
    if not login_required():
        return redirect(url_for("login"))
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        age_raw = request.form.get("age", "").strip()
        errors = validate_student(name, email, age_raw)
        db = get_db()
        if not errors:
            exists = db.execute("SELECT id FROM students WHERE email = ?", (email,)).fetchone()
            if exists:
                errors.append("Ya existe un estudiante con ese correo.")
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("student_form.html", student=None)
        db.execute("INSERT INTO students (name, email, age) VALUES (?, ?, ?)",
                   (name, email, int(age_raw)))
        db.commit()
        flash("Estudiante registrado correctamente.", "success")
        return redirect(url_for("students"))
    return render_template("student_form.html", student=None)

@app.route("/students/<int:student_id>/edit", methods=["GET", "POST"])
def edit_student(student_id):
    if not login_required():
        return redirect(url_for("login"))
    db = get_db()
    student = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    if student is None:
        flash("Estudiante no encontrado.", "error")
        return redirect(url_for("students"))
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        age_raw = request.form.get("age", "").strip()
        errors = validate_student(name, email, age_raw)
        if not errors:
            exists = db.execute(
                "SELECT id FROM students WHERE email = ? AND id != ?", (email, student_id)
            ).fetchone()
            if exists:
                errors.append("Ese correo ya pertenece a otro estudiante.")
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("student_form.html", student=student)
        db.execute("UPDATE students SET name = ?, email = ?, age = ? WHERE id = ?",
                   (name, email, int(age_raw), student_id))
        db.commit()
        flash("Estudiante actualizado correctamente.", "success")
        return redirect(url_for("students"))
    return render_template("student_form.html", student=student)

@app.route("/students/<int:student_id>/delete", methods=["POST"])
def delete_student(student_id):
    if not login_required():
        return redirect(url_for("login"))
    db = get_db()
    db.execute("DELETE FROM students WHERE id = ?", (student_id,))
    db.commit()
    flash("Estudiante eliminado correctamente.", "success")
    return redirect(url_for("students"))

def validate_student(name, email, age_raw):
    errors = []
    if not name:
        errors.append("El nombre es obligatorio.")
    elif len(name) > 80:
        errors.append("El nombre no puede superar 80 caracteres.")
    if not email or "@" not in email or "." not in email.split("@")[-1]:
        errors.append("Introduce un correo electrónico válido.")
    elif len(email) > 120:
        errors.append("El correo no puede superar 120 caracteres.")
    try:
        age = int(age_raw)
        if age < 16 or age > 100:
            errors.append("La edad debe estar entre 16 y 100 años.")
    except (TypeError, ValueError):
        errors.append("La edad debe ser un número entero.")
    return errors

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
