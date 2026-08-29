import os

import pymysql
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

load_dotenv()

app = Flask(__name__)

# Secret key used to sign Flask sessions
app.secret_key = os.getenv("FLASK_SECRET_KEY", "temporary-development-key")


def get_db_connection():
    return pymysql.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DB"),
        cursorclass=pymysql.cursors.DictCursor
    )


@app.route("/")
def home():
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")

        if not username or not email or not password:
            return "All fields are required", 400

        password_hash = generate_password_hash(password)

        connection = get_db_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                INSERT INTO users
                (username, email, password_hash)
                VALUES (%s, %s, %s)
                """

                cursor.execute(
                    sql,
                    (username, email, password_hash)
                )

            connection.commit()

        except pymysql.err.IntegrityError:
            connection.rollback()
            return "Username or email already exists", 400

        finally:
            connection.close()

        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        connection = get_db_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                SELECT *
                FROM users
                WHERE email = %s
                """

                cursor.execute(sql, (email,))
                user = cursor.fetchone()

        finally:
            connection.close()

        if user and check_password_hash(
            user["password_hash"],
            password
        ):

            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            return redirect(url_for("dashboard"))

        return "Invalid email or password", 401

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        username=session["username"]
    )


@app.route("/reset-password", methods=["GET", "POST"])
def reset_password():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        new_password = request.form.get("password")

        if not new_password:
            return "Password is required", 400

        password_hash = generate_password_hash(new_password)

        connection = get_db_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                UPDATE users
                SET password_hash = %s
                WHERE id = %s
                """

                cursor.execute(
                    sql,
                    (password_hash, session["user_id"])
                )

            connection.commit()

        finally:
            connection.close()

        return redirect(url_for("dashboard"))

    return render_template("reset_password.html")

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        connection = get_db_connection()

        try:
            with connection.cursor() as cursor:

                sql = """
                SELECT *
                FROM users
                WHERE email = %s
                AND role = 'admin'
                """

                cursor.execute(sql, (email,))
                admin = cursor.fetchone()

        finally:
            connection.close()

        if admin and check_password_hash(
            admin["password_hash"],
            password
        ):

            session["admin_id"] = admin["id"]
            session["admin_username"] = admin["username"]
            session["role"] = admin["role"]

            return redirect(url_for("admin_dashboard"))

        return "Invalid admin credentials", 401

    return render_template("admin_login.html")


@app.route("/admin/dashboard")
def admin_dashboard():

    # Only allow logged-in admins
    if "admin_id" not in session or session.get("role") != "admin":
        return redirect(url_for("admin_login"))

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

            # Count normal users
            cursor.execute("""
                SELECT COUNT(*) AS total_users
                FROM users
                WHERE role = 'user'
            """)
            total_users = cursor.fetchone()["total_users"]

            # Count admins
            cursor.execute("""
                SELECT COUNT(*) AS total_admins
                FROM users
                WHERE role = 'admin'
            """)
            total_admins = cursor.fetchone()["total_admins"]

            # Get all users
            cursor.execute("""
                SELECT id, username, email, role, created_at
                FROM users
                ORDER BY created_at DESC
            """)
            users = cursor.fetchall()

    finally:
        connection.close()

    return render_template(
        "admin_dashboard.html",
        total_users=total_users,
        total_admins=total_admins,
        users=users
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
