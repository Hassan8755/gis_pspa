# app.py (top)
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session, send_file, send_from_directory, Response
from functools import wraps
from math import ceil
from PIL import Image, ImageDraw, ImageFont
from werkzeug.utils import secure_filename
from werkzeug.exceptions import RequestEntityTooLarge
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta, date
from utils import create_notification, requires_permission, load_user_permissions, get_unread_notification_count
from db_config import get_db_connection
import os, json, requests, csv
from io import BytesIO, StringIO
import pandas as pd
import numpy as np
from flask_login import login_required
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from collections import Counter
import re

# ---------------- Flask Setup ----------------
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "replace_with_a_real_secret_key")
app.permanent_session_lifetime = timedelta(hours=1)

# Upload folder
UPLOAD_FOLDER = os.path.join(app.root_path, "static", "uploads")
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ---------------- NO MYSQL CONFIG HERE ----------------
# Everything is imported from db_config.py only


# ---------------- Helper Functions ----------------
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'pdf', 'docx','xlsx','doc'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.after_request
def add_no_cache_headers(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


# ---------------- Index Page (with two buttons) ----------------

from functools import wraps
from flask import session, redirect, url_for, flash

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("user_role"):
            flash("Session expired. Please login again.", "warning")
            return redirect(url_for("index"))
        return f(*args, **kwargs)
    return decorated_function


@app.route("/")
def index():
    return render_template("index.html")


# ---------------- Register User ----------------

@app.route("/add_user", methods=["GET", "POST"])
def add_user():
    if session.get("user_role") != "admin":
        flash("Unauthorized", "danger")
        return redirect(url_for("index"))

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        role = request.form.get("role")

        hashed = generate_password_hash(password)

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO users (username, password, role)
            VALUES (%s, %s, %s)
        """, (username, hashed, role))
        conn.commit()
        cur.close()
        conn.close()

        flash("User created successfully", "success")
        return redirect(url_for("admin_dashboard"))

    return render_template("add_user.html")



# ---------------------- USER LOGIN ----------------------
# @app.route("/user_login", methods=["GET", "POST"])
# def user_login():
#     if request.method == "POST":
#         username = request.form["username"].strip()
#         password = request.form["password"].strip()

#         conn = get_db_connection()
#         cur = conn.cursor(dictionary=True)
#         cur.execute("SELECT * FROM users WHERE username=%s", (username,))
#         user = cur.fetchone()
#         cur.close()
#         conn.close()

#         if user and check_password_hash(user["password"], password):

#             session["user_id"] = user["id"]
#             session["username"] = user["username"]

#             # ⭐ CONSISTENT KEYS: set both to keep old & new checks happy
#             session["role"] = "user"
#             session["user_role"] = "user"

#             # ⭐ Load permissions
#             session["permissions"] = load_user_permissions(user["id"])

#             session.permanent = True

#             flash("Login successful!", "success")
#             return redirect(url_for("admin_dashboard"))

#         flash("Invalid username or password!", "danger")

#     return render_template("user_login.html")





# ---------------------- PERMISSIONS LOADER ----------------------
from utils import create_notification, requires_permission, load_user_permissions

@app.before_request
def load_permissions():
    """Automatically load permissions for user, skip admin"""
    # Accept either key, but prefer 'role'
    role = session.get("role") or session.get("user_role")
    if not role:
        return

    # Normalize both keys so rest of app sees a single truth
    session["role"] = role
    session["user_role"] = role

    if role == "admin":
        print("🔵 Admin detected — full rights (skip DB permission load)")
        session["permissions"] = ["all"]
        return

    if role == "user" and "user_id" in session:
        perms = load_user_permissions(session["user_id"])
        session["permissions"] = perms
        print(f"🟢 User ID: {session['user_id']} | Loaded permissions: {perms}")



# ---------------------- Manage User Permissions ----------------------
# ---------------------- Admin Only Decorator ----------------------
from functools import wraps
from flask import session, flash, redirect, url_for

def admin_only(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if session.get("user_role") != "admin":
            flash("Admin only area!", "danger")
            return redirect(url_for("admin_dashboard"))
        return f(*args, **kwargs)
    return wrapper


# ---------------------- Manage User Permissions ----------------------
@app.route("/manage_users")
@admin_only
def manage_users():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    # Fetch all users
    cur.execute("SELECT id, username FROM users")
    users = cur.fetchall()

    # Define all possible permissions
    all_permissions = ["add_project", "edit_project", "delete_project"]

    # Fetch user permissions
    cur.execute("SELECT user_id, permission_name FROM user_permissions")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    user_permissions = {}
    for r in rows:
        user_permissions.setdefault(r["user_id"], []).append(r["permission_name"])

    return render_template(
        "manage_users.html",
        users=users,
        all_permissions=all_permissions,
        user_permissions=user_permissions
    )


@app.route("/update_permissions/<int:user_id>", methods=["POST"])
@admin_only
def update_permissions(user_id):
    selected = request.form.getlist("permissions")

    conn = get_db_connection()
    cur = conn.cursor()

    # Delete old permissions
    cur.execute("DELETE FROM user_permissions WHERE user_id=%s", (user_id,))

    # Insert new permissions
    for perm in selected:
        cur.execute(
            "INSERT INTO user_permissions (user_id, permission_name) VALUES (%s, %s)",
            (user_id, perm)
        )

    conn.commit()
    cur.close()
    conn.close()

    # Update session if admin updated their own permissions
    if session.get("user_id") == user_id:
        session["permissions"] = selected

    flash("Permissions updated successfully!", "success")
    return redirect(url_for("manage_users"))






# ---------------------- ADMIN LOGIN ----------------------
# ---------------------- ADMIN LOGIN ----------------------
import os
import uuid
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv

# Load .env file (must be at project root)
load_dotenv()

# ---------------- Admin Credentials ----------------
# Read from environment variables
# ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
# ADMIN_PASSWORD_HASH = os.getenv("ADMIN_PASSWORD_HASH")

# # Fallback hardcoded credentials (for development/testing)
# if not ADMIN_USERNAME:
#     ADMIN_USERNAME = "admin"
# if not ADMIN_PASSWORD_HASH:
#     # Default password: 12345 (replace with strong password in production)
#     ADMIN_PASSWORD_HASH = generate_password_hash("gis@pspa")

# # ---------------- Admin Session Tracker ----------------
# ACTIVE_ADMIN_SESSION = None  # will store UUID token

# ---------------- Admin Login Route ----------------



from functools import wraps

def admin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if session.get("role") != "admin":
            flash("Admin access required!", "danger")
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    return wrapper
def get_user_by_username(username):
    conn = get_db_connection()   # 👈 yeh add karo
    cur = conn.cursor(dictionary=True)  # dictionary=True important hai

    cur.execute(
        "SELECT id, username, password, role FROM users WHERE username = %s",
        (username,)
    )

    user = cur.fetchone()

    cur.close()
    conn.close()

    return user
@app.route("/admin_login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        user = get_user_by_username(username)

        if user and user["role"] == "admin":
            if check_password_hash(user["password"], password):

                session.clear()

                session["user_id"] = user["id"]
                session["username"] = user["username"]
                session["role"] = "admin"
                session["permissions"] = ["all"]
                session.permanent = True

                flash("Welcome Admin!", "success")
                return redirect(url_for("admin_dashboard"))

        flash("Invalid Admin credentials!", "danger")

    return render_template("admin_login.html")


# from werkzeug.security import generate_password_hash

# @app.route("/add_director", methods=["GET", "POST"])
# def add_director_page():

#     # ✅ Security check
#     if session.get("user_role") != "admin":
#         flash("Unauthorized access!", "danger")
#         return redirect(url_for("index"))

#     if request.method == "POST":
#         username = request.form.get("username")
#         password = request.form.get("password")

#         hashed_password = generate_password_hash(password)

#         conn = get_db_connection()
#         cur = conn.cursor()

#         cur.execute("""
#             INSERT INTO users (username, password, role)
#             VALUES (%s, %s, 'director')
#         """, (username, hashed_password))

#         conn.commit()
#         cur.close()
#         conn.close()

#         flash("Director added successfully!", "success")
#         return redirect(url_for("admin_dashboard"))

#     return render_template("add_director.html")


# @app.route("/director_login", methods=["GET", "POST"])
# def director_login():

#     if request.method == "POST":

#         username = request.form.get("username")
#         password = request.form.get("password")

#         conn = get_db_connection()
#         cur = conn.cursor(dictionary=True)

     
#         cur.execute(
#             "SELECT * FROM users WHERE username=%s AND role='director'",
#             (username,)
#         )

#         user = cur.fetchone()

#         if user and check_password_hash(user["password"], password):
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["user_role"] = "director"

#             return redirect(url_for("admin_dashboard"))  # ya admin_dashboard

#         flash("Invalid Director Login!", "danger")

#     return render_template("director_login.html")

# ---------------- Common  admin or user Dashboard----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = (request.form.get("username") or "").strip()
        password = (request.form.get("password") or "").strip()

        conn = get_db_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM users WHERE username=%s", (username,))
        user = cur.fetchone()
        cur.close()
        conn.close()

        if not user:
            flash("User not found", "danger")
            return redirect(url_for("login"))

        if not check_password_hash(user["password"], password):
            flash("Invalid password", "danger")
            return redirect(url_for("login"))

        session["user_id"] = user["id"]
        session["username"] = user["username"]
        session["role"] = user["role"]
        session["user_role"] = user["role"]
        session.permanent = True

        if user["role"] == "dm":
            return redirect(url_for("admin_dashboard2"))

        if user["role"] in get_pending_dm_roles():
            return redirect(url_for("pending_edits"))

        if user["role"] in ["admin", "ceo", "cm", "cs", "sec", "ss_internal", "ds_lahore", "director", "user", "fwo"]:
            return redirect(url_for("admin_dashboard"))

        flash("No dashboard assigned for this role", "warning")
        return redirect(url_for("login"))

    return render_template("login.html")


# ------------------------------------------------------------------
# ------------------ Today Random Inspection -----------------------
# ------------------------------------------------------------------
@app.route("/today_inspections")
def today_inspections():
    # ------------------ Login Check ------------------
    user_role = session.get("role")
    if not user_role:
        flash("Please login first!", "warning")
        return redirect(url_for("index"))

    if user_role == "user":
        return redirect(url_for("update_project"))

    # ------------------ DB Connection ------------------
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        # ------------------ Fetch ALL Today's Inspections ------------------
        today_date = date.today()
        cur.execute("""
            SELECT *
            FROM inspection_random
            WHERE date = %s
        """, (today_date,))
        inspections = cur.fetchall() or []

        # ------------------ Prepare DM summary ------------------
        dm_counts = Counter([insp['dm'] for insp in inspections])
        total_records = len(inspections)
        total_per_dm = total_records // len(dm_counts) if dm_counts else 0

        # Convert to list of dicts for template
        dm_summary = [
            {"dm": dm, "count": count, "total": total_per_dm}
            for dm, count in dm_counts.items()
        ]

    finally:
        cur.close()
        conn.close()

    colors = [
        "linear-gradient(135deg,#4b5fc6,#5a2e91)",
        "linear-gradient(135deg,#d48845,#b75a36)",
        "linear-gradient(135deg,#5fa67f,#3b7d68)",
        "linear-gradient(135deg,#c4717f,#8c2c3f)",
        "linear-gradient(135deg,#6b3fa0,#50216b)",
        "linear-gradient(135deg,#8c2c6b,#4a1a3f)",
        "linear-gradient(135deg,#d1b362,#a17f3f)"
    ]

    # Example: summarize by DM
    dm_summary = []
    for i, dm_name in enumerate(sorted(set([d['dm'] for d in inspections]))):
        dm_summary.append({
            "dm": dm_name,
            "count": 10,   # or whatever you calculate
            "total": 10,   # if you want total
            "color": colors[i % len(colors)]  # assign color
        })

    return render_template(
        "today_inspections.html",
        inspections=inspections,
        dm_summary=dm_summary,
        username=session.get("username"),
        role=user_role
    )

# ------------------------------------------------------------------
# ---------------------- Admin Dashboard ---------------------------
# ------------------------------------------------------------------
@app.route("/admin_dashboard")
def admin_dashboard():
    # global ACTIVE_ADMIN_SESSION

    # ------------------ Login Check ------------------
    # user_role = session.get("user_role")
    user_role = session.get("role")
    if not user_role:
        flash("Please login first!", "warning")
        return redirect(url_for("index"))

    if user_role == "user":
        return redirect(url_for("update_project"))

    # if user_role == "admin":
    #     if session.get("admin_token") != ACTIVE_ADMIN_SESSION:
    #         session.clear()
    #         flash("Admin session expired or active elsewhere!", "danger")
    #         return redirect(url_for("admin_login"))

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        # ------------------ Helpers ------------------
        def to_float(v):
            try:
                return float(v)
            except:
                return 0.0

        def norm(val):
            return (val or "").strip().lower()

        def get_count_by_status(status):
            cur.execute(
                "SELECT COUNT(*) AS total FROM project_summary_table WHERE LOWER(TRIM(status))=%s",
                (status.lower(),)
            )
            return cur.fetchone().get("total", 0)

        # ------------------ Project Counts ------------------
        completed_projects = get_count_by_status("completed")
        inprogress_projects = get_count_by_status("in progress")
        not_started_projects = get_count_by_status("not started")
        onhold_projects = get_count_by_status("on hold")
        drop_projects = get_count_by_status("dropped")
        cancelled_projects = get_count_by_status("cancelled")

        cur.execute("SELECT COUNT(*) AS total FROM project_summary_table")
        total_projects = cur.fetchone().get("total", 0)

        # ------------------ Cancelled List ------------------
        cur.execute("SELECT * FROM cancelled_projects ORDER BY deleted_at DESC")
        cancelled_list = cur.fetchall() or []

        # ------------------ Project List ------------------
        cur.execute("SELECT * FROM project_summary_table")
        project_list = cur.fetchall() or []

        # ------------------ Pending Edits ------------------
        cur.execute("SELECT COUNT(*) AS cnt FROM project_edits_pending WHERE status='pending'")
        pending_edits_count = cur.fetchone().get("cnt", 0)

        # ------------------ Commissioned ------------------
        cur.execute("""
            SELECT COUNT(*) AS commissioned_total 
            FROM project_summary_table 
            WHERE commissioned IS NOT NULL AND commissioned > 0
        """)
        commissioned_total = cur.fetchone().get("commissioned_total", 0)
        total_population = commissioned_total * 5500

        # ------------------ Milestones ------------------
        milestone_standalone = {
            "Civil Work": 0.0,
            "Electricity": 0.0,
            "FP Installed": 0.0,
            "Solar": 0.0,
            "Commissioned": 0.0
        }

        milestone_cluster = {
            "Civil Work": 0.0,
            "OHR": 0.0,
            "Pipeline": 0.0,
            "Markaz": 0.0,
            "Electricity": 0.0,
            "FP Installed": 0.0,
            "Solar": 0.0,
            "Commissioned": 0.0
        }

        standalone_sites = 0
        cluster_sites = 0

        # ------------------ Sum Milestones ------------------
        for p in project_list:
            category = norm(p.get("category"))

            # -------- STAND ALONE --------
            if category == "stand alone":
                standalone_sites += 1

                milestone_standalone["Civil Work"] += sum(
                    to_float(p.get(f"civil_work_{i}")) for i in range(1, 9)
                )
                milestone_standalone["Electricity"] += sum(
                    to_float(p.get(f"electricity_{i}")) for i in range(1, 4)
                )
                milestone_standalone["FP Installed"] += to_float(p.get("fp_installed"))
                milestone_standalone["Solar"] += to_float(p.get("solar"))
                milestone_standalone["Commissioned"] += to_float(p.get("commissioned"))

            # -------- CLUSTER --------
            elif category == "cluster":
                cluster_sites += 1

                milestone_cluster["Civil Work"] += sum(
                    to_float(p.get(f"cluster_civil_{i}")) for i in range(1, 10)
                )
                milestone_cluster["OHR"] += sum(
                    to_float(p.get(f"cluster_ohr_{i}")) for i in range(1, 6)
                )
                milestone_cluster["Pipeline"] += sum(
                    to_float(p.get(f"cluster_pipeline_{i}")) for i in range(1, 4)
                )
                milestone_cluster["Markaz"] += sum(
                    to_float(p.get(f"cluster_markaz_{i}")) for i in range(1, 9)
                )
                milestone_cluster["Electricity"] += sum(
                    to_float(p.get(f"cluster_electricity_{i}")) for i in range(1, 4)
                )
                milestone_cluster["FP Installed"] += to_float(p.get("fp_installed"))
                milestone_cluster["Solar"] += to_float(p.get("solar_availability"))
                milestone_cluster["Commissioned"] += to_float(p.get("cluster_commissioning"))

        # ------------------ Average per Site ------------------
        if standalone_sites > 0:
            for k in milestone_standalone:
                milestone_standalone[k] = round(
                    milestone_standalone[k] / standalone_sites, 2
                )

        if cluster_sites > 0:
            for k in milestone_cluster:
                milestone_cluster[k] = round(
                    milestone_cluster[k] / cluster_sites, 2
                )
        # per site percentage start code
        # ------------------ Per Project Progress ------------------
        civil_weights = [10, 15, 5, 20, 20, 10, 10, 10]
        electric_weights = [25, 50, 25]        

        for p in project_list:
            category = (p.get("category") or "").strip().lower()
        
            if category == "stand alone":

               civil_percent = sum(to_float(p.get(f"civil_work_{i}")) for i in range(1, 9))
               electric_percent = sum(to_float(p.get(f"electricity_{i}")) for i in range(1, 4))
           
               fp_percent = to_float(p.get("fp_installed"))      # assume already %
               solar_percent = to_float(p.get("solar"))
               commissioned_percent = to_float(p.get("commissioned"))
           
               p["progress_percent"] = round(
                   civil_percent +
                   electric_percent +
                   fp_percent +
                   solar_percent +
                   commissioned_percent,
                   1
               )        
            elif category == "cluster":
                civil_done = sum(to_float(p.get(f"cluster_civil_{i}")) for i in range(1, 10))
                ohr_done = sum(to_float(p.get(f"cluster_ohr_{i}")) for i in range(1, 6))
                pipeline_done = sum(to_float(p.get(f"cluster_pipeline_{i}")) for i in range(1, 4))
                markaz_done = sum(to_float(p.get(f"cluster_markaz_{i}")) for i in range(1, 9))
                elec_done = sum(to_float(p.get(f"cluster_electricity_{i}")) for i in range(1, 4))
                fp = to_float(p.get("fp_installed"))
                solar = to_float(p.get("solar_availability"))
                commissioned = to_float(p.get("cluster_commissioning"))
        
                p["progress_percent"] = round(
                    civil_done + ohr_done + pipeline_done + markaz_done + elec_done + fp + solar + commissioned, 1
                )
        
            else:
                p["progress_percent"] = 0
        # per site percentage end code
        # ------------------ Overall Progress ------------------
        cur.execute("""
            SELECT
                SUM(
                    IFNULL(fp_installed,0) + IFNULL(solar,0) + IFNULL(commissioned,0) +
                    IFNULL(civil_work_1,0)+IFNULL(civil_work_2,0)+IFNULL(civil_work_3,0)+IFNULL(civil_work_4,0)+
                    IFNULL(civil_work_5,0)+IFNULL(civil_work_6,0)+IFNULL(civil_work_7,0)+IFNULL(civil_work_8,0)+
                    IFNULL(electricity_1,0)+IFNULL(electricity_2,0)+IFNULL(electricity_3,0)+
                    IFNULL(cluster_civil_1,0)+IFNULL(cluster_civil_2,0)+IFNULL(cluster_civil_3,0)+IFNULL(cluster_civil_4,0)+
                    IFNULL(cluster_civil_5,0)+IFNULL(cluster_civil_6,0)+IFNULL(cluster_civil_7,0)+IFNULL(cluster_civil_8,0)+IFNULL(cluster_civil_9,0)+
                    IFNULL(cluster_ohr_1,0)+IFNULL(cluster_ohr_2,0)+IFNULL(cluster_ohr_3,0)+IFNULL(cluster_ohr_4,0)+IFNULL(cluster_ohr_5,0)+
                    IFNULL(cluster_pipeline_1,0)+IFNULL(cluster_pipeline_2,0)+IFNULL(cluster_pipeline_3,0)+
                    IFNULL(cluster_markaz_1,0)+IFNULL(cluster_markaz_2,0)+IFNULL(cluster_markaz_3,0)+IFNULL(cluster_markaz_4,0)+
                    IFNULL(cluster_markaz_5,0)+IFNULL(cluster_markaz_6,0)+IFNULL(cluster_markaz_7,0)+IFNULL(cluster_markaz_8,0)+
                    IFNULL(cluster_electricity_1,0)+IFNULL(cluster_electricity_2,0)+IFNULL(cluster_electricity_3,0)+
                    IFNULL(cluster_commissioning,0)
                ) AS grand_total,
                COUNT(*) AS total_sites
            FROM project_summary_table
        """)
        row = cur.fetchone() or {}
        overall_progress = round(
            row["grand_total"] / row["total_sites"], 2
        ) if row.get("total_sites") else 0

    finally:
        cur.close()
        conn.close()
  
    # ------------------ Render ------------------
    return render_template(
        "admin_dashboard.html",
        total_projects=total_projects,
        completed_projects=completed_projects,
        inprogress_projects=inprogress_projects,
        not_started_projects=not_started_projects,
        onhold_projects=onhold_projects,
        drop_projects=drop_projects,
        cancelled_projects=cancelled_projects,
        cancelled_list=cancelled_list,
        pending_edits_count=pending_edits_count,
        project_list=project_list,
        commissioned_total=commissioned_total,
        total_population=total_population,
        overall_progress=overall_progress,
        milestone_standalone=milestone_standalone,
        milestone_cluster=milestone_cluster,
        role=user_role,
        username=session.get("username")
    )

@app.route("/admin_dashboard2")
def admin_dashboard2():
    global ACTIVE_ADMIN_SESSION

    # ------------------ Login Check ------------------
    user_role = session.get("user_role")
    if not user_role:
        flash("Please login first!", "warning")
        return redirect(url_for("index"))

    if user_role == "user":
        return redirect(url_for("update_project"))

    if user_role == "admin":
        if session.get("admin_token") != ACTIVE_ADMIN_SESSION:
            session.clear()
            flash("Admin session expired or active elsewhere!", "danger")
            return redirect(url_for("admin_login"))

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        # ------------------ Helpers ------------------
        def to_float(v):
            try:
                return float(v)
            except:
                return 0.0

        def norm(val):
            return (val or "").strip().lower()

        def get_count_by_status(status):
            cur.execute(
                "SELECT COUNT(*) AS total FROM project_summary_table WHERE LOWER(TRIM(status))=%s",
                (status.lower(),)
            )
            return cur.fetchone().get("total", 0)

        # ------------------ Project Counts ------------------
        # ------------------ Site Counts ------------------

        cur.execute("""SELECT COUNT(*) AS total FROM site WHERE plant_status = 1""")
        functional_projects = cur.fetchone()["total"]
        
        cur.execute("""SELECT COUNT(*) AS total FROM site WHERE plant_status = 0""")
        dysfunctional_projects = cur.fetchone()["total"]
        
        cur.execute("""SELECT COUNT(*) AS total FROM site WHERE plant_status = 2""")
        partially_functional_projects = cur.fetchone()["total"]
        
        cur.execute("""SELECT COUNT(*) AS total FROM site WHERE plant_status = 3""")
        unfunded_projects = cur.fetchone()["total"]

        cur.execute("""SELECT COUNT(DISTINCT i.site_id) AS total FROM inspection i INNER JOIN site s ON s.id = i.site_id WHERE s.status = 1""")
        inspected_projects = cur.fetchone()["total"]
        
        cur.execute("SELECT COUNT(*) AS total FROM site")
        total_projects = cur.fetchone()["total"]

        cur.execute("SELECT COUNT(*) AS total FROM site WHERE plant_type='MF'")
        mf = cur.fetchone()["total"]

        cur.execute("SELECT COUNT(*) AS total FROM site WHERE plant_type='RO'")
        ro = cur.fetchone()["total"]

        cur.execute("SELECT COUNT(*) AS total FROM site WHERE plant_type='UF'")
        uf = cur.fetchone()["total"]

        # cur.execute("SELECT COUNT(*) AS total FROM site WHERE category='Legacy Plant'")
        # legacy_plant = cur.fetchone()["total"]

        cur.execute("SELECT COUNT(*) AS total FROM site WHERE category IN ('PSPA', 'Legacy Plant')")
        pspa = cur.fetchone()["total"]

        cur.execute("SELECT COUNT(*) AS total FROM site WHERE category='Revamped'")
        revamped = cur.fetchone()["total"]
        
        # ------------------ Cancelled List ------------------
        cur.execute("SELECT * FROM cancelled_projects ORDER BY deleted_at DESC")
        cancelled_list = cur.fetchall() or []

        # ------------------ Project List ------------------
        # cur.execute("SELECT * FROM project_summary_table")
        # project_list = cur.fetchall() or []

        # ------------------ Project List (from site only) ------------------
        cur.execute("""
            SELECT
                s.id, s.name, s.zone_id, s.division_id, s.district_id, s.tehsil_id,
                s.latitude, s.longitude, s.plant_type, s.code, s.plant_status,

                -- latest inspection fields (nullable)
                i.inspection_at,
                i.image_1, i.image_2, i.image_3,
                CASE WHEN i.id IS NULL THEN 0 ELSE 1 END AS is_inspected
            FROM site s
            LEFT JOIN (
                SELECT *
                FROM (
                    SELECT
                    ins.*,
                    ROW_NUMBER() OVER (PARTITION BY ins.site_id ORDER BY ins.inspection_at DESC) AS rn
                    FROM inspection ins
                ) x
                WHERE x.rn = 1
            ) i
            ON i.site_id = s.id
        """)
        project_list = cur.fetchall() or []
        
        # Map plant_status 1/0 to Functional/Dysfunctional
        for p in project_list:
            if p["plant_status"] == 1:
                p["plant_status_str"] = "Functional"
            elif p["plant_status"] == 0:
                p["plant_status_str"] = "Dysfunctional"
            else:
                p["plant_status_str"] = "Unknown"
        

        # ------------------ Pending Edits ------------------
        cur.execute("SELECT COUNT(*) AS cnt FROM project_edits_pending WHERE status='pending'")
        pending_edits_count = cur.fetchone().get("cnt", 0)

        # ------------------ Commissioned ------------------
        cur.execute("""
            SELECT COUNT(*) AS commissioned_total 
            FROM project_summary_table 
            WHERE commissioned IS NOT NULL AND commissioned > 0
        """)
        commissioned_total = cur.fetchone().get("commissioned_total", 0)
        total_population = commissioned_total * 5500

        # ------------------ Milestones ------------------
        milestone_standalone = {
            "Civil Work": 0.0,
            "Electricity": 0.0,
            "FP Installed": 0.0,
            "Solar": 0.0,
            "Commissioned": 0.0
        }

        milestone_cluster = {
            "Civil Work": 0.0,
            "OHR": 0.0,
            "Pipeline": 0.0,
            "Markaz": 0.0,
            "Electricity": 0.0,
            "FP Installed": 0.0,
            "Solar": 0.0,
            "Commissioned": 0.0
        }

        standalone_sites = 0
        cluster_sites = 0

        # ------------------ Sum Milestones ------------------
        for p in project_list:
            category = norm(p.get("category"))

            # -------- STAND ALONE --------
            if category == "stand alone":
                standalone_sites += 1

                milestone_standalone["Civil Work"] += sum(
                    to_float(p.get(f"civil_work_{i}")) for i in range(1, 9)
                )
                milestone_standalone["Electricity"] += sum(
                    to_float(p.get(f"electricity_{i}")) for i in range(1, 4)
                )
                milestone_standalone["FP Installed"] += to_float(p.get("fp_installed"))
                milestone_standalone["Solar"] += to_float(p.get("solar"))
                milestone_standalone["Commissioned"] += to_float(p.get("commissioned"))

            # -------- CLUSTER --------
            elif category == "cluster":
                cluster_sites += 1

                milestone_cluster["Civil Work"] += sum(
                    to_float(p.get(f"cluster_civil_{i}")) for i in range(1, 10)
                )
                milestone_cluster["OHR"] += sum(
                    to_float(p.get(f"cluster_ohr_{i}")) for i in range(1, 6)
                )
                milestone_cluster["Pipeline"] += sum(
                    to_float(p.get(f"cluster_pipeline_{i}")) for i in range(1, 4)
                )
                milestone_cluster["Markaz"] += sum(
                    to_float(p.get(f"cluster_markaz_{i}")) for i in range(1, 9)
                )
                milestone_cluster["Electricity"] += sum(
                    to_float(p.get(f"cluster_electricity_{i}")) for i in range(1, 4)
                )
                milestone_cluster["FP Installed"] += to_float(p.get("fp_installed"))
                milestone_cluster["Solar"] += to_float(p.get("solar_availability"))
                milestone_cluster["Commissioned"] += to_float(p.get("cluster_commissioning"))

        # ------------------ Average per Site ------------------
        if standalone_sites > 0:
            for k in milestone_standalone:
                milestone_standalone[k] = round(
                    milestone_standalone[k] / standalone_sites, 2
                )

        if cluster_sites > 0:
            for k in milestone_cluster:
                milestone_cluster[k] = round(
                    milestone_cluster[k] / cluster_sites, 2
                )
        # per site percentage start code
        # ------------------ Per Project Progress ------------------
        civil_weights = [10, 15, 5, 20, 20, 10, 10, 10]
        electric_weights = [25, 50, 25]        

        for p in project_list:
            category = (p.get("category") or "").strip().lower()
        
            if category == "stand alone":

               civil_percent = sum(to_float(p.get(f"civil_work_{i}")) for i in range(1, 9))
               electric_percent = sum(to_float(p.get(f"electricity_{i}")) for i in range(1, 4))
           
               fp_percent = to_float(p.get("fp_installed"))      # assume already %
               solar_percent = to_float(p.get("solar"))
               commissioned_percent = to_float(p.get("commissioned"))
           
               p["progress_percent"] = round(
                   civil_percent +
                   electric_percent +
                   fp_percent +
                   solar_percent +
                   commissioned_percent,
                   1
               )        
            elif category == "cluster":
                civil_done = sum(to_float(p.get(f"cluster_civil_{i}")) for i in range(1, 10))
                ohr_done = sum(to_float(p.get(f"cluster_ohr_{i}")) for i in range(1, 6))
                pipeline_done = sum(to_float(p.get(f"cluster_pipeline_{i}")) for i in range(1, 4))
                markaz_done = sum(to_float(p.get(f"cluster_markaz_{i}")) for i in range(1, 9))
                elec_done = sum(to_float(p.get(f"cluster_electricity_{i}")) for i in range(1, 4))
                fp = to_float(p.get("fp_installed"))
                solar = to_float(p.get("solar_availability"))
                commissioned = to_float(p.get("cluster_commissioning"))
        
                p["progress_percent"] = round(
                    civil_done + ohr_done + pipeline_done + markaz_done + elec_done + fp + solar + commissioned, 1
                )
        
            else:
                p["progress_percent"] = 0
        # per site percentage end code
        # ------------------ Overall Progress ------------------
        cur.execute("""
            SELECT
                SUM(
                    IFNULL(fp_installed,0) + IFNULL(solar,0) + IFNULL(commissioned,0) +
                    IFNULL(civil_work_1,0)+IFNULL(civil_work_2,0)+IFNULL(civil_work_3,0)+IFNULL(civil_work_4,0)+
                    IFNULL(civil_work_5,0)+IFNULL(civil_work_6,0)+IFNULL(civil_work_7,0)+IFNULL(civil_work_8,0)+
                    IFNULL(electricity_1,0)+IFNULL(electricity_2,0)+IFNULL(electricity_3,0)+
                    IFNULL(cluster_civil_1,0)+IFNULL(cluster_civil_2,0)+IFNULL(cluster_civil_3,0)+IFNULL(cluster_civil_4,0)+
                    IFNULL(cluster_civil_5,0)+IFNULL(cluster_civil_6,0)+IFNULL(cluster_civil_7,0)+IFNULL(cluster_civil_8,0)+IFNULL(cluster_civil_9,0)+
                    IFNULL(cluster_ohr_1,0)+IFNULL(cluster_ohr_2,0)+IFNULL(cluster_ohr_3,0)+IFNULL(cluster_ohr_4,0)+IFNULL(cluster_ohr_5,0)+
                    IFNULL(cluster_pipeline_1,0)+IFNULL(cluster_pipeline_2,0)+IFNULL(cluster_pipeline_3,0)+
                    IFNULL(cluster_markaz_1,0)+IFNULL(cluster_markaz_2,0)+IFNULL(cluster_markaz_3,0)+IFNULL(cluster_markaz_4,0)+
                    IFNULL(cluster_markaz_5,0)+IFNULL(cluster_markaz_6,0)+IFNULL(cluster_markaz_7,0)+IFNULL(cluster_markaz_8,0)+
                    IFNULL(cluster_electricity_1,0)+IFNULL(cluster_electricity_2,0)+IFNULL(cluster_electricity_3,0)+
                    IFNULL(cluster_commissioning,0)
                ) AS grand_total,
                COUNT(*) AS total_sites
            FROM project_summary_table
        """)
        row = cur.fetchone() or {}
        overall_progress = round(
            row["grand_total"] / row["total_sites"], 2
        ) if row.get("total_sites") else 0

    finally:
        cur.close()
        conn.close()
  
    # ------------------ Render ------------------
    return render_template(
    "admin_dashboard2.html",
    total_projects=total_projects,
    functional_projects=functional_projects,
    dysfunctional_projects=dysfunctional_projects,
    partially_functional_projects=partially_functional_projects,
    unfunded_projects=unfunded_projects,
    inspected_projects=inspected_projects,
    mf=mf,
    ro=ro,
    uf=uf,
    # legacy_plant=legacy_plant,
    pspa=pspa,
    revamped=revamped,
    
   
    pending_edits_count=pending_edits_count,
    project_list=project_list,
    commissioned_total=commissioned_total,
    total_population=total_population,
    overall_progress=overall_progress,
    milestone_standalone=milestone_standalone,
    milestone_cluster=milestone_cluster,
    role=user_role,
    username=session.get("username")
)

@app.route("/api/site_counts")
def api_site_counts():
    zone_id = request.args.get("zone_id")
    division_id = request.args.get("division_id")
    district_id = request.args.get("district_id")
    tehsil_id = request.args.get("tehsil_id")  # 🔹 new

    filters = []
    params = []

    if zone_id:
        filters.append("zone_id=%s")
        params.append(zone_id)
    if division_id:
        filters.append("division_id=%s")
        params.append(division_id)
    if district_id:
        filters.append("district_id=%s")
        params.append(district_id)
    if tehsil_id:
        filters.append("tehsil_id=%s")
        params.append(tehsil_id)

    where_clause = ""
    if filters:
        where_clause = " AND " + " AND ".join(filters)

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        # Total
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE 1=1 {where_clause}", params)
        total = cur.fetchone()["total"]

        # Functional
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_status=1 {where_clause}", params)
        functional = cur.fetchone()["total"]

        # Functional PSPA
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_status=1 AND category IN ('PSPA', 'Legacy Plant') {where_clause}", params)
        functional_pspa = cur.fetchone()["total"]

        # Functional Revamped
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_status=1 AND category = 'Revamped' {where_clause}", params)
        functional_revamped = cur.fetchone()["total"]

        # Dysfunctional
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_status=0 {where_clause}", params)
        dysfunctional = cur.fetchone()["total"]

        # Dysfunctional PSPA
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_status=0 AND category IN ('PSPA', 'Legacy Plant') {where_clause}", params)
        dysfunctional_pspa = cur.fetchone()["total"]

        # Dysfunctional Revamped
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_status=0 AND category = 'Revamped' {where_clause}", params)
        dysfunctional_revamped = cur.fetchone()["total"]

        # Partially Functional
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_status=2 {where_clause}", params)
        partially_functional = cur.fetchone()["total"]

        # Unfunded
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_status=3 {where_clause}", params)
        unfunded = cur.fetchone()["total"]

        # Inspected
        cur.execute(f"SELECT COUNT(DISTINCT i.site_id) AS total FROM inspection i INNER JOIN site s ON s.id = i.site_id WHERE s.status = 1 {where_clause}", params)
        inspected = cur.fetchone()["total"]

        # MF
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_type='MF' {where_clause}", params)
        mf = cur.fetchone()["total"]

        # RO
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_type='RO' {where_clause}", params)
        ro = cur.fetchone()["total"]

        # UF
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE plant_type='UF' {where_clause}", params)
        uf = cur.fetchone()["total"]

        # # Legacy Plant
        # cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE category='Legacy Plant' {where_clause}", params)
        # legacy_plant = cur.fetchone()["total"]

        # PSPA
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE category IN ('PSPA', 'Legacy Plant') {where_clause}", params)
        pspa = cur.fetchone()["total"]

        # Revamped
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE category='Revamped' {where_clause}", params)
        revamped = cur.fetchone()["total"]

        return jsonify({
            "total": total,
            "functional": functional,
            "functional_pspa": functional_pspa,
            "functional_revamped": functional_revamped,
            "dysfunctional": dysfunctional,
            "dysfunctional_pspa": dysfunctional_pspa,
            "dysfunctional_revamped": dysfunctional_revamped,
            "partially_functional": partially_functional,
            "unfunded": unfunded,
            "inspected": inspected,
            "mf": mf,
            "ro": ro,
            "uf": uf,
            # "legacy_plant": legacy_plant,
            "pspa": pspa,
            "revamped": revamped
        })
    finally:
        cur.close()
        conn.close()

# Zone Category Matrix for Popup on Cards
@app.route("/api/zone_category_matrix")
def api_zone_category_matrix():
    """
    Returns zone-wise counts for PSPA vs Legacy Plant vs Revamped for a given plant_status.
    plant_status: 1 functional, 0 dysfunctional, 2 partially functional, 3 unfunded asset
    """
    plant_status = request.args.get("plant_status", type=int)

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        params = []
        status_filter = ""
        if plant_status is not None:
            status_filter = "AND s.plant_status = %s"
            params.append(plant_status)

        cur.execute(f"""
            SELECT
                z.id AS zone_id,
                z.name AS zone_name,

                SUM(CASE WHEN s.category = 'PSPA' THEN 1 ELSE 0 END) AS pspa,
                SUM(CASE WHEN s.category = 'Legacy Plant' THEN 1 ELSE 0 END) AS legacy_plant,
                SUM(CASE WHEN s.category = 'Revamped' THEN 1 ELSE 0 END) AS revamped

            FROM zone z
            LEFT JOIN site s
                ON s.zone_id = z.id
                {status_filter}
            GROUP BY z.id, z.name
            ORDER BY z.name
        """, params)

        rows = cur.fetchall() or []
        zones = [r["zone_name"] for r in rows]

        pspa_by_zone = [int(r["pspa"] or 0) for r in rows]
        legacy_by_zone = [int(r["legacy_plant"] or 0) for r in rows]
        revamped_by_zone = [int(r["revamped"] or 0) for r in rows]

        return jsonify({
            "zones": zones,
            "rows": [
                {"label": "PSPA", "values": pspa_by_zone, "total": sum(pspa_by_zone)},
                {"label": "Legacy Plant", "values": legacy_by_zone, "total": sum(legacy_by_zone)},
                {"label": "Revamped", "values": revamped_by_zone, "total": sum(revamped_by_zone)},
            ]
        })

    finally:
        cur.close()
        conn.close()

@app.route("/api/zone_matrix")
def api_zone_matrix():
    """
    Generic zone-wise distribution matrix.

    Filters supported:
      - plant_status: 0/1/2/3
      - plant_type: MF/RO/UF
      - inspected: 1 (only inspected sites)
      - zone_id/division_id/district_id/tehsil_id (optional cascading filters)

    Row modes:
      - mode=all            -> PSPA, Legacy Plant, Revamped
      - mode=pspa_legacy    -> PSPA, Legacy Plant
      - mode=revamped_only  -> Revamped
    """
    plant_status = request.args.get("plant_status", type=int)
    plant_type = request.args.get("plant_type")  # "MF" / "RO" / "UF"
    inspected = request.args.get("inspected", type=int)  # 1 or None
    mode = (request.args.get("mode") or "all").strip().lower()

    zone_id = request.args.get("zone_id")
    division_id = request.args.get("division_id")
    district_id = request.args.get("district_id")
    tehsil_id = request.args.get("tehsil_id")

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        params = []

        # Build JOIN filters in ON clause so zones with 0 still appear
        join_filters = ["s.zone_id = z.id"]

        if zone_id:
            join_filters.append("s.zone_id = %s")
            params.append(zone_id)
        if division_id:
            join_filters.append("s.division_id = %s")
            params.append(division_id)
        if district_id:
            join_filters.append("s.district_id = %s")
            params.append(district_id)
        if tehsil_id:
            join_filters.append("s.tehsil_id = %s")
            params.append(tehsil_id)

        if plant_status is not None:
            join_filters.append("s.plant_status = %s")
            params.append(plant_status)

        if plant_type:
            join_filters.append("s.plant_type = %s")
            params.append(plant_type)

        join_on = " AND ".join(join_filters)

        # Optional inspected join (distinct sites)
        inspected_join = ""
        inspected_guard = "1=1"
        if inspected == 1:
            inspected_join = """
                LEFT JOIN (
                    SELECT DISTINCT site_id
                    FROM inspection
                ) insp ON insp.site_id = s.id
            """
            # Your existing inspected count uses s.status = 1
            inspected_guard = "insp.site_id IS NOT NULL AND IFNULL(s.status, 1) = 1"

        # Decide which rows/columns to compute
        select_parts = []
        rows_out = []

        def add_row(label, condition_sql):
            # condition_sql is a SQL boolean expression that defines membership
            select_parts.append(f"SUM(CASE WHEN ({condition_sql}) THEN 1 ELSE 0 END) AS `{label}`")
            rows_out.append(label)

        if mode == "revamped_only":
            add_row("Revamped", f"{inspected_guard} AND s.category = 'Revamped'")
        elif mode == "pspa_legacy":
            add_row("PSPA", f"{inspected_guard} AND s.category = 'PSPA'")
            add_row("Legacy Plant", f"{inspected_guard} AND s.category = 'Legacy Plant'")
        else:
            # mode == "all" (default)
            add_row("PSPA", f"{inspected_guard} AND s.category = 'PSPA'")
            add_row("Legacy Plant", f"{inspected_guard} AND s.category = 'Legacy Plant'")
            add_row("Revamped", f"{inspected_guard} AND s.category = 'Revamped'")

        cur.execute(f"""
            SELECT
                z.id AS zone_id,
                z.name AS zone_name,
                {", ".join(select_parts)}
            FROM zone z
            LEFT JOIN site s
                ON {join_on}
            {inspected_join}
            GROUP BY z.id, z.name
            ORDER BY z.name
        """, params)

        rows = cur.fetchall() or []
        zones = [r["zone_name"] for r in rows]

        # Build payload rows in the same format your JS already expects
        out_rows = []
        for label in rows_out:
            values = [int(r.get(label) or 0) for r in rows]
            out_rows.append({"label": label, "values": values, "total": sum(values)})

        return jsonify({"zones": zones, "rows": out_rows})

    finally:
        cur.close()
        conn.close()

# KOBO TOKEN (move to env/config later)
KOBO_TOKEN = "655d3f4a81f57a77da5f6aaf18e43480c33f4e67"

def load_font(size: int, bold: bool = False):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    fonts_dir = os.path.join(base_dir, "static", "fonts")

    font_file = "arialbd.ttf" if bold else "arial.ttf"
    font_path = os.path.join(fonts_dir, font_file)

    if os.path.exists(font_path):
        return ImageFont.truetype(font_path, size)

    # fallback (should not happen if fonts exist)
    return ImageFont.load_default()

def date_only(s: str) -> str:
    if not s:
        return ""
    s = str(s).strip()
    # hard cut ISO date part
    if len(s) >= 10 and s[4] == "-" and s[7] == "-":
        return s[:10]
    if "T" in s:
        return s.split("T", 1)[0]
    if " " in s:
        return s.split(" ", 1)[0]
    return s

# KOBO IMAGE TOKENIZED WITHOUT WATERMARK
@app.route("/kobo_image_raw")
def kobo_image_raw():
    url = request.args.get("url")
    if not url:
        return "Missing URL", 400

    headers = {"Authorization": f"Token {KOBO_TOKEN}"}

    try:
        r = requests.get(url, headers=headers, timeout=(5, 60))
        if r.status_code != 200:
            return f"Error: {r.status_code}", r.status_code

        ct = r.headers.get("Content-Type", "image/jpeg")
        resp = Response(r.content, content_type=ct)
        resp.headers["Cache-Control"] = "no-store"
        return resp

    except Exception as e:
        return str(e), 500

# KOBO IMAGE TOKENIZED WITH WATERMARK
@app.route("/kobo_image")
def kobo_image():
    url = request.args.get("url")
    lat = request.args.get("lat")
    lng = request.args.get("lng")
    inspection_at = request.args.get("inspection_at")

    if not url:
        return "Missing URL", 400

    headers = {"Authorization": f"Token {KOBO_TOKEN}"}

    try:
        r = requests.get(url, headers=headers, timeout=20)
        if r.status_code != 200:
            return f"Error: {r.status_code}", r.status_code

        ct = r.headers.get("Content-Type", "image/jpeg")
        original = r.content

        # If no coords -> return original
        if not lat or not lng:
            resp = Response(original, content_type=ct)
            resp.headers["Cache-Control"] = "no-store"
            return resp

        # Parse coords
        try:
            lat_f = float(lat)
            lng_f = float(lng)
        except ValueError:
            resp = Response(original, content_type=ct)
            resp.headers["Cache-Control"] = "no-store"
            return resp

        # DATE ONLY (no time)
        ins_date = date_only(inspection_at)

        lines = [
            f"Lat: {lat_f:.6f}",
            f"Lng: {lng_f:.6f}",
        ]
        if ins_date:
            lines.append(f"Inspection: {ins_date}")

        # Open image
        img = Image.open(BytesIO(original)).convert("RGBA")
        W, H = img.size

        # 🔥 Make text *obviously* large
        font_size = max(14, min(W, H) // 28)
        font = load_font(font_size, bold=False)

        overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)

        pad = max(20, font_size // 2)
        line_spacing = max(10, font_size // 5)

        # Measure box
        max_w = 0
        total_h = 0
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            w = bbox[2] - bbox[0]
            h = bbox[3] - bbox[1]
            max_w = max(max_w, w)
            total_h += h + line_spacing
        total_h -= line_spacing

        box_w = max_w + pad * 2
        box_h = total_h + pad * 2

        # Bottom-left placement
        x0 = 30
        y0 = H - box_h - 30
        x1 = x0 + box_w
        y1 = y0 + box_h

        # Background box
        try:
            draw.rounded_rectangle((x0, y0, x1, y1), radius=24, fill=(0, 0, 0, 190))
        except Exception:
            draw.rectangle((x0, y0, x1, y1), fill=(0, 0, 0, 190))

        # Draw text lines
        y = y0 + pad
        for line in lines:
            draw.text((x0 + pad + 4, y + 4), line, font=font, fill=(0, 0, 0, 230))  # shadow
            draw.text((x0 + pad, y), line, font=font, fill=(255, 255, 255, 255))    # main
            bbox = draw.textbbox((0, 0), line, font=font)
            y += (bbox[3] - bbox[1]) + line_spacing

        out_img = Image.alpha_composite(img, overlay)

        out = BytesIO()
        ct_lower = (ct or "image/jpeg").lower()

        if "png" in ct_lower:
            out_img.save(out, format="PNG", optimize=True)
            resp = Response(out.getvalue(), content_type="image/png")
        else:
            out_img.convert("RGB").save(out, format="JPEG", quality=92, optimize=True)
            resp = Response(out.getvalue(), content_type="image/jpeg")

        resp.headers["Cache-Control"] = "no-store"
        return resp

    except Exception as e:
        return str(e), 500

# Sites List Pagination

@app.route("/api/sites")
def api_sites():
    zone_id = request.args.get("zone_id")
    division_id = request.args.get("division_id")
    district_id = request.args.get("district_id")
    tehsil_id = request.args.get("tehsil_id")

    # ⭐ ADD THESE
    code = request.args.get("code")
    name = request.args.get("name")
    plant_type = request.args.get("plant_type")
    category = request.args.get("category")

    page = int(request.args.get("page", 1))
    per_page = int(request.args.get("per_page", 10))
    per_page = max(1, min(per_page, 100))
    offset = (page - 1) * per_page

    filters = []
    params = []

    if zone_id:
        filters.append("zone_id=%s")
        params.append(zone_id)
    if division_id:
        filters.append("division_id=%s")
        params.append(division_id)
    if district_id:
        filters.append("district_id=%s")
        params.append(district_id)
    if tehsil_id:
        filters.append("tehsil_id=%s")
        params.append(tehsil_id)
    # ⭐ SEARCH FILTERS
    if code:
        filters.append("code LIKE %s")
        params.append(f"%{code}%")
    
    if name:
        filters.append("name LIKE %s")
        params.append(f"%{name}%")
    
    if plant_type:
        filters.append("plant_type=%s")
        params.append(plant_type)
    
    if category:
       filters.append("LOWER(category) = LOWER(%s)")
       params.append(category)


    where_clause = ""
    if filters:
        where_clause = " AND " + " AND ".join(filters)

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        cur.execute(f"SELECT COUNT(*) AS total FROM site WHERE 1=1 {where_clause}", params)
        total = cur.fetchone()["total"]
        total_pages = ceil(total / per_page) if total else 1

        cur.execute(
            f"""
            SELECT id,code, name, plant_status, plant_type, category,
                   zone_id, division_id, district_id, tehsil_id,
                   latitude, longitude
            FROM site
            WHERE 1=1 {where_clause}
            ORDER BY name ASC
            LIMIT %s OFFSET %s
            """,
            params + [int(per_page), int(offset)]
        )
        rows = cur.fetchall()

        status_map = {
            1: "Functional",
            0: "Dysfunctional",
            2: "Partially Functional",
            3: "Standard Asset"
        }

        items = []
        for r in rows:
            items.append({
                "id": r["id"],
                "code": r.get("code"),
                "name": r.get("name"),
                "plant_status": r.get("plant_status"),
                "plant_status_str": status_map.get(r.get("plant_status"), "Unknown"),
                "plant_type": r.get("plant_type"),
                "category": r.get("category"),
                "latitude": r.get("latitude"),
                "longitude": r.get("longitude"),
                "zone_id": r.get("zone_id"),
                "division_id": r.get("division_id"),
                "district_id": r.get("district_id"),
                "tehsil_id": r.get("tehsil_id"),
            })

        from_idx = offset + 1 if total else 0
        to_idx = min(offset + per_page, total) if total else 0

        return jsonify({
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": total_pages,
            "from": from_idx,
            "to": to_idx,
            "items": items
        })
    finally:
        cur.close()
        conn.close()
# ------------------------------------------------------------------
# -------------------------- Site View -----------------------------
# ------------------------------------------------------------------
@app.route("/site/<int:id>")
def site_detail(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Site + names
    cursor.execute("""
        SELECT s.*,
               z.name AS zone_name,
               dv.name AS division_name,
               d.name AS district_name,
               t.name AS tehsil_name
        FROM site s
        LEFT JOIN zone z      ON z.id = s.zone_id
        LEFT JOIN division dv ON dv.id = s.division_id
        LEFT JOIN district d  ON d.id = s.district_id
        LEFT JOIN tehsil t    ON t.id = s.tehsil_id
        WHERE s.id = %s
    """, (id,))
    site = cursor.fetchone()

    if not site:
        cursor.close()
        conn.close()
        return "Site not found", 404

    # Inspection history (latest first)
    cursor.execute("""
        SELECT
            id,
            inspection_at,
            image_1, image_2, image_3,
            status
        FROM inspection
        WHERE site_id = %s AND status = 1
        ORDER BY inspection_at DESC
        LIMIT 50
    """, (id,))
    inspections = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("site_view.html", site=site, inspections=inspections)

# ------------------------------------------------------------------
# -------------------------- Site Edit -----------------------------
# ------------------------------------------------------------------
@app.route("/site/edit/<int:id>", methods=["GET", "POST"])
def edit_site(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        name = request.form.get("name")
        code = request.form.get("code")
        category = request.form.get("category")
        plant_type = request.form.get("plant_type")
        plant_status = request.form.get("plant_status")

        cursor.execute("""
            UPDATE site
            SET name = %s,
                code = %s,
                category = %s,
                plant_type = %s,
                plant_status = %s
            WHERE id = %s
        """, (name, code, category, plant_type, plant_status, id))

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("site_list"))

    # GET request
    cursor.execute("SELECT * FROM site WHERE id = %s", (id,))
    site = cursor.fetchone()

    cursor.close()
    conn.close()

    if not site:
        return "Site not found", 404

    return render_template("site_edit.html", site=site)


# ------------------------------------------------------------------ #
# ---------------------- CSV Export Route -------------------------- #
# ------------------------------------------------------------------ #
@app.route("/site_list/export/csv")
def export_sites_csv():
    where_clause, params = build_sites_list_where_and_params(request.args)

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        data_query = f"""
            SELECT
                s.*,
                z.name AS zone_name,
                dv.name AS division_name,
                d.name AS district_name,
                t.name AS tehsil_name,

                li.inspection_at AS last_inspection_at,
                li.image_1 AS last_image_1,
                li.image_2 AS last_image_2,
                li.image_3 AS last_image_3
            FROM site s
            LEFT JOIN zone z      ON z.id = s.zone_id
            LEFT JOIN division dv ON dv.id = s.division_id
            LEFT JOIN district d  ON d.id = s.district_id
            LEFT JOIN tehsil t    ON t.id = s.tehsil_id

            LEFT JOIN (
                SELECT i1.*
                FROM inspection i1
                INNER JOIN (
                    SELECT site_id, MAX(inspection_at) AS max_inspection_at
                    FROM inspection
                    WHERE status = 1
                    GROUP BY site_id
                ) i2
                  ON i2.site_id = i1.site_id
                 AND (
                      (i1.inspection_at = i2.max_inspection_at)
                      OR (i1.inspection_at IS NULL AND i2.max_inspection_at IS NULL)
                 )
                WHERE i1.status = 1
            ) li ON li.site_id = s.id

            {where_clause}
            ORDER BY s.id DESC
        """
        cursor.execute(data_query, params)
        rows = cursor.fetchall()

        out = StringIO()
        writer = csv.writer(out)

        headers = [
            "#",  # ✅ numbering column
            "code", "name", "zone", "division", "district", "tehsil",
            "category", "plant_type", "latitude", "longitude",
            "last_inspection_at", "plant_status"
        ]
        writer.writerow(headers)

        status_map = {
            1: "Functional",
            0: "Dysfunctional",
            2: "Partially Functional",
            3: "Unfunded"
        }

        for idx, r in enumerate(rows, start=1):
            last_dt = r.get("last_inspection_at")
            last_str = last_dt.strftime("%Y-%m-%d") if last_dt else ""

            # (kept from your code, even though not exported)
            has_imgs = any([
                (r.get("last_image_1") or "").strip(),
                (r.get("last_image_2") or "").strip(),
                (r.get("last_image_3") or "").strip(),
            ])

            writer.writerow([
                idx,  # ✅ numbering value
                r.get("code") or "",
                r.get("name") or "",
                r.get("zone_name") or r.get("zone_id") or "",
                r.get("division_name") or r.get("division_id") or "",
                r.get("district_name") or r.get("district_id") or "",
                r.get("tehsil_name") or r.get("tehsil_id") or "",
                r.get("category") or "",
                r.get("plant_type") or "",
                r.get("latitude") or "",
                r.get("longitude") or "",
                last_str,
                status_map.get(r.get("plant_status"), "Unknown"),
            ])

        filename = f"sites_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        resp = Response(out.getvalue(), mimetype="text/csv")
        resp.headers["Content-Disposition"] = f'attachment; filename="{filename}"'
        resp.headers["Cache-Control"] = "no-store"
        return resp

    finally:
        cursor.close()
        conn.close()


# ------------------------------------------------------------------ #
# ---------------------- PDF Export Route -------------------------- #
# ------------------------------------------------------------------ #
@app.route("/site_list/export/pdf")
def export_sites_pdf():
    where_clause, params = build_sites_list_where_and_params(request.args)

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        data_query = f"""
            SELECT
                s.code, s.name, s.category, s.plant_type, s.plant_status,
                s.latitude, s.longitude,
                z.name AS zone_name,
                dv.name AS division_name,
                d.name AS district_name,
                t.name AS tehsil_name,
                li.inspection_at AS last_inspection_at
            FROM site s
            LEFT JOIN zone z      ON z.id = s.zone_id
            LEFT JOIN division dv ON dv.id = s.division_id
            LEFT JOIN district d  ON d.id = s.district_id
            LEFT JOIN tehsil t    ON t.id = s.tehsil_id
            LEFT JOIN (
                SELECT i1.*
                FROM inspection i1
                INNER JOIN (
                    SELECT site_id, MAX(inspection_at) AS max_inspection_at
                    FROM inspection
                    WHERE status = 1
                    GROUP BY site_id
                ) i2
                  ON i2.site_id = i1.site_id
                 AND (
                      (i1.inspection_at = i2.max_inspection_at)
                      OR (i1.inspection_at IS NULL AND i2.max_inspection_at IS NULL)
                 )
                WHERE i1.status = 1
            ) li ON li.site_id = s.id
            {where_clause}
            ORDER BY s.id DESC
        """
        cursor.execute(data_query, params)
        rows = cursor.fetchall()

        buffer = BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=landscape(A4),
            leftMargin=18, rightMargin=18, topMargin=12, bottomMargin=12
        )

        styles = getSampleStyleSheet()
        elems = []

        elems.append(Paragraph("Sites List Export", styles["Title"]))
        elems.append(Paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles["Normal"]))

        filters_summary = ", ".join([f"{k}={v}" for k, v in request.args.items() if v not in ("", None)])
        elems.append(Paragraph(f"Filters: {filters_summary if filters_summary else 'None (All records)'}", styles["Normal"]))
        elems.append(Spacer(1, 10))

        status_map = {
            1: "Functional",
            0: "Dysfunctional",
            2: "Partially Functional",
            3: "Unfunded"
        }

        # Wrap ONLY name, but keep it the same size as the whole table
        name_style = styles["Normal"]
        name_style.fontSize = 6
        name_style.leading = 7

        def esc(s: str) -> str:
            s = (s or "")
            return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

        def name_para(text: str) -> Paragraph:
            return Paragraph(esc(text), name_style)

        table_data = [[
            "#",  # ✅ numbering column
            "Code", "Name", "Zone", "Division", "District", "Tehsil",
            "Category", "Plant Type", "Latitude", "Longitude",
            "Last Inspection", "Plant Status"
        ]]

        for idx, r in enumerate(rows, start=1):
            last_dt = r.get("last_inspection_at")
            last_str = last_dt.strftime("%Y-%m-%d") if last_dt else "-"

            table_data.append([
                str(idx),  # ✅ numbering value
                r.get("code") or "",
                name_para(r.get("name") or ""),
                r.get("zone_name") or "",
                r.get("division_name") or "",
                r.get("district_name") or "",
                r.get("tehsil_name") or "",
                r.get("category") or "",
                r.get("plant_type") or "",
                str(r.get("latitude") or ""),
                str(r.get("longitude") or ""),
                last_str,
                status_map.get(r.get("plant_status"), "Unknown"),
            ])

        # IMPORTANT: make table slightly narrower than doc frame
        slack = 0.90
        available_w = doc.width * slack

        # ✅ Updated fractions (added numbering column at start)
        fractions = [
            0.03,  # #
            0.06,  # Code
            0.28,  # Name
            0.06,  # Zone
            0.09,  # Division
            0.09,  # District
            0.09,  # Tehsil
            0.07,  # Category
            0.06,  # Plant Type
            0.06,  # Latitude
            0.06,  # Longitude
            0.07,  # Last Inspection
            0.08,  # Plant Status
        ]
        # sums to 1.00

        col_widths = [available_w * f for f in fractions]
        tbl = Table(table_data, repeatRows=1, colWidths=col_widths)

        tbl.hAlign = "LEFT"

        tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
            ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

            ("FONTSIZE", (0, 0), (-1, 0), 6),
            ("FONTSIZE", (0, 1), (-1, -1), 6),

            ("VALIGN", (0, 0), (-1, -1), "TOP"),

            ("LEFTPADDING", (0, 0), (-1, -1), 2),
            ("RIGHTPADDING", (0, 0), (-1, -1), 2),
            ("TOPPADDING", (0, 0), (-1, -1), 1),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 1),

            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.whitesmoke]),
        ]))

        elems.append(tbl)
        doc.build(elems)

        filename = f"sites_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        pdf_bytes = buffer.getvalue()

        resp = Response(pdf_bytes, mimetype="application/pdf")
        resp.headers["Content-Disposition"] = f'attachment; filename="{filename}"'
        resp.headers["Cache-Control"] = "no-store"
        return resp

    finally:
        cursor.close()
        conn.close()

# ------------------------------------------------------------------
# ---------------------- Sites List Helper -------------------------
# ------------------------------------------------------------------
def build_sites_list_where_and_params(args):
    # Base site filters (site table)
    filters = {
        "zone_id": args.get("zone_id"),
        "division_id": args.get("division_id"),
        "district_id": args.get("district_id"),
        "tehsil_id": args.get("tehsil_id"),
        "category": args.get("category"),
        "plant_type": args.get("plant_type"),
        "status": args.get("status"),
        "plant_status": args.get("plant_status"),
        "name": args.get("name"),
        "code": args.get("code"),
        "latitude": args.get("latitude"),
        "longitude": args.get("longitude"),
    }

    inspection_from = args.get("inspection_from")  # YYYY-MM-DD
    inspection_to = args.get("inspection_to")      # YYYY-MM-DD
    has_image = args.get("has_image")              # "1" / "0" / ""

    conditions = []
    params = []

    # site.* filters
    for col, val in filters.items():
        if val not in (None, "", "null"):
            if col in ["name", "code"]:
                conditions.append(f"s.{col} LIKE %s")
                params.append(f"%{val}%")
            elif col in ["latitude", "longitude"]:
                conditions.append(f"s.{col} = %s")
                params.append(val)
            else:
                conditions.append(f"s.{col} = %s")
                params.append(val)

    # latest inspection date range (li.inspection_at)
    if inspection_from not in (None, "", "null"):
        conditions.append("li.inspection_at >= %s")
        params.append(inspection_from)

    if inspection_to not in (None, "", "null"):
        conditions.append("li.inspection_at < DATE_ADD(%s, INTERVAL 1 DAY)")
        params.append(inspection_to)

    # has_image filter (li.image_1..3)
    if has_image == "1":
        conditions.append("""
            (
              (li.image_1 IS NOT NULL AND li.image_1 <> '')
              OR (li.image_2 IS NOT NULL AND li.image_2 <> '')
              OR (li.image_3 IS NOT NULL AND li.image_3 <> '')
            )
        """)
    elif has_image == "0":
        conditions.append("""
            (
              (li.image_1 IS NULL OR li.image_1 = '')
              AND (li.image_2 IS NULL OR li.image_2 = '')
              AND (li.image_3 IS NULL OR li.image_3 = '')
            )
        """)

    where_clause = "WHERE " + " AND ".join([c.strip() for c in conditions]) if conditions else ""
    return where_clause, params

# ------------------------------------------------------------------
# ------------------------- Sites List -----------------------------
# ------------------------------------------------------------------
@app.route("/site_list")
def sites_list():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Pagination
    page = request.args.get("page", 1, type=int)
    per_page = 20
    offset = (page - 1) * per_page

    # ----------------------------
    # Base site filters (site table)
    # ----------------------------
    filters = {
        "zone_id": request.args.get("zone_id"),
        "division_id": request.args.get("division_id"),
        "district_id": request.args.get("district_id"),
        "tehsil_id": request.args.get("tehsil_id"),
        "category": request.args.get("category"),
        "plant_type": request.args.get("plant_type"),
        "status": request.args.get("status"),
        "plant_status": request.args.get("plant_status"),
        "name": request.args.get("name"),
        "code": request.args.get("code"),
        "latitude": request.args.get("latitude"),
        "longitude": request.args.get("longitude"),
    }

    # NEW filters (latest inspection / images)
    inspection_from = request.args.get("inspection_from")  # YYYY-MM-DD
    inspection_to = request.args.get("inspection_to")      # YYYY-MM-DD
    has_image = request.args.get("has_image")              # "1" / "0" / ""

    conditions = []
    params = []

    # site.* filters
    for col, val in filters.items():
        if val not in (None, "", "null"):
            if col in ["name", "code"]:
                conditions.append(f"s.{col} LIKE %s")
                params.append(f"%{val}%")
            elif col in ["latitude", "longitude"]:
                conditions.append(f"s.{col} = %s")
                params.append(val)
            else:
                conditions.append(f"s.{col} = %s")
                params.append(val)

    # ----------------------------
    # NEW: latest inspection date range (li.inspection_at)
    # ----------------------------
    if inspection_from not in (None, "", "null"):
        # include only sites whose latest inspection date is >= from
        conditions.append("li.inspection_at >= %s")
        params.append(inspection_from)

    if inspection_to not in (None, "", "null"):
        # include whole 'to' date (inclusive) by comparing to next day
        conditions.append("li.inspection_at < DATE_ADD(%s, INTERVAL 1 DAY)")
        params.append(inspection_to)

    # ----------------------------
    # NEW: has_image filter for latest inspection images (li.image_1..3)
    # NOTE: handles NULL and empty-string cases.
    # ----------------------------
    if has_image == "1":
        conditions.append("""
            (
              (li.image_1 IS NOT NULL AND li.image_1 <> '')
              OR (li.image_2 IS NOT NULL AND li.image_2 <> '')
              OR (li.image_3 IS NOT NULL AND li.image_3 <> '')
            )
        """)
    elif has_image == "0":
        conditions.append("""
            (
              (li.image_1 IS NULL OR li.image_1 = '')
              AND (li.image_2 IS NULL OR li.image_2 = '')
              AND (li.image_3 IS NULL OR li.image_3 = '')
            )
        """)

    where_clause = "WHERE " + " AND ".join([c.strip() for c in conditions]) if conditions else ""

    # ----------------------------
    # Count query
    # IMPORTANT: include the same joins as the data query because we filter on li.*
    # ----------------------------
    count_query = f"""
        SELECT COUNT(*) AS total
        FROM site s
        LEFT JOIN (
            SELECT i1.*
            FROM inspection i1
            INNER JOIN (
                SELECT site_id, MAX(inspection_at) AS max_inspection_at
                FROM inspection
                WHERE status = 1
                GROUP BY site_id
            ) i2
              ON i2.site_id = i1.site_id
             AND (
                  (i1.inspection_at = i2.max_inspection_at)
                  OR (i1.inspection_at IS NULL AND i2.max_inspection_at IS NULL)
             )
            WHERE i1.status = 1
        ) li ON li.site_id = s.id
        {where_clause}
    """
    cursor.execute(count_query, params)
    total_records = cursor.fetchone()["total"]
    total_pages = (total_records + per_page - 1) // per_page

    # ----------------------------
    # Data query
    # ----------------------------
    data_query = f"""
        SELECT
            s.*,
            z.name AS zone_name,
            dv.name AS division_name,
            d.name AS district_name,
            t.name AS tehsil_name,

            li.inspection_at AS last_inspection_at,
            li.image_1 AS last_image_1,
            li.image_2 AS last_image_2,
            li.image_3 AS last_image_3

        FROM site s
        LEFT JOIN zone z      ON z.id = s.zone_id
        LEFT JOIN division dv ON dv.id = s.division_id
        LEFT JOIN district d  ON d.id = s.district_id
        LEFT JOIN tehsil t    ON t.id = s.tehsil_id

        -- latest inspection per site
        LEFT JOIN (
            SELECT i1.*
            FROM inspection i1
            INNER JOIN (
                SELECT site_id, MAX(inspection_at) AS max_inspection_at
                FROM inspection
                WHERE status = 1
                GROUP BY site_id
            ) i2
              ON i2.site_id = i1.site_id
             AND (
                  (i1.inspection_at = i2.max_inspection_at)
                  OR (i1.inspection_at IS NULL AND i2.max_inspection_at IS NULL)
             )
            WHERE i1.status = 1
        ) li ON li.site_id = s.id

        {where_clause}
        ORDER BY s.id DESC
        LIMIT %s OFFSET %s
    """
    cursor.execute(data_query, params + [per_page, offset])
    sites = cursor.fetchall()

    # Dropdowns (id + name)
    cursor.execute("SELECT id, name FROM zone ORDER BY name")
    zones = cursor.fetchall()

    cursor.execute("SELECT id, name FROM division ORDER BY name")
    divisions = cursor.fetchall()

    cursor.execute("SELECT id, name FROM district ORDER BY name")
    districts = cursor.fetchall()

    cursor.execute("SELECT id, name FROM tehsil ORDER BY name")
    tehsils = cursor.fetchall()

    # category & plant_type dropdowns from site table
    cursor.execute("SELECT DISTINCT category FROM site WHERE category IS NOT NULL ORDER BY category")
    categories = [r["category"] for r in cursor.fetchall()]

    cursor.execute("SELECT DISTINCT plant_type FROM site WHERE plant_type IS NOT NULL ORDER BY plant_type")
    plants = [r["plant_type"] for r in cursor.fetchall()]

    cursor.close()
    conn.close()

    return render_template(
        "site_list.html",
        sites=sites,
        zones=zones,
        divisions=divisions,
        districts=districts,
        tehsils=tehsils,
        categories=categories,
        plants=plants,
        total_pages=total_pages,
        page=page,
        offset=offset
    )

# 🔹 Get zones code new dashbord admin_dashbord selctor 
@app.route("/db/zones")
def get_zones():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT id, name FROM zone ORDER BY name")
        zones = [{"id": row["id"], "name": row["name"]} for row in cur.fetchall()]
        return jsonify(zones)
    finally:
        cur.close()
        conn.close()


# 🔹 Get divisions by zone_id
@app.route("/db/divisions/<int:zone_id>")
def get_divisions(zone_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT id, name FROM division WHERE zone_id=%s ORDER BY name", (zone_id,))
        divisions = [{"id": row["id"], "name": row["name"]} for row in cur.fetchall()]
        return jsonify(divisions)
    finally:
        cur.close()
        conn.close()


# 🔹 Get districts by division_id
@app.route("/db/districts/<int:division_id>")
def get_districts(division_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT id, name FROM district WHERE division_id=%s ORDER BY name", (division_id,))
        districts = [{"id": row["id"], "name": row["name"]} for row in cur.fetchall()]
        return jsonify(districts)
    finally:
        cur.close()
        conn.close()


# 🔹 Get tehsils by district_id
@app.route("/db/tehsils/<int:district_id>")
def get_tehsils(district_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT id, name FROM tehsil WHERE district_id=%s ORDER BY name", (district_id,))
        tehsils = [{"id": row["id"], "name": row["name"]} for row in cur.fetchall()]
        return jsonify(tehsils)
    finally:
        cur.close()
        conn.close()

# 🔹 Get zones code new dashbord admin_dashbord selctor  end code
# new dashbord code flask main end


# district wise site progress code start here
def f(v):
    try:
        return float(v)
    except:
        return 0.0
def calc_standalone(p):
    civil = sum(f(p.get(f"civil_work_{i}")) for i in range(1, 9))
    electric = sum(f(p.get(f"electricity_{i}")) for i in range(1, 4))
    fp = f(p.get("fp_installed"))
    solar = f(p.get("solar"))
    comm = f(p.get("commissioned"))

    return round(civil + electric + fp + solar + comm, 1)


def calc_cluster(p):
    return round(
        sum(f(p.get(f"cluster_civil_{i}")) for i in range(1, 10)) +
        sum(f(p.get(f"cluster_ohr_{i}")) for i in range(1, 6)) +
        sum(f(p.get(f"cluster_pipeline_{i}")) for i in range(1, 4)) +
        sum(f(p.get(f"cluster_markaz_{i}")) for i in range(1, 9)) +
        sum(f(p.get(f"cluster_electricity_{i}")) for i in range(1, 4)) +
        f(p.get("fp_installed")) +
        f(p.get("solar_availability")) +
        f(p.get("cluster_commissioning")),
        1
    )
@app.route("/district_sites/<district>")
@login_required
def district_sites(district):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        cur.execute("""
            SELECT
                id,
                name,
                district,
                category,

                civil_work_1, civil_work_2, civil_work_3, civil_work_4,
                civil_work_5, civil_work_6, civil_work_7, civil_work_8,
                electricity_1, electricity_2, electricity_3,
                fp_installed,
                solar,
                commissioned,

                cluster_civil_1, cluster_civil_2, cluster_civil_3, cluster_civil_4,
                cluster_civil_5, cluster_civil_6, cluster_civil_7, cluster_civil_8, cluster_civil_9,
                cluster_ohr_1, cluster_ohr_2, cluster_ohr_3, cluster_ohr_4, cluster_ohr_5,
                cluster_pipeline_1, cluster_pipeline_2, cluster_pipeline_3,
                cluster_markaz_1, cluster_markaz_2, cluster_markaz_3, cluster_markaz_4,
                cluster_markaz_5, cluster_markaz_6, cluster_markaz_7, cluster_markaz_8,
                cluster_electricity_1, cluster_electricity_2, cluster_electricity_3,
                cluster_commissioning
            FROM project_summary_table
            WHERE TRIM(LOWER(district)) = TRIM(LOWER(%s))
        """, (district,))

        rows = cur.fetchall() or []

        result = []
        for r in rows:
            progress = (
                calc_standalone(r)
                if r["category"].lower() == "stand alone"
                else calc_cluster(r)
            )

            result.append({
                "id": r["id"],
                "name": r["name"],
                "category": r["category"],
                "progress": progress,
                "raw": r
            })

        return jsonify(result)

    finally:
        cur.close()
        conn.close()
# district wise site progress code end

@app.route("/zone_progress_data")
def zone_progress_data():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("""
            SELECT zone,
                    COUNT(*) AS total_sites,   -- 🔥 NEW

                   SUM(CASE WHEN LOWER(TRIM(status))='completed' THEN 1 ELSE 0 END) AS completed,
                   SUM(CASE WHEN LOWER(TRIM(status))='in progress' THEN 1 ELSE 0 END) AS in_progress,
                   SUM(CASE WHEN LOWER(TRIM(status))='on hold' THEN 1 ELSE 0 END) AS on_hold,
                   SUM(CASE WHEN LOWER(TRIM(status))='drop site' THEN 1 ELSE 0 END) AS drop_site
            FROM (
                SELECT id, zone, status FROM project_summary_table
                UNION ALL
                SELECT project_id AS id, zone, 'Drop Site' AS status FROM drop_projects
                UNION ALL
                SELECT project_id AS id, zone, 'On Hold Site' AS status FROM onhold_projects
            ) AS combined
            GROUP BY zone
        """)
        zone_data = cur.fetchall() or []
    finally:
        cur.close()
        conn.close()

    return {"zones": zone_data}  # JSON response


@app.route("/district_progress_data")
def district_progress_data():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("""
            SELECT district,

                   COUNT(DISTINCT id) AS total_sites,

                   SUM(CASE WHEN LOWER(TRIM(status))='completed' THEN 1 ELSE 0 END) AS completed,
                   SUM(CASE WHEN LOWER(TRIM(status))='in progress' THEN 1 ELSE 0 END) AS in_progress,
                   SUM(CASE WHEN LOWER(TRIM(status))='on hold site' THEN 1 ELSE 0 END) AS on_hold,
                   SUM(CASE WHEN LOWER(TRIM(status))='drop site' THEN 1 ELSE 0 END) AS drop_site

            FROM (
                SELECT id, district, status FROM project_summary_table
                UNION ALL
                SELECT project_id AS id, district, 'Drop Site' AS status FROM drop_projects
                UNION ALL
                SELECT project_id AS id, district, 'On Hold Site' AS status FROM onhold_projects
            ) AS combined

            GROUP BY district
            ORDER BY district
        """)
        district_data = cur.fetchall() or []
    finally:
        cur.close()
        conn.close()

    return {"districts": district_data}


@app.route("/contractor_progress_data")
def contractor_progress_data():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("""
            SELECT contractor,
                   COUNT(*) AS total_sites,   -- 🔥 NEW
             
                   SUM(CASE WHEN LOWER(TRIM(status))='completed' THEN 1 ELSE 0 END) AS completed,
                   SUM(CASE WHEN LOWER(TRIM(status))='in progress' THEN 1 ELSE 0 END) AS in_progress,
                   SUM(CASE WHEN LOWER(TRIM(status))='on hold' THEN 1 ELSE 0 END) AS on_hold,
                   SUM(CASE WHEN LOWER(TRIM(status))='drop site' THEN 1 ELSE 0 END) AS drop_site
            FROM (
                SELECT id, contractor, status FROM project_summary_table
                UNION ALL
                SELECT project_id AS id, contractor, 'Drop Site' AS status FROM drop_projects
                UNION ALL
                SELECT project_id AS id, contractor, 'On Hold Site' AS status FROM onhold_projects
            ) AS combined
            GROUP BY contractor
            ORDER BY contractor
        """)
        contractor_data = cur.fetchall() or []
    finally:
        cur.close()
        conn.close()

    return {"contractors": contractor_data}


@app.route("/package_progress_data")
@requires_permission("view_progress")
def package_progress_data():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT cluster AS package,
                COUNT(*) AS total_sites,   -- 🔥 NEW
               SUM(CASE WHEN status='Completed' THEN 1 ELSE 0 END) AS completed,
               SUM(CASE WHEN status='In Progress' THEN 1 ELSE 0 END) AS in_progress,
               SUM(CASE WHEN status='On Hold' THEN 1 ELSE 0 END) AS on_hold,
               SUM(CASE WHEN status='Drop Site' THEN 1 ELSE 0 END) AS drop_site
        FROM project_summary_table
        GROUP BY cluster
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return {"packages": data}





# --------------------- Logout ---------------------
# --------------------- Logout ---------------------
# @app.route("/logout")
# def logout():
#     global ACTIVE_ADMIN_SESSION

#     # Clear admin global session only if same device
#     if session.get("admin_token") == ACTIVE_ADMIN_SESSION:
#         ACTIVE_ADMIN_SESSION = None

#     session.clear()
#     return redirect(url_for("index"))
@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully!", "success")
    return redirect(url_for("index"))

@app.route("/forgot_password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        email = request.form.get("email")
        flash("Password reset link sent to your email!", "success")
        return redirect(url_for("user_login"))
    return render_template("forgot_password.html")

@app.route("/download_project/<int:id>")
def download_project(id):
    format = request.args.get("format", "pdf").lower()

    visible_columns = [
        'id', 'name', 'code', 'title', 'description', 'plant_type', 'category',
        'work_order_date', 'source', 'land_ownership', 'solar_availability',
        'zone', 'division', 'district', 'tehsil', 'na', 'pp', 'uc',
        'latitude', 'longitude', 'contractor', 'contractor_contact',
        'elec_ref_no', 'population_count', 'status', 'remarks'
    ]

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    # ---------------- Fetch single project ----------------
    cur.execute(f"SELECT {', '.join(visible_columns)} FROM project_summary_table WHERE id=%s", (id,))
    project = cur.fetchone()
    conn.close()

    if not project:
        abort(404, "Project not found")

    # ---------------- PDF Download (4-column form layout with proper text wrapping) ----------------
    # ---------------- PDF Download (4-column form layout with proper spacing) ----------------
    if format == "pdf":
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import A4
        buffer = io.BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        width, height = A4
        
        # Title
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height - 40, "PROJECT DETAILS FORM")
        c.setFont("Helvetica", 10)
        
        # Starting position
        y = height - 80
        line_height = 35  # Increased line height for more space
        col_width = (width - 100) / 4  # 4 columns with margins
        
        # Define fields in groups of 4 for each row
        field_groups = [
            [
                ("ID", project.get('id', '-')),
                ("Name", project.get('name', '-')),
                ("Description", project.get('description', '-')),
                ("Plant Type", project.get('plant_type', '-'))
            ],
            [
                ("Source", project.get('source', '-')),
                ("Land Ownership", project.get('land_ownership', '-')),
                ("Division", project.get('division', '-')),
                ("District", project.get('district', '-'))
            ],
            [
                ("PP", project.get('pp', '-')),
                ("UC", project.get('uc', '-')),
                ("Contractor", project.get('contractor', '-')),
                ("Contractor Contact", project.get('contractor_contact', '-'))
            ],
            [
                ("Status", project.get('status', '-')),
                ("Remarks", project.get('remarks', '-')),
                ("Code", project.get('code', '-')),
                ("Title", project.get('title', '-'))
            ],
            [
                ("Category", project.get('category', '-')),
                ("Work Order Date", project.get('work_order_date', '-')),
                ("Solar Availability", project.get('solar_availability', '-')),
                ("Zone", project.get('zone', '-'))
            ],
            [
                ("Tehsil", project.get('tehsil', '-')),
                ("NA", project.get('na', '-')),
                ("Latitude", project.get('latitude', '-')),
                ("Longitude", project.get('longitude', '-'))
            ],
            [
                ("Elec. Con. Reference No.", project.get('elec_ref_no', '-')),
                ("Population Count", project.get('population_count', '-')),
                ("Status",project.get( 'status','-')),
                ("Remarks",project.get('remarks','-'))
            ]
        ]
        
        # Function to wrap text and return lines
        def wrap_text(text, font, font_size, max_width):
            words = str(text).split(' ')
            lines = []
            current_line = []
            
            for word in words:
                test_line = ' '.join(current_line + [word])
                test_width = c.stringWidth(test_line, font, font_size)
                if test_width <= max_width:
                    current_line.append(word)
                else:
                    if current_line:
                        lines.append(' '.join(current_line))
                    current_line = [word]
            
            if current_line:
                lines.append(' '.join(current_line))
            
            return lines
        
        # Function to draw wrapped text in box
        def draw_text_in_box(c, x, y, text, font_size, box_width, box_height):
            lines = wrap_text(text, "Helvetica", font_size, box_width - 6)
            
            # Calculate starting Y position (top-aligned)
            start_y = y - 5  # Start from top of box with small margin
            
            # Draw each line
            for i, line in enumerate(lines):
                if i * font_size * 1.2 < box_height - 10:  # Check if within box height
                    c.drawString(x + 3, start_y - (i * font_size * 1.2), line)
            
            return len(lines)
        
        # Draw fields in 4-column layout with proper spacing
        for row in field_groups:
            x = 50  # Start from left margin
            
            for i, (label, value) in enumerate(row):
                if label:  # Only draw if label is not empty
                    # Draw label (bold and larger with more space)
                    c.setFont("Helvetica-Bold", 11)
                    label_y = y + 5  # Label position above the box
                    c.drawString(x, label_y, f"{label}:")
                    
                    # Prepare value text
                    value_str = str(value) if value is not None else '-'
                    
                    # Set font for value
                    c.setFont("Helvetica", 10)
                    
                    # Calculate box dimensions
                    box_width = col_width - 12
                    box_height = 22  # Fixed height
                    box_y = y - 18  # Box position below label with space
                    
                    # Draw box with background
                    c.rect(x, box_y, box_width, box_height, fill=0)
                    
                    # Draw text inside box
                    draw_text_in_box(c, x, box_y + box_height - 5, value_str, 10, box_width, box_height)
                
                x += col_width
            
            y -= line_height  # Move to next row
            
            # Page break check
            if y < 120:  # Increased bottom margin
                c.showPage()
                c.setFont("Helvetica", 10)
                y = height - 60

        c.save()
        buffer.seek(0)
        return send_file(buffer, as_attachment=True,
                         download_name=f"{project.get('name','project')}.pdf",
                         mimetype='application/pdf')

    # ---------------- Word Download (Fixed version) ----------------
    elif format == "word":
        from docx import Document
        from docx.shared import Inches, Pt
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        
        doc = Document()
        
        # Add title
        title = doc.add_heading('PROJECT DETAILS FORM', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Add some space after title
        doc.add_paragraph()
        
        # Define all fields
        all_fields = [
            ("ID", project.get('id', '-')),
            ("Name", project.get('name', '-')),
            ("Description", project.get('description', '-')),
            ("Plant Type", project.get('plant_type', '-')),
            ("Source", project.get('source', '-')),
            ("Land Ownership", project.get('land_ownership', '-')),
            ("Division", project.get('division', '-')),
            ("District", project.get('district', '-')),
           
            ("Contractor", project.get('contractor', '-')),
            ("Contractor Contact", project.get('contractor_contact', '-')),
            ("Status", project.get('status', '-')),
            ("Remarks", project.get('remarks', '-')),
            ("Code", project.get('code', '-')),
            ("Title", project.get('title', '-')),
            ("Category", project.get('category', '-')),
            ("Work Order Date", project.get('work_order_date', '-')),
            ("Solar Availability", project.get('solar_availability', '-')),
            ("Zone", project.get('zone', '-')),
            ("Tehsil", project.get('tehsil', '-')),
           
            ("Latitude", project.get('latitude', '-')),
            ("Longitude", project.get('longitude', '-')),
            ("Elec. Con. Reference No.", project.get('elec_ref_no', '-')),
            ("Population Count", project.get('population_count', '-'))
        ]
        
        # Create a table with 4 columns
        num_rows = (len(all_fields) + 3) // 4  # Calculate rows needed for 4 columns
        table = doc.add_table(rows=num_rows, cols=4)
        table.style = 'Table Grid'
        
        # Fill table with fields
        for idx, (label, value) in enumerate(all_fields):
            row_idx = idx // 4
            col_idx = idx % 4
            
            cell = table.cell(row_idx, col_idx)
            
            # Clear existing paragraphs (safe method)
            cell.text = ''  # This clears all content safely
            
            # Add label (bold)
            p_label = cell.paragraphs[0]
            p_label.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run_label = p_label.add_run(f"{label}:")
            run_label.bold = True
            run_label.font.size = Pt(9)
            
            # Add value
            p_value = cell.add_paragraph()
            p_value.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run_value = p_value.add_run(str(value))
            run_value.font.size = Pt(9)
        
        buffer = io.BytesIO()
        doc.save(buffer)
        buffer.seek(0)
        return send_file(buffer, as_attachment=True,
                         download_name=f"{project.get('name','project')}.docx",
                         mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document')

    # ---------------- Excel Download ----------------
    elif format == "excel":
        df = pd.DataFrame([project])
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
            df.to_excel(writer, index=False, sheet_name='Project')
        output.seek(0)
        return send_file(output, as_attachment=True,
                         download_name=f"{project.get('name','project')}.xlsx",
                         mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')

    # ---------------- CSV Download ----------------
    elif format == "csv":
        import csv
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=visible_columns)
        writer.writeheader()
        writer.writerow({k: (v if v is not None else '-') for k, v in project.items()})
        buffer.seek(0)
        return send_file(io.BytesIO(buffer.getvalue().encode()), as_attachment=True,
                         download_name=f"{project.get('name','project')}.csv", mimetype='text/csv')

    else:
        return "Format not supported", 400







# ---- Bulk Delete Projects ----
@app.route('/bulk_delete_projects', methods=['POST'])
def bulk_delete_projects():
    if session.get('user_role') != 'admin':
        flash("You are not allowed to delete projects.", "danger")
        return redirect(url_for('project_summary_table'))

    ids = request.form.getlist('project_ids')
    if not ids:
        flash("No project selected for deletion.", "warning")
        return redirect(url_for('project_summary_table'))

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        for pid in ids:
            # ✅ Fetch full project info including lat/lon
            cur.execute("SELECT id, name, zone, latitude, longitude FROM project_summary_table WHERE id=%s", (pid,))
            project = cur.fetchone()
            if project:
                project_id, project_name, project_zone, lat, lon = project

                # ✅ Insert into cancelled_projects including lat/lon
                cur.execute("""
                    INSERT INTO cancelled_projects 
                    (project_id, project_name, zone, deleted_by, delete_type, deleted_at, latitude, longitude)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    project_id,
                    project_name,
                    project_zone,
                    session.get('username', 'Unknown'),
                    "Permanent Delete",
                    datetime.now(),
                    lat,
                    lon
                ))

                # ✅ Delete from main table
                cur.execute("DELETE FROM project_summary_table WHERE id=%s", (pid,))
        conn.commit()
        flash(f"{len(ids)} project(s) permanently deleted!", "danger")

    except Exception as e:
        conn.rollback()
        print("❌ Error deleting project:", e)
        flash(f"Error deleting projects: {str(e)}", "danger")
    finally:
        cur.close()
        conn.close()

    return redirect(url_for('project_summary_table'))


# --------------------- Edit Project --------------------


MAX_IMAGES = 3
MAX_IMAGE_SIZE = 1 * 1024 * 1024

# ------------------- Helper -------------------
def safe_int(val):
    try:
        return int(val)
    except (TypeError, ValueError):
        return None

def checkbox_value(form, project, field, value):
    """
    Return checkbox value: if ticked in form use `value`, else preserve DB value
    """
    if field in form:
        return float(value)
    return float(project.get(field, 0.0))

# ------------------- Edit Project -------------------
@app.route("/edit_project/<int:id>", methods=["GET", "POST"])
@login_required
def edit_project(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        # ---------------- Get Project ----------------
        cursor.execute("SELECT * FROM project_summary_table WHERE id=%s", (id,))
        project = cursor.fetchone()
        if not project:
            flash("⚠️ Project not found.", "warning")
            return redirect(url_for("admin_dashboard"))

        user_role = session.get("user_role", "").lower()
        user_id = session.get("user_id")
        existing_images = json.loads(project.get("attachments") or "[]")

        if request.method == "POST":

            # ---------------- Solar Availability ----------------
            solar_input = request.form.get("solar_availability")
            solar_availability = 1 if solar_input == "Yes" else 0

            data_to_update = {}

            # ---------------- Text Fields ----------------
            fields_text = [
                "name","code","title","cluster","sub_project","description",
                "plant_type","category","work_order_date","district","tehsil",
                "division","zone","latitude","longitude","remarks","contractor",
                "contractor_contact","source","land_ownership"
            ]
            for k in fields_text:
                data_to_update[k] = request.form.get(k) or None

            data_to_update["population_count"] = safe_int(
                request.form.get("population_count")
            )

            # =====================================================
            # =================== STAND ALONE ====================
            # =====================================================
            if data_to_update.get("category") == "Stand Alone":

                # ---------- CIVIL WORK (55%) ----------
                civil_weights = [10,15,5,20,20,10,10,10]
                TOTAL_CIVIL = 55

                for i in range(1, 9):
                    field = f"civil_work_{i}"
                    if field in request.form:
                        data_to_update[field] = round(
                            (civil_weights[i-1] / 100) * TOTAL_CIVIL, 2
                        )
                    else:
                        data_to_update[field] = float(project.get(field, 0.0))

                # ---------- ELECTRICITY (5%) ----------
                electric_weights = [25,50,25]
                TOTAL_ELECTRIC = 5

                for i in range(1, 4):
                    field = f"electricity_{i}"
                    if field in request.form:
                        data_to_update[field] = round(
                            (electric_weights[i-1] / 100) * TOTAL_ELECTRIC, 2
                        )
                    else:
                        data_to_update[field] = float(project.get(field, 0.0))

                # ---------- FP (Same as Civil behavior) ----------
                data_to_update["fp_1"] = checkbox_value(request.form, project, "fp_1", 10)
                data_to_update["fp_2"] = checkbox_value(request.form, project, "fp_2", 20)

                data_to_update["fp_installed"] = (
                    data_to_update["fp_1"] + data_to_update["fp_2"]
                )

                # ---------- SOLAR (Same as Electricity behavior) ----------
                data_to_update["solar_1"] = checkbox_value(request.form, project, "solar_1", 1)
                data_to_update["solar_2"] = checkbox_value(request.form, project, "solar_2", 2)
                data_to_update["solar_3"] = checkbox_value(request.form, project, "solar_3", 2)

                data_to_update["solar"] = (
                    data_to_update["solar_1"] +
                    data_to_update["solar_2"] +
                    data_to_update["solar_3"]
                )

                # ---------- COMMISSIONED ----------
                if "commissioned" in request.form:
                    data_to_update["commissioned"] = 5.0
                else:
                    data_to_update["commissioned"] = float(project.get("commissioned", 0.0))

                # ---------- SOLAR AVAILABILITY ----------
                data_to_update["solar_availability"] = solar_availability

                # ---------- RESET CLUSTER FIELDS ----------
                for k in project.keys():
                    if k.startswith("cluster_"):
                        data_to_update[k] = 0.0

            # =====================================================
            # ===================== CLUSTER ======================
            # =====================================================
            elif data_to_update.get("category") == "Cluster":

                CLUSTER_FIELDS = {
                    "cluster_civil_1":1,"cluster_civil_2":1,"cluster_civil_3":5,
                    "cluster_civil_4":3,"cluster_civil_5":3,"cluster_civil_6":5,
                    "cluster_civil_7":5,"cluster_civil_8":1,"cluster_civil_9":1,
                    "cluster_ohr_1":5,"cluster_ohr_2":5,"cluster_ohr_3":5,
                    "cluster_ohr_4":5,"cluster_ohr_5":5,
                    "cluster_pipeline_1":5,"cluster_pipeline_2":10,"cluster_pipeline_3":5,
                    "cluster_markaz_1":1,"cluster_markaz_2":5,"cluster_markaz_3":5,
                    "cluster_markaz_4":2,"cluster_markaz_5":3,"cluster_markaz_6":2,
                    "cluster_markaz_7":1,"cluster_markaz_8":1,
                    "cluster_electricity_1":1.25,"cluster_electricity_2":2.5,
                    "cluster_electricity_3":1.25,
                    "cluster_commissioning":5
                }

                for field, percent in CLUSTER_FIELDS.items():
                    data_to_update[field] = (
                        float(percent) if request.form.get(field) else 0.0
                    )

                # Reset Standalone Fields
                for k in project.keys():
                    if k.startswith("civil_work_") or k.startswith("electricity_") \
                       or k in ["fp_installed","solar","commissioned",
                                "solar_1","solar_2","solar_3","fp_1","fp_2"]:
                        data_to_update[k] = 0.0

                data_to_update["solar_availability"] = solar_availability

            # ---------------- Status ----------------
            data_to_update["status"] = calculate_project_status(data_to_update)

            # ---------------- Timestamps ----------------
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            data_to_update["updated_at"] = now
            data_to_update["validated_at"] = now

            # ---------------- Images ----------------
            uploaded_files = request.files.getlist("images")
            division_name = data_to_update.get("division") or project.get("division")
            upload_folder = os.path.join(
                app.static_folder,"uploads","divisions",division_name
            )
            os.makedirs(upload_folder, exist_ok=True)

            new_files = []
            if any(f.filename for f in uploaded_files):
                # Remove old images
                for img in existing_images:
                    try: os.remove(os.path.join(upload_folder,img))
                    except: pass

                seq = 1
                for file in uploaded_files:
                    if not file.filename or len(new_files) >= MAX_IMAGES:
                        continue
                    ext = file.filename.rsplit(".",1)[-1]
                    name = f"{project.get('dis_code','')}_{project.get('tehsil_code','')}_{str(seq).zfill(3)}.{ext}"
                    file.save(os.path.join(upload_folder,name))
                    new_files.append(name)
                    seq += 1

                data_to_update["attachments"] = json.dumps(new_files)
            else:
                data_to_update["attachments"] = json.dumps(existing_images)

            # ---------------- Save Pending Edit ----------------
            cursor.execute("""
                INSERT INTO project_edits_pending
                (project_id, editor_user_id, change_data, status)
                VALUES (%s,%s,%s,'pending')
            """, (id, user_id, json.dumps(data_to_update)))

            conn.commit()
            flash("✉️ Edit sent for admin approval.", "info")
            return redirect(url_for("admin_dashboard"))

    finally:
        cursor.close()
        conn.close()

    return render_template(
        "edit_project.html",
        project=project,
        user_role=user_role
    )


# @app.route("/edit_project/<int:id>", methods=["GET", "POST"])
# @login_required
# def edit_project(id):
#     conn = get_db_connection()
#     cursor = conn.cursor(dictionary=True)

#     try:
#         cursor.execute("SELECT * FROM project_summary_table WHERE id=%s", (id,))
#         project = cursor.fetchone()
#         if not project:
#             flash("⚠️ Project not found.", "warning")
#             return redirect(url_for("admin_dashboard"))

#         user_role = session.get("user_role", "").lower()
#         user_id = session.get("user_id")
#         existing_images = json.loads(project.get("attachments") or "[]")

#         if request.method == "POST":
#             solar_input = request.form.get("solar_availability")

#             if solar_input == "Yes":
#                 solar_availability = 1
#             elif solar_input == "No":
#                 solar_availability = 0
#             else:
#                 solar_availability = 0

#             data_to_update = {}

#             fields_text = ["name","code","title","cluster","sub_project","description",
#                            "plant_type","category","work_order_date","district","tehsil",
#                            "division","zone","latitude","longitude","remarks","contractor",
#                            "contractor_contact","source","land_ownership"]
#             for k in fields_text:
#                 data_to_update[k] = request.form.get(k) or None
#             data_to_update["population_count"] = safe_int(request.form.get("population_count"))

#             # Standalone
#             if data_to_update.get("category") == "Stand Alone":
#                 TOTAL_CIVIL = 55
#                 civil_weights = [10,15,5,20,20,10,10,10]
#                 for i in range(1,9):
#                     data_to_update[f"civil_work_{i}"] = round((civil_weights[i-1]/100)*TOTAL_CIVIL if request.form.get(f"civil_work_{i}") else 0.0,2)
#                 TOTAL_ELECTRIC = 5
#                 electric_weights = [25,50,25]
#                 for i in range(1,4):
#                     data_to_update[f"electricity_{i}"] = round((electric_weights[i-1]/100)*TOTAL_ELECTRIC if request.form.get(f"electricity_{i}") else 0.0,2)
#                 # ---------- Solar (5%) ----------
#                 SOLAR_PARTS = {
#                     "solar_1": 1.0,
#                     "solar_2": 2.0,
#                     "solar_3": 2.0
#                 }
#                 solar_total = 0.0
#                 for field, value in SOLAR_PARTS.items():
#                     if request.form.get(field):
#                         solar_total += value
                
#                 data_to_update["solar"] = round(solar_total, 2)
                
                
#                 # ---------- FP Installation (30%) ----------
#                 FP_PARTS = {
#                     "fp_1": 10.0,
#                     "fp_2": 20.0
#                 }
#                 fp_total = 0.0
#                 for field, value in FP_PARTS.items():
#                     if request.form.get(field):
#                         fp_total += value
                
#                 data_to_update["fp_installed"] = round(fp_total, 2)

               
#                 data_to_update["solar_availability"] = solar_availability
#                 data_to_update["commissioned"] = 5.0 if request.form.get("commissioned") else 0.0
#                 for k in project.keys():
#                     if k.startswith("cluster_"):
#                         data_to_update[k] = 0.0

#             # Cluster
#             elif data_to_update.get("category") == "Cluster":
#                 CLUSTER_FIELDS = {
#                     "cluster_civil_1":1,"cluster_civil_2":1,"cluster_civil_3":5,"cluster_civil_4":3,"cluster_civil_5":3,
#                     "cluster_civil_6":5,"cluster_civil_7":5,"cluster_civil_8":1,"cluster_civil_9":1,
#                     "cluster_ohr_1":5,"cluster_ohr_2":10,"cluster_ohr_3":10,"cluster_ohr_4":5,"cluster_ohr_5":5,
#                     "cluster_pipeline_1":5,"cluster_pipeline_2":10,"cluster_pipeline_3":5,
#                     "cluster_markaz_1":1,"cluster_markaz_2":1,"cluster_markaz_3":2,"cluster_markaz_4":1,
#                     "cluster_markaz_5":2,"cluster_markaz_6":1,"cluster_markaz_7":1,"cluster_markaz_8":1,
#                     "cluster_electricity_1":1.25,"cluster_electricity_2":2.5,"cluster_electricity_3":1.25,
#                     "cluster_commissioning":5
#                 }
#                 for field, percent in CLUSTER_FIELDS.items():
#                     data_to_update[field] = float(percent) if request.form.get(field) in ["on","1","true"] else 0.0
#                 for k in project.keys():
#                     if k.startswith("civil_work_") or k.startswith("electricity_") or k in ["fp_installed","solar","commissioned"]:
#                         data_to_update[k] = 0.0

#             data_to_update["solar_availability"] = solar_availability

#             # Calculate Status
#             data_to_update["status"] = calculate_project_status(data_to_update)

#             # Timestamps
#             now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#             data_to_update["updated_at"] = now
#             data_to_update["validated_at"] = now

#             # Handle images (same logic as update)
#             uploaded_files = request.files.getlist("images")
#             division_name = data_to_update.get("division") or project.get("division")
#             upload_folder = os.path.join(app.static_folder,"uploads","divisions",division_name)
#             os.makedirs(upload_folder, exist_ok=True)
#             new_files = []
#             has_new_images = any(f.filename for f in uploaded_files)
#             if has_new_images:
#                 for img in existing_images:
#                     try: os.remove(os.path.join(upload_folder,img))
#                     except: pass
#                 seq = 1
#                 for file in uploaded_files:
#                     if not file.filename or len(new_files)>=MAX_IMAGES:
#                         continue
#                     ext = file.filename.rsplit(".",1)[-1]
#                     name = f"{project.get('dis_code','')}_{project.get('tehsil_code','')}_{str(seq).zfill(3)}.{ext}"

                    
#                     file.save(os.path.join(upload_folder,name))
#                     new_files.append(name)
#                     seq += 1
#                 data_to_update["attachments"] = json.dumps(new_files)
#             else:
#                 data_to_update["attachments"] = json.dumps(existing_images)

#             # Save as pending edit
#             cursor.execute("""
#                 INSERT INTO project_edits_pending
#                 (project_id, editor_user_id, change_data, status)
#                 VALUES (%s,%s,%s,'pending')
#             """,(id,user_id,json.dumps(data_to_update)))
#             conn.commit()
#             flash("✉️ Edit sent for admin approval.", "info")

#             return redirect(url_for("admin_dashboard"))

#     finally:
#         cursor.close()
#         conn.close()

#     return render_template("edit_project.html", project=project, user_role=user_role)

import re
# =========================================================
# DIVISION ROLE MAP
# Role names left side
# DB division names right side
# In 10 values ko apne system ke mutabiq set kar dein
# =========================================================
DIVISION_ROLE_MAP = {
    "dm_dg_khan": "DG Khan",
    "dm_multan": "Multan",
    "dm_bahawalpur": "Bahawalpur",
    "dm_sahiwal": "Sahiwal",
    "dm_faisalabad": "Faisalabad",
    "dm_sargodha": "Sargodha",
    "dm_gujranwala": "Gujranwala",
    "dm_lahore": "Lahore",
    "dm_rawalpindi": "Rawalpindi",
    "dm_quetta_example": "Quetta"   # ❌ example hai, agar Punjab me nahi chahiye to hata dein
}

# ⚠️ Agar aap ke divisions yeh hain:
# DG Khan, Multan, Bahawalpur, Sahiwal, Faisalabad,
# Sargodha, Gujranwala, Lahore, Rawalpindi, Sahiwal etc.
# to upar wali mapping me apne exact naam likh dein.
# Right side ka division name wohi hona chahiye jo DB me save hota hai.


def normalize_text(value):
    value = (value or "").strip().lower()
    value = value.replace("&", "and")
    value = value.replace("-", " ")
    value = value.replace("_", " ")
    value = re.sub(r"\s+", " ", value)
    return value


def normalize_division(value):
    return normalize_text(value)


def safe_json_dict(value):
    if isinstance(value, dict):
        return value
    if isinstance(value, str):
        try:
            data = json.loads(value)
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {}


def safe_json_list(value):
    if isinstance(value, list):
        return value
    if isinstance(value, str):
        try:
            data = json.loads(value)
            if isinstance(data, list):
                return data
        except Exception:
            if value.strip():
                return [value.strip()]
    return []


def normalize_attachment_list(attachments):
    attachments = safe_json_list(attachments)
    output = []

    for item in attachments:
        if isinstance(item, str) and item.strip():
            output.append(os.path.basename(item.strip()))
        elif isinstance(item, dict):
            val = item.get("url") or item.get("file") or item.get("filename") or item.get("path")
            if val:
                output.append(os.path.basename(val.strip()))

    return output


def is_pending_dm(role):
    role = normalize_text(role)
    return role in [normalize_text(r) for r in DIVISION_ROLE_MAP.keys()]


def get_division_by_role(role):
    role = normalize_text(role)
    for db_role, db_division in DIVISION_ROLE_MAP.items():
        if normalize_text(db_role) == role:
            return db_division
    return ""


def get_pending_dm_roles():
    return list(DIVISION_ROLE_MAP.keys())


def get_row_division(change_data, fallback_division=""):
    cd_division = change_data.get("division", "")
    final_division = cd_division or fallback_division
    return normalize_division(final_division)


def is_checked(v):
    try:
        return float(v) > 0
    except Exception:
        return False


def normalize_progress(raw_progress):
    raw_progress = safe_json_dict(raw_progress)

    return {
        "Civil Work": {
            "Site handed over to contractor": is_checked(raw_progress.get("civil_work_1")),
            "Tubewell Boring": is_checked(raw_progress.get("civil_work_2")),
            "Excavation till plinth level": is_checked(raw_progress.get("civil_work_3")),
            "Brick work till roof": is_checked(raw_progress.get("civil_work_4")),
            "Roof Concreting / Prefab": is_checked(raw_progress.get("civil_work_5")),
            "Plastering and Flooring": is_checked(raw_progress.get("civil_work_6")),
            "Fixtures / Gate / Fan": is_checked(raw_progress.get("civil_work_7")),
            "Finishing / Injection well": is_checked(raw_progress.get("civil_work_8"))
        },
        "Electricity": {
            "Internal Electrification": is_checked(raw_progress.get("electricity_1")),
            "Transformer": is_checked(raw_progress.get("electricity_2")),
            "DN Applied": is_checked(raw_progress.get("electricity_3")),
            "Provision of Meters": is_checked(raw_progress.get("electricity_4"))
        },
        "FP Installation": {
            "Shift to Site": is_checked(raw_progress.get("fp_1")),
            "Installation": is_checked(raw_progress.get("fp_2")) or is_checked(raw_progress.get("fp_installed"))
        },
        "Solar": {
            "Shift to Site": is_checked(raw_progress.get("solar_1")),
            "Frame Structure Development": is_checked(raw_progress.get("solar_2")),
            "Installation": is_checked(raw_progress.get("solar_3")) or is_checked(raw_progress.get("solar"))
        },
        "Commissioned": {
            "Commissioned": is_checked(raw_progress.get("commissioned"))
        }
    }


def normalize_cluster_progress(raw_progress):
    raw_progress = safe_json_dict(raw_progress)

    return {
        "Construction & Civil Work – 25%": {
            "Site handed over": is_checked(raw_progress.get("cluster_civil_1")),
            "Excavation": is_checked(raw_progress.get("cluster_civil_2")),
            "Brick work": is_checked(raw_progress.get("cluster_civil_3")),
            "Roof": is_checked(raw_progress.get("cluster_civil_4")),
            "Tubewell": is_checked(raw_progress.get("cluster_civil_5")),
            "Solar Installation": is_checked(raw_progress.get("cluster_civil_6")),
            "Water Treatment": is_checked(raw_progress.get("cluster_civil_7")),
            "Plastering": is_checked(raw_progress.get("cluster_civil_8")),
            "Fixtures": is_checked(raw_progress.get("cluster_civil_9"))
        },
        "OHR – 25%": {
            "Excavation & Preparation": is_checked(raw_progress.get("cluster_ohr_1")),
            "Foundation": is_checked(raw_progress.get("cluster_ohr_2")),
            "Structure": is_checked(raw_progress.get("cluster_ohr_3")),
            "Utilities": is_checked(raw_progress.get("cluster_ohr_4")),
            "Finishing": is_checked(raw_progress.get("cluster_ohr_5"))
        },
        "Pipeline – 20%": {
            "Excavation": is_checked(raw_progress.get("cluster_pipeline_1")),
            "Pipeline Installation": is_checked(raw_progress.get("cluster_pipeline_2")),
            "Backfilling": is_checked(raw_progress.get("cluster_pipeline_3"))
        },
        "Markaz – 20%": {
            "Site Handed Over": is_checked(raw_progress.get("cluster_markaz_1")),
            "Excavation": is_checked(raw_progress.get("cluster_markaz_2")),
            "Brick Work": is_checked(raw_progress.get("cluster_markaz_3")),
            "Tank Installation": is_checked(raw_progress.get("cluster_markaz_4")),
            "Roof": is_checked(raw_progress.get("cluster_markaz_5")),
            "Plastering": is_checked(raw_progress.get("cluster_markaz_6")),
            "Fixtures": is_checked(raw_progress.get("cluster_markaz_7")),
            "Finishing": is_checked(raw_progress.get("cluster_markaz_8"))
        },
        "Electrical – 5%": {
            "Internal Electrification": is_checked(raw_progress.get("cluster_electricity_1")),
            "Transformer": is_checked(raw_progress.get("cluster_electricity_2")),
            "DN Applied": is_checked(raw_progress.get("cluster_electricity_3")),
            "Meters": is_checked(raw_progress.get("cluster_electricity_4"))
        },
        "Testing & Commissioning – 5%": {
            "Testing & Commissioning Completed": is_checked(raw_progress.get("cluster_commissioning"))
        }
    }

@app.route("/pending_edits")
def pending_edits():
    role = normalize_text(session.get("user_role"))

    if not role:
        flash("Please login first!", "warning")
        return redirect(url_for("index"))

    # ✅ Sirf division DM roles ko access
    if not is_pending_dm(role):
        flash("You are not allowed to view pending edits.", "danger")
        return redirect(url_for("index"))

    allowed_division = normalize_division(get_division_by_role(role))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT 
                p.id,
                p.project_id,
                p.editor_user_id,
                u.username AS editor_name,
                p.change_data,
                p.created_at,
                ps.division AS project_division
            FROM project_edits_pending p
            LEFT JOIN users u ON u.id = p.editor_user_id
            LEFT JOIN project_summary_table ps ON ps.id = p.project_id
            WHERE p.status = 'pending'
            ORDER BY p.created_at DESC
        """)
        rows = cursor.fetchall()

        edits = []

        for e in rows:
            try:
                cd = safe_json_dict(e.get("change_data"))
            except Exception:
                cd = {}

            row_division = get_row_division(cd, e.get("project_division", ""))

            # ✅ Sirf apni division ki rows
            if row_division != allowed_division:
                continue

            attachments = normalize_attachment_list(cd.get("attachments", []))
            cd["attachments"] = attachments

            e["editor_name"] = e.get("editor_name") or "Unknown"
            cd["district"] = cd.get("district", "N/A")
            cd["tehsil"] = cd.get("tehsil", "N/A")
            cd["name"] = cd.get("name", "N/A")
            cd["division"] = row_division

            category = str(cd.get("category", "")).lower()

            # ✅ FIX: sirf progress dict use karo
            progress_source = cd.get("progress")

            if not isinstance(progress_source, dict):
                progress_source = {}   # <-- IMPORTANT FIX

            if "cluster" in category:
                cd["progress_type"] = "cluster"
                cd["progress"] = normalize_cluster_progress(progress_source)
            else:
                cd["progress_type"] = "standalone"
                cd["progress"] = normalize_progress(progress_source)

            e["change_data"] = cd
            edits.append(e)

        return render_template(
            "pending_edits.html",
            edits=edits,
            user_role=role,
            pending_edits_count=len(edits),
            pending_dm_roles=get_pending_dm_roles()
        )

    except Exception as err:
        flash(f"Error fetching pending edits: {err}", "danger")
        return redirect(url_for("index"))

    finally:
        cursor.close()
        conn.close()

# Inject Pending Edits Count
@app.context_processor
def inject_pending_edits_count():
    role = normalize_text(session.get("user_role"))

    # ✅ base.html me role aur pending roles dono mil jayenge
    base_data = {
        "pending_edits_count": 0,
        "pending_dm_roles": get_pending_dm_roles()
    }

    if not is_pending_dm(role):
        return base_data

    allowed_division = normalize_division(get_division_by_role(role))

    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT p.change_data, ps.division AS project_division
            FROM project_edits_pending p
            LEFT JOIN project_summary_table ps ON ps.id = p.project_id
            WHERE p.status = 'pending'
        """)
        rows = cursor.fetchall()

        count = 0
        for row in rows:
            cd = safe_json_dict(row.get("change_data"))
            row_division = get_row_division(cd, row.get("project_division", ""))

            if row_division == allowed_division:
                count += 1

        base_data["pending_edits_count"] = count
        return base_data

    except Exception as e:
        print("Error fetching pending edits count:", e)
        return base_data

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
@app.route("/approve_edit/<int:pending_id>")
def approve_edit(pending_id):
    role = normalize_text(session.get("user_role"))

    if not is_pending_dm(role):
        flash("You are not allowed to perform this action", "danger")
        return redirect(url_for("pending_edits"))

    allowed_division = normalize_division(get_division_by_role(role))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT * 
            FROM project_edits_pending
            WHERE id=%s AND status='pending'
        """, (pending_id,))
        pending = cursor.fetchone()

        if not pending:
            flash("Pending edit not found.", "warning")
            return redirect(url_for("pending_edits"))

        project_id = pending["project_id"]

        cursor.execute("SELECT * FROM project_summary_table WHERE id=%s", (project_id,))
        current_project = cursor.fetchone()

        if not current_project:
            flash("Project not found.", "warning")
            return redirect(url_for("pending_edits"))

        change_data = safe_json_dict(pending.get("change_data"))

        row_division = get_row_division(change_data, current_project.get("division", ""))

        # ✅ Security check
        if row_division != allowed_division:
            flash("You can approve only your own division edits.", "danger")
            return redirect(url_for("pending_edits"))

        cursor.execute("SHOW COLUMNS FROM project_summary_table")
        valid_columns = [row["Field"] for row in cursor.fetchall()]

        # aliases map
        if change_data.get("district_name") and not change_data.get("district"):
            change_data["district"] = change_data.get("district_name")

        if change_data.get("tehsil_name") and not change_data.get("tehsil"):
            change_data["tehsil"] = change_data.get("tehsil_name")

        if change_data.get("project_name") and not change_data.get("name"):
            change_data["name"] = change_data.get("project_name")

        filtered_change_data = {
            k: v for k, v in change_data.items()
            if k in valid_columns and k != "id"
        }

        merged_data = {**current_project, **filtered_change_data}

        merged_data["status"] = calculate_project_status(merged_data)

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if "updated_at" in valid_columns:
            merged_data["updated_at"] = now
        if "validated_at" in valid_columns:
            merged_data["validated_at"] = now

        update_data = {}
        for k, v in merged_data.items():
            if k in valid_columns and k != "id":
                update_data[k] = v

        # ---------------- MOVE APPROVED IMAGES ----------------
        approved_images = []
        pending_images = normalize_attachment_list(change_data.get("attachments", []))
        editor_user_id = pending.get("editor_user_id")

        division_folder = (current_project.get("division") or change_data.get("division") or "general").strip()

        if pending_images and editor_user_id:
            final_folder = os.path.join(
                app.static_folder,
                "uploads",
                "divisions",
                division_folder
            )
            os.makedirs(final_folder, exist_ok=True)

            for img in pending_images:
                src = os.path.join(
                    app.static_folder,
                    "uploads",
                    "pending",
                    str(project_id),
                    str(editor_user_id),
                    img
                )
                dest = os.path.join(final_folder, img)

                if os.path.exists(src):
                    try:
                        shutil.move(src, dest)
                        approved_images.append(img)
                    except Exception as move_err:
                        print("Image move error:", move_err)

        if approved_images and "attachments" in valid_columns:
            update_data["attachments"] = json.dumps(approved_images)

        if update_data:
            set_clause = ", ".join([f"{col}=%s" for col in update_data.keys()])
            update_values = list(update_data.values()) + [project_id]
            update_sql = f"UPDATE project_summary_table SET {set_clause} WHERE id=%s"
            cursor.execute(update_sql, update_values)

        cursor.execute("""
            UPDATE project_edits_pending
            SET status='approved',
                approver_id=%s,
                approved_at=NOW()
            WHERE id=%s
        """, (session.get("user_id"), pending_id))

        cursor.execute("""
            INSERT INTO notifications (user_to_notify, message, is_read)
            VALUES (%s, %s, 0)
        """, (
            pending["editor_user_id"],
            f"✅ Your edit for Project ID {pending['project_id']} has been approved. Status updated to: {merged_data['status']}"
        ))

        conn.commit()
        flash(f"✅ Edit approved! Project status updated to: {merged_data['status']}", "success")

    except Exception as e:
        conn.rollback()
        flash(f"❌ Error approving edit: {str(e)}", "danger")

    finally:
        cursor.close()
        conn.close()

    return redirect(url_for("pending_edits"))


@app.route("/reject_edit/<int:pending_id>")
def reject_edit(pending_id):
    role = normalize_text(session.get("user_role"))

    if not is_pending_dm(role):
        flash("You are not allowed to perform this action", "danger")
        return redirect(url_for("pending_edits"))

    allowed_division = normalize_division(get_division_by_role(role))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT * 
            FROM project_edits_pending
            WHERE id=%s AND status='pending'
        """, (pending_id,))
        pending = cursor.fetchone()

        if not pending:
            flash("Pending edit not found.", "warning")
            return redirect(url_for("pending_edits"))

        project_id = pending["project_id"]

        cursor.execute("SELECT division FROM project_summary_table WHERE id=%s", (project_id,))
        project_row = cursor.fetchone() or {}

        change_data = safe_json_dict(pending.get("change_data"))
        row_division = get_row_division(change_data, project_row.get("division", ""))

        # ✅ Security check
        if row_division != allowed_division:
            flash("You can reject only your own division edits.", "danger")
            return redirect(url_for("pending_edits"))

        cursor.execute("""
            UPDATE project_edits_pending
            SET status='rejected',
                approver_id=%s,
                rejected_at=NOW()
            WHERE id=%s
        """, (session.get("user_id"), pending_id))

        cursor.execute("""
            INSERT INTO notifications (user_to_notify, message, is_read)
            VALUES (%s, %s, 0)
        """, (
            pending["editor_user_id"],
            f"❌ Your edit for Project ID {pending['project_id']} has been rejected."
        ))

        conn.commit()
        flash("Edit rejected.", "danger")

    except Exception as e:
        conn.rollback()
        flash(f"Error rejecting edit: {str(e)}", "danger")

    finally:
        cursor.close()
        conn.close()

    return redirect(url_for("pending_edits"))

# ---------------- Notifications (Admin) ----------------


# @app.route("/api/admin/unread_notifications")
# @requires_permission("admin")
# def api_admin_unread_notifications():
#     admin_id = session.get("user_id")
#     if not admin_id:
#         return jsonify([])

#     conn = get_db_connection()
#     cur = conn.cursor(dictionary=True)
#     try:
#         cur.execute("""
#             SELECT id, message, created_at, related_pending_id
#             FROM notifications
#             WHERE (user_to_notify = %s OR user_to_notify = 0) 
#               AND is_read = 0
#             ORDER BY created_at DESC
#         """, (admin_id,))
#         notifications = cur.fetchall()
#     finally:
#         cur.close()
#         conn.close()

#     return jsonify(notifications)


# ---------------- Notifications (User) ----------------
@app.route("/api/user/unread_notifications")
def api_user_unread_notifications():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify([])

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("""
            SELECT id, message, created_at
            FROM notifications
            WHERE user_to_notify = %s AND is_read = 0
            ORDER BY created_at DESC
        """, (user_id,))
        notifications = cur.fetchall()
    finally:
        cur.close()
        conn.close()

    return jsonify(notifications)


# ---------------- Mark Read ----------------
@app.route("/api/user/mark_notifications_read", methods=["POST"])
def mark_notifications_read():
    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"status": "not_logged_in"})

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            UPDATE notifications 
            SET is_read = 1 
            WHERE user_to_notify = %s
        """, (user_id,))
        conn.commit()
    finally:
        cur.close()
        conn.close()

    return jsonify({"status": "success"})


# ---------------- Employee Dashboard ----------------
@app.route('/employee')
def employee_dashboard():
    return render_template('employee_dashboard.html')


# ---------------- Project Summary (Charts & Stats) ----------------
@app.route("/project_summary")
def project_summary():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT zone,
                   COUNT(*) as total,
                   SUM(CASE WHEN civil_work=1 THEN 1 ELSE 0 END) as completed,
                   SUM(CASE WHEN fp_installed=1 THEN 1 ELSE 0 END) as installed,
                   SUM(CASE WHEN commissioned=1 THEN 1 ELSE 0 END) as commissioned,
                   SUM(CASE WHEN non_commissioned=1 THEN 1 ELSE 0 END) as non_commissioned,
                   SUM(CASE WHEN electricity=1 THEN 1 ELSE 0 END) as elec,
                   SUM(population_count) as served
            FROM project_summary_table
            WHERE status IN ('In Progress', 'Completed')
            GROUP BY zone
        """)
        zone_summary = cursor.fetchall()

        cursor.execute("""
            SELECT zone,
                   SUM(CASE WHEN civil_work=1 THEN 1 ELSE 0 END) as completed_civil_work,
                   SUM(CASE WHEN fp_installed=1 THEN 1 ELSE 0 END) as pp_installed,
                   SUM(CASE WHEN commissioned=1 THEN 1 ELSE 0 END) as commissioned,
                   SUM(CASE WHEN electricity=1 THEN 1 ELSE 0 END) as electricity_connection,
                   SUM(population_count) as served_population,
                   SUM(CASE WHEN non_commissioned=1 THEN 1 ELSE 0 END) as funded_projects,
                   0 as non_commissioned_projects
            FROM project_summary_table
            WHERE status IN ('In Progress', 'Completed')
            GROUP BY zone
        """)
        funded_projects = cursor.fetchall()

        cursor.execute("""
            SELECT district, COUNT(*) as total
            FROM project_summary_table
            WHERE status IN ('In Progress', 'Completed')
            GROUP BY district
        """)
        district_summary = cursor.fetchall()

        cursor.execute("""
            SELECT tehsil, COUNT(*) as total
            FROM project_summary_table
            WHERE status IN ('In Progress', 'Completed')
            GROUP BY tehsil
        """)
        tehsil_summary = cursor.fetchall()

        cursor.execute("""
            SELECT division, COUNT(*) as total
            FROM project_summary_table
            WHERE status IN ('In Progress', 'Completed')
            GROUP BY division
        """)
        division_summary = cursor.fetchall()

        cursor.execute("""
            SELECT pp, COUNT(*) as total
            FROM project_summary_table
            WHERE status IN ('In Progress', 'Completed')
            GROUP BY pp
        """)
        pp_summary = cursor.fetchall()

        cursor.execute("""
            SELECT category, COUNT(*) as total
            FROM project_summary_table
            WHERE status IN ('In Progress', 'Completed')
            GROUP BY category
        """)
        category_summary = cursor.fetchall()

        cursor.execute("""
            SELECT contractor, COUNT(*) as total
            FROM project_summary_table
            WHERE status IN ('In Progress', 'Completed')
            GROUP BY contractor
        """)
        contractor_summary = cursor.fetchall()

    finally:
        cursor.close()
        conn.close()

    return render_template(
        "project_summary.html",
        zone_summary=zone_summary,
        funded_projects=funded_projects,
        district_summary=district_summary,
        tehsil_summary=tehsil_summary,
        division_summary=division_summary,
        pp_summary=pp_summary,
        category_summary=category_summary,
        contractor_summary=contractor_summary
    )


# ---------------- Map Dashboard ----------------
@app.route('/map')
def map_dashboard():
    return render_template('map.html')


# ---------------- Projects Map Page ----------------
@app.route("/projects_map")
def projects_map():
    return render_template("projects_map.html")




# ---------------- Projects API (for map markers) ----------------

@app.route("/api/projects")
def api_projects():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, name, status, latitude, longitude, contractor,
                   division, district, tehsil, attachments
            FROM project_summary_table
        """)
        projects = cursor.fetchall()

        for p in projects:

            # ------------------- ATTACHMENTS HANDLING --------------------
            # attachments = JSON list stored like ["img1.jpg","img2.jpg"]
            if p.get("attachments"):
                try:
                    image_list = json.loads(p["attachments"])
                except:
                    image_list = []

                # Return sirf first image (map marker ke liye enough)
                if len(image_list) > 0:
                    first_image = image_list[0]

                    # → Final complete static path
                    full_path = f"uploads/divisions/{p['division']}/{first_image}"

                    p["attachment_url"] = url_for("static", filename=full_path)
                else:
                    p["attachment_url"] = None
            else:
                p["attachment_url"] = None

            # ------------------- LAT LONG SAFE PARSE ---------------------
            try:
                p["latitude"] = float(p["latitude"]) if p["latitude"] else None
                p["longitude"] = float(p["longitude"]) if p["longitude"] else None
            except:
                p["latitude"], p["longitude"] = None, None

        return jsonify(projects)

    except Exception as e:
        print("❌ API error:", e)
        return jsonify({"error": str(e)}), 500

    finally:
        cursor.close()
        conn.close()





# ------------------------------
# API: Route between two points
# ------------------------------
@app.route('/route/<start_lat>/<start_lng>/<end_lat>/<end_lng>')
def get_route(start_lat, start_lng, end_lat, end_lng):
    import requests
    url = (
        f"http://router.project-osrm.org/route/v1/driving/"
        f"{start_lng},{start_lat};{end_lng},{end_lat}"
        f"?overview=full&geometries=geojson"
    )
    r = requests.get(url)
    data = r.json()
    return jsonify(data)


# ------------------ Notification System (2 Days Before Due Date) ------------------


def check_due_soon_projects():
    """Return list of projects whose due_date is 2 days away"""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    upcoming_date = (datetime.now() + timedelta(days=2)).date()
    cursor.execute("""
        SELECT id, name, due_date, contractor_contact 
        FROM project_summary_table
        WHERE due_date = %s
        AND (status IS NULL OR status NOT LIKE %s)
    """, (upcoming_date, "%Deleted%",))
    projects = cursor.fetchall()
    cursor.close()
    conn.close()
    return projects

# ---------------- Project Summary Table (CRUD) ----------------
@app.route("/project_summary_table")
def project_summary_table():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # 🔹 Get ALL filters from request (corrected names)
    filters = {
        "zone": request.args.get("zone"),
        "division": request.args.get("division"),
        "district": request.args.get("district"),
        "tehsil": request.args.get("tehsil"),
        "category": request.args.get("category"),
        "plant_type": request.args.get("plant"),  # HTML: plant, DB: plant_type
        "status": request.args.get("status"),
        "name": request.args.get("name"),
        "code": request.args.get("code"),
        "latitude": request.args.get("latitude"),
        "longitude": request.args.get("longitude"),
        "population_count": request.args.get("population"),  # HTML: population, DB: population_count
    }

    # 🔹 Dynamic WHERE clause
    conditions = []
    params = []

    for col, val in filters.items():
        if val:
            if col in ["name", "code"]:  # LIKE search for text fields
                conditions.append(f"{col} LIKE %s")
                params.append(f"%{val}%")
            elif col in ["latitude", "longitude", "population_count"]:  # Exact match for numbers
                conditions.append(f"{col} = %s")
                params.append(val)
            else:
                conditions.append(f"{col} = %s")
                params.append(val)

    where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""

    # 🔹 Debug print (temporary)
    print(f"WHERE Clause: {where_clause}")
    print(f"Params: {params}")

    # 🔹 Pagination setup
    page = request.args.get("page", 1, type=int)
    per_page = 20
    offset = (page - 1) * per_page

    # 🔹 Get count and data
    count_query = f"SELECT COUNT(*) AS total FROM project_summary_table {where_clause}"
    cursor.execute(count_query, params)
    total_records = cursor.fetchone()["total"]
    total_pages = (total_records + per_page - 1) // per_page

    # 🔹 Get data
    data_query = f"""
        SELECT * FROM project_summary_table
        {where_clause}
        ORDER BY id DESC
        LIMIT %s OFFSET %s
    """
    cursor.execute(data_query, params + [per_page, offset])
    projects = cursor.fetchall()

    # 🔹 Convert attachments JSON string to list
    for project in projects:
        attachments_json = project.get("attachments")
        try:
            project["attachments_list"] = json.loads(attachments_json) if attachments_json else []
        except:
            project["attachments_list"] = []

    # 🔹 Dropdown options (with None values filtered)
    cursor.execute("SELECT DISTINCT zone FROM project_summary_table WHERE zone IS NOT NULL ORDER BY zone")
    zones = [r["zone"] for r in cursor.fetchall()]

    cursor.execute("SELECT DISTINCT division FROM project_summary_table WHERE division IS NOT NULL ORDER BY division")
    divisions = [r["division"] for r in cursor.fetchall()]

    cursor.execute("SELECT DISTINCT district FROM project_summary_table WHERE district IS NOT NULL ORDER BY district")
    districts = [r["district"] for r in cursor.fetchall()]

    cursor.execute("SELECT DISTINCT tehsil FROM project_summary_table WHERE tehsil IS NOT NULL ORDER BY tehsil")
    tehsils = [r["tehsil"] for r in cursor.fetchall()]

    cursor.execute("SELECT DISTINCT category FROM project_summary_table WHERE category IS NOT NULL ORDER BY category")
    categories = [r["category"] for r in cursor.fetchall()]

    cursor.execute("SELECT DISTINCT plant_type FROM project_summary_table WHERE plant_type IS NOT NULL ORDER BY plant_type")
    plants = [r["plant_type"] for r in cursor.fetchall()]

    cursor.execute("SELECT DISTINCT status FROM project_summary_table WHERE status IS NOT NULL ORDER BY status")
    statuses = [r["status"] for r in cursor.fetchall()]

    cursor.close()
    conn.close()

    return render_template(
        "project_summary_table.html",
        projects=projects,
        zones=zones,
        divisions=divisions,
        districts=districts,
        tehsils=tehsils,
        categories=categories,
        plants=plants,
        statuses=statuses,  # New: for status dropdown
        total_pages=total_pages,
        page=page,
        offset=offset
    )

# ---------------- add_project_summary route ----------------
@app.route("/add_project_summary", methods=["GET", "POST"])
@requires_permission("add_project")
def add_project_summary():
    if request.method == "POST":
        conn = cursor = None
        try:
            # ----------------- Collect form data -----------------
            name = request.form.get("name") or None
            code = request.form.get("code") or None
            title = request.form.get("title") or None
            description = request.form.get("description") or None
            work_order_date = request.form.get("work_order_date")
            work_order_date_obj = datetime.strptime(work_order_date, "%Y-%m-%d") if work_order_date else datetime.now()
            duration_months = int(request.form.get("duration_months", 3))
            validated_at = work_order_date_obj + timedelta(days=duration_months*30)

            zone = request.form.get("zone") or "N/A"
            division = request.form.get("division") or "N/A"
            district = request.form.get("district") or "N/A"
            tehsil = request.form.get("tehsil") or "N/A"
           
            latitude = request.form.get("latitude") or None
            longitude = request.form.get("longitude") or None
            land_ownership = request.form.get("land_ownership") or None
            solar_availability = request.form.get("solar_availability") or None
            contractor = request.form.get("contractor") or None
            contractor_contact = request.form.get("contractor_contact") or None
            operator_name = request.form.get("operator_name") or None
            operator_contact = request.form.get("operator_contact") or None
            elec_ref_no = request.form.get("elec_ref_no") or None
            remarks = request.form.get("remarks") or None
            population_count = int(request.form.get("population_count") or 0)
            plant_type = request.form.get("plant_type") or None
            category = request.form.get("category") or None
             # ✅ FIXED STATUS (ONLY CHANGE)
            status = "Not Started"         
            source = request.form.get("source") or None
            cluster = request.form.get("cluster") or None
            sub_project = request.form.get("sub_project") or None


            # ----------------- DB connection -----------------
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)

            # ----------------- Generate prefix -----------------
            if not code:
                cursor.execute("""
                    SELECT dis_code, tehsil_code
                    FROM project_summary_table
                    WHERE district=%s AND tehsil=%s
                    LIMIT 1
                """, (district, tehsil))
                codes = cursor.fetchone()
                dis_code = codes['dis_code'].lower() if codes and codes['dis_code'] else 'non'
                tehsil_code = codes['tehsil_code'].lower() if codes and codes['tehsil_code'] else 'non'
                prefix = f"{dis_code}_{tehsil_code}"
            else:
                dis_code = tehsil_code = None
                prefix = code.lower()

            # ----------------- Ensure upload folder -----------------
            upload_folder = os.path.join(app.static_folder, "uploads", "divisions", division)
            os.makedirs(upload_folder, exist_ok=True)

            # ----------------- File uploads (max 3, resize if >1MB) -----------------
            uploaded_files = request.files.getlist("attachments")
            saved_files = []

            def get_next_index(folder, prefix):
                existing = [f for f in os.listdir(folder) if f.startswith(prefix)]
                indices = []
                for f in existing:
                    try:
                        idx = int(f.replace(prefix + "_","").split(".")[0])
                        indices.append(idx)
                    except: pass
                return max(indices, default=0) + 1

            def resize_and_save(file, path, max_size_bytes=1*1024*1024, max_dimension=1200):
                img = Image.open(file)
                img_format = img.format or 'JPEG'
                img.thumbnail((max_dimension, max_dimension))
                buf = io.BytesIO()
                quality = 85
                img.save(buf, format=img_format, quality=quality)
                while buf.getbuffer().nbytes > max_size_bytes and quality > 20:
                    buf = io.BytesIO()
                    quality -= 5
                    img.save(buf, format=img_format, quality=quality)
                buf.seek(0)
                with open(path, 'wb') as f:
                    f.write(buf.read())

            for file in uploaded_files[:3]:  # max 3 files
                if file and file.filename and allowed_file(file.filename):
                    ext = file.filename.rsplit(".",1)[-1].lower()
                    idx = get_next_index(upload_folder, prefix)
                    final_name = f"{prefix}_{str(idx).zfill(3)}.{ext}"
                    file_path = os.path.join(upload_folder, final_name)

                    # Resize/compress if >1MB
                    if file.content_length and file.content_length > 1*1024*1024:
                        resize_and_save(file, file_path)
                    else:
                        file.save(file_path)

                    saved_files.append(final_name)

            attachments_json = json.dumps(saved_files) if saved_files else None

            # ----------------- Insert into DB -----------------
            cursor.execute("""
                INSERT INTO project_summary_table (
                    name, code, title, cluster,sub_project, description, work_order_date, validated_at,
                    district, tehsil, division, zone, latitude, longitude,
                    land_ownership, solar_availability,
                    contractor, contractor_contact,
                    operator_name, operator_contact, elec_ref_no,
                    remarks, population_count, plant_type, category, status,
                    `source`, attachments, dis_code, tehsil_code
                ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (
                name, code if code else None, title, cluster,sub_project, description,
                work_order_date_obj.strftime("%Y-%m-%d %H:%M:%S"),
                validated_at.strftime("%Y-%m-%d %H:%M:%S"),
                district, tehsil, division, zone, latitude, longitude,
                land_ownership, solar_availability,
                contractor, contractor_contact,
                operator_name, operator_contact, elec_ref_no,
                remarks, population_count, plant_type, category, status,
                source, attachments_json, dis_code, tehsil_code
            ))
            conn.commit()

            # ✅ Success flash
            flash(f"✅ Project added successfully! {len(saved_files)} image(s) uploaded.", "success")

        except Exception as e:
            if conn: conn.rollback()
            flash(f"❌ Error submitting project: {e}", "danger")
            print("❌ Error:", e)
        finally:
            if cursor: cursor.close() if cursor else None
            if conn: conn.close() if conn else None

        return redirect(url_for("add_project_summary"))

    return render_template("add_project_summary.html")


# add project summary end code 

# ---------------- API for Map Data ----------------
@app.route("/get_map_data")
def get_map_data():
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT id, name, zone, division, district, tehsil,
                   plant_type, latitude, longitude
            FROM project_summary_table
        """)
        rows = cursor.fetchall()
        return jsonify(rows)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

# ---------------- Dropdown endpoints (using punjab_data if exists) ----------------
# Make sure punjab_data is defined (or combine these endpoints with DB queries)
punjab_data = globals().get("punjab_data", {})

# ---------------- Helper: checkbox truthy ----------------
def is_checked(val):
    """
    Robust checkbox parser:
    - HTML checkbox default sends "on"
    - sometimes custom code sends "1"/"true"
    - sometimes you may have value="10" (still means checked)
    """
    if val is None:
        return False
    s = str(val).strip().lower()
    return s not in ("", "0", "false", "none", "null", "off")

# ---------------- Helper: safe JSON list ----------------
def safe_json_list(v):
    if not v:
        return []
    try:
        if isinstance(v, (list, tuple)):
            return list(v)
        return json.loads(v)
    except Exception:
        # fallback for old comma-separated format
        try:
            return [x.strip() for x in str(v).split(",") if x.strip()]
        except Exception:
            return []

@app.route("/update_project")
def update_project():
    # keep simple render, optional project_id query param won't break anything
    return render_template("update_project.html")

@app.route("/update_project_location", methods=["POST"])
@login_required
def update_project_location():
    data = request.get_json() or {}

    project_id = data.get("project_id")
    latitude = data.get("latitude")
    longitude = data.get("longitude")

    if not project_id:
        return jsonify({"success": False})

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE project_summary_table
        SET latitude=%s, longitude=%s
        WHERE id=%s
    """, (latitude, longitude, project_id))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"success": True})


# ----------------- Fetch project for offline / ajax -----------------
@app.route("/get_project_data/<int:project_id>")
def get_project_data(project_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("""
        SELECT *
        FROM project_summary_table
        WHERE id = %s
    """, (project_id,))

    project = cur.fetchone()

    if not project:
        cur.close()
        conn.close()
        return jsonify({}), 404

    # ✅ attachments JSON -> list
    project["attachments_list"] = safe_json_list(project.get("attachments"))

    cur.close()
    conn.close()
    return jsonify(project)


# ---------------- Helper Function ----------------
def calculate_project_status(data):
    category = (data.get("category") or "").lower().strip()

    # ---------------- Standalone ----------------
    if category != "cluster":
        civil_values = [float(data.get(f"civil_work_{i}", 0) or 0) for i in range(1, 9)]
        elec_values  = [float(data.get(f"electricity_{i}", 0) or 0) for i in range(1, 5)]  # ✅ 1..4

        fp = float(data.get("fp_installed", 0) or 0)
        solar = float(data.get("solar", 0) or 0)
        commissioned = float(data.get("commissioned", 0) or 0)

        all_fields = civil_values + elec_values + [fp, solar, commissioned]

        if all(v == 0 for v in all_fields):
            return "Not Started"

        if (
            all(v > 0 for v in civil_values) and
            all(v > 0 for v in elec_values) and
            fp > 0 and
            solar > 0 and
            commissioned > 0
        ):
            return "Completed"

        return "In Progress"

    # ---------------- Cluster ----------------
    cluster_values = [
        float(v or 0) for k, v in data.items()
        if k.startswith("cluster_")
    ]

    if not cluster_values or all(v == 0 for v in cluster_values):
        return "Not Started"

    if all(v > 0 for v in cluster_values):
        return "Completed"

    return "In Progress"

def form_value(data, field, fallback=None):
    # use submitted form value if the key exists (even if it's empty "")
    if field in data:
        return data.get(field)
    return fallback


@app.route("/update_project/<int:project_id>", methods=["POST"])
def save_project_update(project_id):
    # ✅ ADD: User role check
    user_role = session.get('user_role', '').lower()
    is_admin = user_role == 'admin'
    user_id = session.get('user_id')
    
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        # ---------------- Load project ----------------
        cur.execute("SELECT * FROM project_summary_table WHERE id=%s", (project_id,))
        project = cur.fetchone()
        if not project:
            flash("⚠️ Project not found.", "warning")
            return redirect(url_for("admin_dashboard"))

        data = request.form
        files = request.files.getlist("images")

        # ---------------- BASIC FIELDS ----------------
        basic_fields = [
            "name","code","title","cluster","sub_project","description",
            "plant_type","category","work_order_date","district","tehsil",
            "division","zone","latitude","longitude","remarks","contractor",
            "contractor_contact","source","land_ownership","population_count"
        ]

        # ---------------- DEFAULT PERCENTAGES ----------------
        civilPerc = [10,15,5,20,20,10,10,10]
        elecPerc = [25,25,25,25]
        fpPercent = 30
        solarPercent = 5
        commPercent = 5
        CLUSTER_FIELDS = {
            "cluster_civil_1": 1, "cluster_civil_2": 1, "cluster_civil_3": 5, "cluster_civil_4": 3,
            "cluster_civil_5": 3, "cluster_civil_6": 5, "cluster_civil_7": 5, "cluster_civil_8": 1, "cluster_civil_9": 1,
            "cluster_ohr_1": 5, "cluster_ohr_2": 5, "cluster_ohr_3": 5, "cluster_ohr_4": 5, "cluster_ohr_5": 5,
            "cluster_pipeline_1": 5, "cluster_pipeline_2": 10, "cluster_pipeline_3": 5,
            "cluster_markaz_1": 1, "cluster_markaz_2": 5, "cluster_markaz_3": 5, "cluster_markaz_4": 2,
            "cluster_markaz_5": 3, "cluster_markaz_6": 2, "cluster_markaz_7": 1, "cluster_markaz_8": 1,
            "cluster_electricity_1": 1.25, "cluster_electricity_2": 1.25, "cluster_electricity_3": 1.25, "cluster_electricity_4": 1.25,
            "cluster_commissioning": 5
        }

        # ---------------- Determine category ----------------
        category = (data.get("category") or project.get("category") or "").strip().lower()

        # -------------------- SAVE AS DRAFT (FOR ALL USERS) --------------------
        action_type = data.get("action_type", "send")
        if action_type == "draft":
            draft_data = {}

            # ---------------- Basic fields ----------------
            for field in basic_fields:
                if field == "population_count":
                    try:
                        draft_data[field] = int(data.get(field) or project.get(field) or 0)
                    except:
                        draft_data[field] = project.get(field) or 0
                else:
                    draft_data[field] = data.get(field) or project.get(field)

            # ---------------- Standalone project ----------------
            if category != "cluster":
                # Civil Work
                for i in range(1, 9):
                    draft_data[f"civil_work_{i}"] = civilPerc[i-1] if data.get(f"civil_work_{i}") in ["on","1","true"] else 0.0
                # Electricity
                for i in range(1, 5):   # 🔥 4 fields now
                    draft_data[f"electricity_{i}"] = elecPerc[i-1] if data.get(f"electricity_{i}") in ["on","1","true"] else 0.0

                # FP / Solar / Commissioned
                fp1 = 10 if data.get("fp_1") in ["on", "1", "true"] else 0
                fp2 = 20 if data.get("fp_2") in ["on", "1", "true"] else 0
                
                draft_data["fp_1"] = fp1
                draft_data["fp_2"] = fp2
                draft_data["fp_installed"] = fp1 + fp2
                
                s1 = 1 if data.get("solar_1") in ["on", "1", "true"] else 0
                s2 = 2 if data.get("solar_2") in ["on", "1", "true"] else 0
                s3 = 2 if data.get("solar_3") in ["on", "1", "true"] else 0
                
                draft_data["solar_1"] = s1
                draft_data["solar_2"] = s2
                draft_data["solar_3"] = s3
                
                solar_total = s1 + s2 + s3
                draft_data["solar"] = solar_total
                draft_data["solar_availability"] = 1 if solar_total > 0 else 0
                draft_data["commissioned"] = commPercent if data.get("commissioned") in ["on","1","true"] else 0.0
                
                # Clear cluster fields
                for k in project.keys():
                    if k.startswith("cluster_"):
                        draft_data[k] = 0.0

            # ---------------- Cluster project ----------------
            else:
                for k, percent in CLUSTER_FIELDS.items():
                    draft_data[k] = percent if data.get(k) in ["on","1","true"] else 0.0
                # Clear standalone fields
                for k in project.keys():
                    if k.startswith("civil_work_") or k.startswith("electricity_") or k in ["fp_installed","solar","solar_availability","commissioned","non_commissioned"]:
                        draft_data[k] = 0.0

            # ---------------- Attachments & Status ----------------
            draft_data["attachments"] = project.get("attachments") or "[]"
            draft_data["status"] = "Draft"
            draft_data["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # ---------------- SQL UPDATE (Draft saves directly for all) ----------------
            set_clause = ", ".join([f"{k}=%s" for k in draft_data])
            values = list(draft_data.values()) + [project_id]
            cur.execute(f"UPDATE project_summary_table SET {set_clause} WHERE id=%s", values)
            conn.commit()

            flash("📝 Project saved as draft!", "info")
            return redirect(url_for("update_project", project_id=project_id))

        # -------------------- NORMAL UPDATE (CHECK USER ROLE) --------------------
        
        # ✅ ADD: If user is ADMIN, update directly
        if is_admin:
            update_data = {}

            # ---------------- Basic fields ----------------
            for field in basic_fields:
                if field == "population_count":
                    try:
                        update_data[field] = int(data.get(field) or project.get(field) or 0)
                    except:
                        update_data[field] = project.get(field) or 0
                else:
                    update_data[field] = data.get(field) or project.get(field)

            # ---------------- Standalone project ----------------
            if category != "cluster":
                TOTAL_CIVIL = 55
                civil_weights = civilPerc
                
                for i in range(1, 9):
                    field = f"civil_work_{i}"
                    if data.get(field) in ["on","1","true"]:
                        update_data[field] = round((civil_weights[i-1] / 100) * TOTAL_CIVIL, 2)
                    else:
                        update_data[field] = 0.0
                
                TOTAL_ELECT = 5
                elec_weights = elecPerc
                
                for i in range(1,5):   # 🔥 4 electricity fields
                    field = f"electricity_{i}"
                    if data.get(field) in ["on","1","true"]:
                        update_data[field] = round((elec_weights[i-1] / 100) * TOTAL_ELECT, 2)
                    else:
                        update_data[field] = 0.0


                # FP Installed
                fp1 = 10 if data.get("fp_1") in ["on", "1", "true"] else 0
                fp2 = 20 if data.get("fp_2") in ["on", "1", "true"] else 0
                
                update_data["fp_1"] = fp1
                update_data["fp_2"] = fp2
                update_data["fp_installed"] = fp1 + fp2

                # Solar Installation
                s1 = 1 if data.get("solar_1") in ["on", "1", "true"] else 0
                s2 = 2 if data.get("solar_2") in ["on", "1", "true"] else 0
                s3 = 2 if data.get("solar_3") in ["on", "1", "true"] else 0
                
                update_data["solar_1"] = s1
                update_data["solar_2"] = s2
                update_data["solar_3"] = s3
                
                solar_total = s1 + s2 + s3
                update_data["solar"] = solar_total
                update_data["solar_availability"] = 1 if solar_total > 0 else 0

                update_data["commissioned"] = commPercent if data.get("commissioned") in ["on","1","true"] else 0.0
                
                # Clear cluster fields
                for k in project.keys():
                    if k.startswith("cluster_"):
                        update_data[k] = 0.0

            # ---------------- Cluster project ----------------
            else:
                for k, percent in CLUSTER_FIELDS.items():
                    update_data[k] = percent if data.get(k) in ["on","1","true"] else 0.0
                # Clear standalone fields
                for k in project.keys():
                    if k.startswith("civil_work_") or k.startswith("electricity_") or k in ["fp_installed","solar","solar_availability","commissioned","non_commissioned"]:
                        update_data[k] = 0.0

            # ---------------- Calculate Status ----------------
            update_data["status"] = calculate_project_status(update_data)

            # ---------------- Timestamps ----------------
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            update_data["updated_at"] = now
            update_data["validated_at"] = now

            # ---------------- IMAGE UPLOAD (For Admin) ----------------
            MAX_FILES = 3
            MAX_FILE_SIZE = 10 * 1024 * 1024
            ALLOWED_EXT = {"jpg", "jpeg", "png"}
            
            division = update_data.get("division") or project.get("division")
            # division_folder = safe_folder_name(division)  # ✅ DG Khan space ke sath rahega
            division_folder = (division or "").strip().lower()
            upload_folder = os.path.join(app.static_folder, "uploads", "divisions", division_folder)
            os.makedirs(upload_folder, exist_ok=True)
            
            existing_images = json.loads(project.get("attachments") or "[]")
            new_images = []
            
            has_new = any(f and f.filename for f in files)
            
            if has_new:
                # Delete old images
                for img in existing_images:
                    try:
                        os.remove(os.path.join(upload_folder, img))
                    except Exception:
                        pass
                
                seq = 1
                for file in files:
                    if not file or not file.filename:
                        continue
                    
                    if len(new_images) >= MAX_FILES:
                        break
                    
                    file.seek(0, os.SEEK_END)
                    size = file.tell()
                    file.seek(0)
                    
                    if size > MAX_FILE_SIZE:
                        flash(f"⚠️ {file.filename} exceeds 1MB", "warning")
                        continue
                    
                    ext = file.filename.rsplit(".", 1)[-1].lower()
                    if ext not in ALLOWED_EXT:
                        flash(f"⚠️ {file.filename} format not allowed", "warning")
                        continue
                    
                    filename = f"{project_id}_{str(seq).zfill(3)}.{ext}"
                    file.save(os.path.join(upload_folder, filename))
                    new_images.append(filename)
                    seq += 1
                
                update_data["attachments"] = json.dumps(new_images)
            else:
                update_data["attachments"] = json.dumps(existing_images)

            # ---------------- SQL UPDATE (Direct update for Admin) ----------------
            set_clause = ", ".join([f"{k}=%s" for k in update_data])
            values = list(update_data.values()) + [project_id]
            cur.execute(f"UPDATE project_summary_table SET {set_clause} WHERE id=%s", values)
            conn.commit()

            flash("✅ Project updated successfully by Admin!", "success")

        # ✅ ADD: If user is NOT ADMIN, save to pending edits
        else:
            
            # Prepare change data for pending approval
            # ----------------- Create pending folder -----------------
            # pending_folder = os.path.join(app.static_folder, "uploads", "pending", str(project_id), str(user_id))
            # os.makedirs(pending_folder, exist_ok=True)
            # division = change_data.get("division") or project.get("division")
            # division_folder = (division or "").strip().lower()

            # upload_folder = os.path.join(app.static_folder, "uploads", "divisions", division_folder)
            # os.makedirs(upload_folder, exist_ok=True)
            
            # ----------------- Collect change data -----------------
            change_data = {}
            
            # Include basic fields for pending edit
            for field in basic_fields:
                value = data.get(field) or project.get(field)
                if field == "population_count":            
                    try:
                        change_data[field] = int(value)
                        
                    except:
                        change_data[field] = project.get(field) or 0
                else:
                    change_data[field] = value
            # ✅ NOW create upload folder
            division = change_data.get("division") or project.get("division")
            division_folder = (division or "").strip().lower()

            upload_folder = os.path.join(app.static_folder, "uploads", "divisions", division_folder)
            os.makedirs(upload_folder, exist_ok=True)
            
            # ----------------- Handle images -----------------
            files = request.files.getlist("images")
            MAX_FILES = 3
            MAX_FILE_SIZE = 10 * 1024 * 1024
            ALLOWED_EXT = {"jpg", "jpeg", "png"}
            
            new_images = []
            seq = 1
            for file in files:
                if not file or not file.filename:
                    continue
                if len(new_images) >= MAX_FILES:
                    break
            
                file.seek(0, os.SEEK_END)
                size = file.tell()
                file.seek(0)
            
                if size > MAX_FILE_SIZE:
                    flash(f"⚠️ {file.filename} too large", "warning")
                    continue
            
                ext = file.filename.rsplit(".", 1)[-1].lower()
                if ext not in ALLOWED_EXT:
                    flash(f"⚠️ {file.filename} format not allowed", "warning")
                    continue
            
                # filename = f"pending_{project_id}_{seq}.{ext}"
                filename = f"{project_id}_{str(seq).zfill(3)}.{ext}"
                # file.save(os.path.join(pending_folder, filename))
                file.save(os.path.join(upload_folder, filename))
                new_images.append(filename)
                seq += 1
            
            if new_images:
                change_data["attachments"] = json.dumps(new_images)
            else:
                # Keep previous attachments if no new files
                change_data["attachments"] = project.get("attachments") or "[]"
            
            # ----------------- Calculate percentages -----------------
            if category != "cluster":
                # Civil Work
                TOTAL_CIVIL = 55
                for i in range(1, 9):
                    field = f"civil_work_{i}"
                    checkbox = data.get(field)
                    change_data[field] = round((civilPerc[i-1]/100)*TOTAL_CIVIL,2) if checkbox in ["on","1","true"] else 0.0
                # Electricity
                TOTAL_ELECT = 5
                for i in range(1,5):
                    field = f"electricity_{i}"
                    checkbox = data.get(field)
                    change_data[field] = round((elecPerc[i-1]/100)*TOTAL_ELECT,2) if checkbox in ["on","1","true"] else 0.0
                # FP
                change_data["fp_1"] = 10 if data.get("fp_1") in ["on","1","true"] else 0
                change_data["fp_2"] = 20 if data.get("fp_2") in ["on","1","true"] else 0
                change_data["fp_installed"] = change_data["fp_1"] + change_data["fp_2"]
                # Solar
                s1 = 1 if data.get("solar_1") in ["on","1","true"] else 0
                s2 = 2 if data.get("solar_2") in ["on","1","true"] else 0
                s3 = 2 if data.get("solar_3") in ["on","1","true"] else 0
                change_data["solar_1"] = s1
                change_data["solar_2"] = s2
                change_data["solar_3"] = s3
                change_data["solar"] = s1+s2+s3
                change_data["solar_availability"] = 1 if (s1+s2+s3)>0 else 0
                # Commissioned
                change_data["commissioned"] = commPercent if data.get("commissioned") in ["on","1","true"] else 0.0
            else:
                # Cluster project
                for k, percent in CLUSTER_FIELDS.items():
                    change_data[k] = percent if data.get(k) in ["on","1","true"] else 0.0
            
            # ----------------- Save pending edits -----------------
            change_data_json = json.dumps(change_data)
            
            # Check if user already has pending edit
            cur.execute("""
                SELECT id FROM project_edits_pending 
                WHERE project_id=%s AND editor_user_id=%s AND status='pending'
            """, (project_id, user_id))
            existing_pending = cur.fetchone()
            
            if existing_pending:
                cur.execute("""
                    UPDATE project_edits_pending
                    SET change_data=%s, created_at=NOW()
                    WHERE id=%s
                """, (change_data_json, existing_pending['id']))
                flash("📝 Your pending edit has been updated!", "info")
            else:
                cur.execute("""
                    INSERT INTO project_edits_pending (project_id, editor_user_id, change_data, status, created_at)
                    VALUES (%s,%s,%s,%s,NOW())
                """, (project_id, user_id, change_data_json, 'pending'))
                flash("📝 Your changes have been submitted for admin approval!", "info")
            
            conn.commit()


    except Exception as e:
        conn.rollback()
        flash(f"❌ Error: {e}", "danger")

    finally:
        cur.close()
        conn.close()

    return redirect(url_for("update_project", project_id=project_id))

@app.route("/db/full_master_incremental")
def full_master_incremental():
    try:
        last_id = request.args.get("last_id", 0, type=int)

        conn = get_db_connection()
        cur = conn.cursor(dictionary=True)

        cur.execute("""
            SELECT 
                id, zone, division, district, tehsil, category, name AS project_name,
                cluster_civil_1, cluster_civil_2, cluster_civil_3, cluster_civil_4, cluster_civil_5,
                cluster_civil_6, cluster_civil_7, cluster_civil_8, cluster_civil_9,
                cluster_ohr_1, cluster_ohr_2, cluster_ohr_3, cluster_ohr_4, cluster_ohr_5,
                cluster_pipeline_1, cluster_pipeline_2, cluster_pipeline_3,
                cluster_markaz_1, cluster_markaz_2, cluster_markaz_3, cluster_markaz_4,
                cluster_markaz_5, cluster_markaz_6, cluster_markaz_7, cluster_markaz_8,
                cluster_electricity_1, cluster_electricity_2, cluster_electricity_3, cluster_electricity_4,
                cluster_commissioning,
                civil_work_1, civil_work_2, civil_work_3, civil_work_4,
                civil_work_5, civil_work_6, civil_work_7, civil_work_8,
                electricity_1, electricity_2, electricity_3, electricity_4,
                fp_1, fp_2,
                solar_1, solar_2, solar_3,
                commissioned,
                plant_type, attachments
            FROM project_summary_table
            WHERE id > %s
            ORDER BY id ASC
        """, (last_id,))

        data = cur.fetchall() or []

        # ---------------- Attachments JSON decode (ULTRA SAFE) ----------------
        for row in data:
            raw = row.get("attachments")

            if not raw:
                row["attachments"] = []
            elif isinstance(raw, (list, dict)):
                row["attachments"] = raw
            else:
                try:
                    row["attachments"] = json.loads(raw)
                except Exception as e:
                    print("❌ BAD ATTACHMENTS | ID:", row.get("id"), "| VALUE:", raw)
                    row["attachments"] = []

        cur.close()
        conn.close()

        return jsonify(data)

    except Exception as e:
        print("🔥 full_master_incremental ERROR:", e)
        return jsonify({"error": str(e)}), 500


@app.errorhandler(RequestEntityTooLarge)
def handle_file_too_large(e):
    return jsonify({"error": "File too large"}), 413

@app.errorhandler(RequestEntityTooLarge)
def handle_file_too_large(e):
    return jsonify({"error": "File too large"}), 413

@app.route("/send_draft/<int:project_id>", methods=["POST"])
def send_draft(project_id):

    data = request.form.to_dict()
    files = request.files.getlist("images")
    saved_images = []

    # ===== Capture structured progress JSON =====
    raw_progress = request.form.get("progress")

    if raw_progress:
        try:
            progress_json = json.loads(raw_progress)
        except:
            progress_json = {}
    else:
        progress_json = {}


    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    # ---------------- Load Project ----------------
    cur.execute("SELECT * FROM project_summary_table WHERE id=%s", (project_id,))
    project = cur.fetchone()
    if not project:
        return {"success": False, "message": "Project not found"}, 404

    # ---------------- Division ----------------
    division_name = data.get("division") or project.get("division") or "general"
    # safe_division = division_name.replace(" ", "_").lower()
    division_folder = (division_name or "").strip().lower()

    # ================= SAVE IMAGES =================
    if files:
        upload_folder = os.path.join(app.static_folder, "uploads", "divisions", division_folder)
        os.makedirs(upload_folder, exist_ok=True)

        for i, file in enumerate(files, start=1):
            if file and file.filename:
                ext = file.filename.rsplit(".", 1)[-1].lower()
                filename = f"{project_id}_{i}.{ext}"
                file.save(os.path.join(upload_folder, filename))
                saved_images.append(filename)

    # ================= STANDALONE CORRECT PERCENTAGES =================

    # Civil = 55%
    civilPerc = [5.5, 8.25, 2.75, 11, 11, 5.5, 5.5, 5.5]

    # Electricity = 5% (4 items)
    elecPerc = [1.25, 1.25, 1.25, 1.25]

    # FP = 30%
    fpPerc = [10, 20]

    # Solar = 5%
    solarPerc = [1, 2, 2]

    commPercent = 5

    # ================= CLUSTER (UNCHANGED) =================
    CLUSTER_FIELDS = {
        "cluster_civil_1": 1, "cluster_civil_2": 1, "cluster_civil_3": 5,
        "cluster_civil_4": 3, "cluster_civil_5": 3, "cluster_civil_6": 5,
        "cluster_civil_7": 5, "cluster_civil_8": 1, "cluster_civil_9": 1,
        "cluster_ohr_1": 5, "cluster_ohr_2": 5, "cluster_ohr_3": 5,
        "cluster_ohr_4": 5, "cluster_ohr_5": 5,
        "cluster_pipeline_1": 5, "cluster_pipeline_2": 10, "cluster_pipeline_3": 5,
        "cluster_markaz_1": 1, "cluster_markaz_2": 5, "cluster_markaz_3": 5,
        "cluster_markaz_4": 2, "cluster_markaz_5": 3, "cluster_markaz_6": 2,
        "cluster_markaz_7": 1, "cluster_markaz_8": 1,
        "cluster_electricity_1": 1.25, "cluster_electricity_2": 2.5,
        "cluster_electricity_3": 1.25,
        "cluster_commissioning": 5
    }

    try:
        category = (data.get("category") or project.get("category") or "").strip().lower()
        update_data = {}

        # ================= PREFILL =================
        if category == "cluster":
            for k in CLUSTER_FIELDS:
                update_data[k] = 0.0
        else:
            for i in range(1, 9):
                update_data[f"civil_work_{i}"] = 0.0
            for i in range(1, 5):
                update_data[f"electricity_{i}"] = 0.0

            update_data["fp_1"] = 0.0
            update_data["fp_2"] = 0.0
            update_data["fp_installed"] = 0.0

            update_data["solar_1"] = 0.0
            update_data["solar_2"] = 0.0
            update_data["solar_3"] = 0.0
            update_data["solar"] = 0.0
            update_data["solar_availability"] = 0

            update_data["commissioned"] = 0.0

        # ================= FILL DATA =================
        for k, v in data.items():
            if k in ["images", "saved_at", "project_id"]:
                continue

            # -------- STANDALONE --------
            if category != "cluster":

                if k.startswith("civil_work_"):
                    idx = int(k.split("_")[-1]) - 1
                    update_data[k] = civilPerc[idx] if v in ["on","1","true"] else 0.0

                elif k.startswith("electricity_"):
                    idx = int(k.split("_")[-1]) - 1
                    update_data[k] = elecPerc[idx] if v in ["on","1","true"] else 0.0

                elif k == "fp_1":
                    update_data[k] = fpPerc[0] if v in ["on","1","true"] else 0.0

                elif k == "fp_2":
                    update_data[k] = fpPerc[1] if v in ["on","1","true"] else 0.0

                elif k.startswith("solar_"):
                    idx = int(k.split("_")[-1]) - 1
                    update_data[k] = solarPerc[idx] if v in ["on","1","true"] else 0.0

                elif k == "commissioned":
                    update_data[k] = commPercent if v in ["on","1","true"] else 0.0

                else:
                    update_data[k] = v

            # -------- CLUSTER --------
            else:
                if k in CLUSTER_FIELDS:
                    update_data[k] = CLUSTER_FIELDS[k] if v in ["on","1","true"] else 0.0
                else:
                    update_data[k] = v

        # ================= TOTALS =================
        if category != "cluster":
            update_data["fp_installed"] = update_data["fp_1"] + update_data["fp_2"]
            update_data["solar"] = update_data["solar_1"] + update_data["solar_2"] + update_data["solar_3"]
            update_data["solar_availability"] = 1 if update_data["solar"] > 0 else 0

        # ================= META =================
        update_data["category"] = category
        update_data["progress"] = json.dumps(progress_json)



        if saved_images:
            update_data["attachments"] = json.dumps(saved_images)
        else:
            update_data["attachments"] = project.get("attachments") or "[]"

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        update_data["updated_at"] = now
        update_data["validated_at"] = None
        update_data["status"] = "Pending"

        # ================= DB =================
        pending_data = {
            "project_id": project_id,
            "editor_user_id": session.get('user_id'),  # THIS IS REQUIRED
            "change_data": json.dumps(update_data),
            "status": "Pending",
            "created_at": now
        }

        cols = ", ".join(pending_data.keys())
        vals = ", ".join(["%s"] * len(pending_data))
        cur.execute(f"INSERT INTO project_edits_pending ({cols}) VALUES ({vals})", list(pending_data.values()))
        conn.commit()

        update_cols = ", ".join([f"{k}=%s" for k in update_data])
        # cur.execute(
        #     f"UPDATE project_summary_table SET {update_cols} WHERE id=%s",
        #     list(update_data.values()) + [project_id]
        # )
        conn.commit()

        return {"success": True}

    except Exception as e:
        conn.rollback()
        return {"success": False, "message": str(e)}

    finally:
        cur.close()
        conn.close()

@app.context_processor
def inject_notifications():
    if 'user_role' in session and session['user_role'] == 'user':
        # Use the correct function name
        unread_count = get_unread_notification_count(session['user_id'])  # <- correct function
    else:
        unread_count = 0
    return dict(unread_count=unread_count)



@app.route("/drafts")
@login_required
def drafts_page():
    return render_template("drafts.html", username=session.get("username"), role=session.get("user_role"))

@app.route("/__routes__")
def show_routes():
    return "<br>".join(str(r) for r in app.url_map.iter_rules())


# ---------------- Project Detail with Sub-sites + Pending Edit start code----------------
@app.route("/project/<int:id>")
def project_detail(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    import ast

    def clean_attachment_list(raw, division=None):
        """
        Clean attachments from any format:
        - ["a.jpg", "b.png"]
        - '["a.jpg", "b.png"]'
        - a.jpg, b.png
        - "a.jpg"
        Returns: list of file paths relative to /static if division provided
        """
        if not raw:
            return []

        raw = str(raw).strip()
        files = []

        # Case 1: Python list string
        if raw.startswith("[") and raw.endswith("]"):
            try:
                parsed = ast.literal_eval(raw)
                if isinstance(parsed, list):
                    files = [str(x).strip().replace('"', '').replace("'", "") for x in parsed if str(x).strip()]
            except:
                pass

        # Case 2: fallback split by comma
        if not files:
            files = [x.strip().replace('"', '').replace("'", "") for x in raw.split(",") if x.strip()]

        # Remove any leftover brackets just in case
        files = [f.replace("[", "").replace("]", "") for f in files]

        # Prepend folder path if division is provided
        if division:
            # division = division.lower().replace(" ", "_")
            division = (division or "").strip().lower()
            files = [f"uploads/divisions/{division}/{f}" for f in files]

        return files

    try:
        # ---------------- Fetch Main Project ----------------
        cursor.execute("SELECT * FROM project_summary_table WHERE id=%s", (id,))
        project = cursor.fetchone()

        if project:
            # Convert lat/lng
            try:
                project["latitude"] = float(project["latitude"]) if project.get("latitude") else None
                project["longitude"] = float(project["longitude"]) if project.get("longitude") else None
            except:
                project["latitude"] = None
                project["longitude"] = None

            # Clean main project attachments
            project["attachments_list"] = clean_attachment_list(project.get("attachments"), project.get("division"))
            project["first_image"] = project["attachments_list"][0] if project["attachments_list"] else None

        # ---------------- Fetch Sub-sites ----------------
        sub_sites = []
        if project and project.get("code"):
            cursor.execute(
                """
                SELECT id, name, zone, district, division, latitude, longitude, attachments, status
                FROM project_summary_table
                WHERE code=%s AND id!=%s
                """,
                (project["code"], id),
            )
            sub_sites = cursor.fetchall()

        # Clean sub-site attachments
        for s in sub_sites:
            try:
                s["latitude"] = float(s["latitude"]) if s.get("latitude") else None
                s["longitude"] = float(s["longitude"]) if s.get("longitude") else None
            except:
                s["latitude"] = None
                s["longitude"] = None

            s["attachments_list"] = clean_attachment_list(s.get("attachments"), s.get("division"))
            s["first_image"] = s["attachments_list"][0] if s["attachments_list"] else None

        # ---------------- Fetch Latest Pending Edit ----------------
        cursor.execute(
            """
            SELECT p.*, u.username as editor_name
            FROM project_edits_pending p
            JOIN users u ON u.id = p.editor_user_id
            WHERE p.project_id=%s AND p.status='pending'
            ORDER BY p.created_at DESC
            LIMIT 1
            """,
            (id,),
        )
        pending_edit = cursor.fetchone()

    finally:
        cursor.close()
        conn.close()

    return render_template(
        "project_detail.html",
        project=project,
        sub_sites=sub_sites,
        pending_edit=pending_edit,
    )



# ---------------- Delete Project (simple) ----------------
@app.route('/delete_project/<int:id>', methods=['POST'])
def delete_project(id):
    # ✅ Role check before proceeding
    if session.get("user_role") != "admin":
        flash("You are not allowed to delete projects.", "warning")
        return redirect(url_for("project_summary_table"))

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM project_summary_table WHERE id=%s", (id,))
        conn.commit()
        flash("Project deleted successfully!", "success")
    except Exception as e:
        conn.rollback()
        flash(f"Error deleting project: {str(e)}", "danger")
    finally:
        cursor.close()
        conn.close()
        
    return redirect(url_for("project_summary_table"))



# ---------------- Drop / Reactive / Fix Progress ----------------
# ------------------------------
# 🔴 Move Project to Drop Site
# ------------------------------
@app.route("/drop_site/<int:id>", methods=["POST"])
def drop_site(id):
    if session.get("user_role") != "admin":
        flash("Unauthorized! Only admin can drop projects.", "danger")
        return redirect(url_for("admin_dashboard"))

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        # 🔹 Get project details from main table
        cur.execute("SELECT * FROM project_summary_table WHERE id=%s", (id,))
        project = cur.fetchone()

        if not project:
            flash("Project not found!", "warning")
            return redirect(url_for("admin_dashboard"))

        # 🔹 Columns to insert into drop_projects
        columns = [
            "project_id","name","population_count","cost","contractor","status",
            "plant_type","zone","division","district","tehsil","latitude","longitude",
            "code","category","attachments","title","description","work_order_date",
            "na","pp","uc","elec_ref_no","civil_work","fp_installed","electricity",
            "commissioned","non_commissioned","image_path","validated_at",
            "due_date","contractor_contact","source"
        ]

        # 🔹 Create placeholders for SQL dynamically
        placeholders = ", ".join(["%s"] * len(columns))
        sql = f"""
            INSERT INTO drop_projects (
                {', '.join(columns)}, updated_at, deleted_at
            ) VALUES (
                {placeholders}, NOW(), NOW()
            )
        """

        # 🔹 Collect values in the same order
        values = [
            project.get("id"),
            project.get("name"),
            project.get("population_count"),
            project.get("cost"),
            project.get("contractor"),
            "Drop Site",  # force status
            project.get("plant_type"),
            project.get("zone"),
            project.get("division"),
            project.get("district"),
            project.get("tehsil"),
            project.get("latitude"),
            project.get("longitude"),
            project.get("code"),
            project.get("category"),
            project.get("attachments"),
            project.get("title"),
            project.get("description"),
            project.get("work_order_date"),
            project.get("na"),
            project.get("pp"),
            project.get("uc"),
            project.get("elec_ref_no"),
            project.get("civil_work"),
            project.get("fp_installed"),
            project.get("electricity"),
            project.get("commissioned"),
            project.get("non_commissioned"),
            project.get("image_path"),
            project.get("validated_at"),
            project.get("due_date"),
            project.get("contractor_contact"),
            project.get("source")
        ]

        # ✅ Execute insert (auto-balanced parameters)
        cur.execute(sql, values)

        # ✅ Delete project from main table
        cur.execute("DELETE FROM project_summary_table WHERE id=%s", (id,))
        conn.commit()

        flash("Project moved to Drop Site successfully!", "success")

    except Exception as e:
        conn.rollback()
        flash(f"Error moving project to Drop Site: {str(e)}", "danger")
    finally:
        cur.close()
        conn.close()

    return redirect(url_for("admin_dashboard"))







# ------------------------------
# 🟠 Move Project to On-Hold
@app.route("/onhold_project/<int:id>", methods=["POST"])
def onhold_project(id):
    if session.get("user_role") != "admin":
        flash("Unauthorized! Only admin can mark projects On-Hold.", "danger")
        return redirect(url_for("admin_dashboard"))

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    try:
        # 🔹 Fetch project from main table
        cur.execute("SELECT * FROM project_summary_table WHERE id=%s", (id,))
        project = cur.fetchone()

        if not project:
            flash("Project not found!", "warning")
            return redirect(url_for("admin_dashboard"))

        # 🔹 Define the target columns in onhold_projects
        columns = [
            "project_id","name","population_count","cost","contractor","status",
            "plant_type","zone","division","district","tehsil","latitude","longitude",
            "code","category","attachments","title","description","work_order_date",
            "na","pp","uc","elec_ref_no","civil_work","fp_installed","electricity",
            "commissioned","non_commissioned","image_path","validated_at",
            "due_date","contractor_contact","source"
        ]

        # 🔹 Create placeholders dynamically
        placeholders = ", ".join(["%s"] * len(columns))
        sql = f"""
            INSERT INTO onhold_projects (
                {', '.join(columns)}, updated_at, deleted_at
            ) VALUES (
                {placeholders}, NOW(), NOW()
            )
        """

        # 🔹 Collect corresponding values in the same order
        values = [
            project.get("id"),
            project.get("name"),
            project.get("population_count"),
            project.get("cost"),
            project.get("contractor"),
            "On Hold Site",  # forced status
            project.get("plant_type"),
            project.get("zone"),
            project.get("division"),
            project.get("district"),
            project.get("tehsil"),
            project.get("latitude"),
            project.get("longitude"),
            project.get("code"),
            project.get("category"),
            project.get("attachments"),
            project.get("title"),
            project.get("description"),
            project.get("work_order_date"),  # ✅ corrected field name
            project.get("na"),
            project.get("pp"),
            project.get("uc"),
            project.get("elec_ref_no"),
            project.get("civil_work"),
            project.get("fp_installed"),
            project.get("electricity"),
            project.get("commissioned"),
            project.get("non_commissioned"),
            project.get("image_path"),
            project.get("validated_at"),
            project.get("due_date"),
            project.get("contractor_contact"),
            project.get("source")
        ]

        # ✅ Execute insert safely (no placeholder mismatch)
        cur.execute(sql, values)

        # ✅ Delete from main table after moving
        cur.execute("DELETE FROM project_summary_table WHERE id=%s", (id,))
        conn.commit()

        flash("Project moved to On-Hold successfully!", "warning")

    except Exception as e:
        conn.rollback()
        flash(f"Error moving project On-Hold: {str(e)}", "danger")
    finally:
        cur.close()
        conn.close()

    return redirect(url_for("admin_dashboard"))


# 🟢 Bulk Reactivate Projects (compatible with new columns)
# ----------------------------------------------------------------------
@app.route("/bulk_reactivate", methods=["POST"])
def bulk_reactivate():
    if session.get("user_role") != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    data = request.get_json()
    ids = [int(i) for i in data.get("ids", []) if str(i).isdigit()]
    table = data.get("table", "").strip()

    if not ids or table not in ["drop_projects", "onhold_projects"]:
        return jsonify({"error": "Invalid request"}), 400

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    reactivated = 0

    try:
        for pid in ids:
            # 🔹 Fetch project from the respective table
            cur.execute(f"SELECT * FROM {table} WHERE project_id=%s", (pid,))
            project = cur.fetchone()

            if project:
                # 🔹 Columns to insert back into main table
                columns = [
                    "id", "name", "population_count", "cost", "contractor",
                    "status", "plant_type", "zone", "division", "district",
                    "tehsil", "latitude", "longitude", "code", "category",
                    "attachments", "title", "description", "work_order_date",
                    "na", "pp", "uc", "elec_ref_no", "civil_work", "fp_installed",
                    "electricity", "commissioned", "non_commissioned", "image_path",
                    "validated_at", "due_date", "contractor_contact", "source"
                ]

                placeholders = ", ".join(["%s"] * len(columns))
                sql = f"""
                    INSERT INTO project_summary_table (
                        {', '.join(columns)}, updated_at
                    ) VALUES (
                        {placeholders}, NOW()
                    )
                    ON DUPLICATE KEY UPDATE
                        name=VALUES(name),
                        population_count=VALUES(population_count),
                        cost=VALUES(cost),
                        contractor=VALUES(contractor),
                        status='In Progress',
                        plant_type=VALUES(plant_type),
                        zone=VALUES(zone),
                        division=VALUES(division),
                        district=VALUES(district),
                        tehsil=VALUES(tehsil),
                        latitude=VALUES(latitude),
                        longitude=VALUES(longitude)
                """

                values = [
                    project.get("project_id"), project.get("name"),
                    project.get("population_count"), project.get("cost"),
                    project.get("contractor"), "In Progress",
                    project.get("plant_type"), project.get("zone"),
                    project.get("division"), project.get("district"),
                    project.get("tehsil"), project.get("latitude"),
                    project.get("longitude"), project.get("code"),
                    project.get("category"), project.get("attachments"),
                    project.get("title"), project.get("description"),
                    project.get("work_order_date"), project.get("na"),
                    project.get("pp"), project.get("uc"),
                    project.get("elec_ref_no"), project.get("civil_work"),
                    project.get("fp_installed"), project.get("electricity"),
                    project.get("commissioned"), project.get("non_commissioned"),
                    project.get("image_path"), project.get("validated_at"),
                    project.get("due_date"), project.get("contractor_contact"),
                    project.get("source")
                ]

                cur.execute(sql, values)

                # 🔹 Delete project from drop/onhold table
                cur.execute(f"DELETE FROM {table} WHERE project_id=%s", (pid,))
                reactivated += 1

        conn.commit()
        return jsonify({"message": f"{reactivated} project(s) reactivated successfully!"})

    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cur.close()
        conn.close()

#fix progress code start
@app.route("/fix_progress/<int:id>", methods=["POST"])
def fix_progress(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE project_summary_table SET status=%s WHERE id=%s", ("In Progress", id))
        conn.commit()
        flash("Project moved to In Progress!", "info")
    except Exception as e:
        conn.rollback()
        flash(f"Error: {str(e)}", "danger")
    finally:
        cursor.close()
        conn.close()
    return redirect(url_for("project_detail", id=id))

#fix progress code end

# ---------------- Import Excel File (Upload → Database me Save) ----------------


@app.route("/import_excel", methods=["GET", "POST"])
def import_excel():
    if request.method == "POST":
        file = request.files.get("file")
        if not file:
            flash("No file uploaded", "danger")
            return redirect(url_for("import_excel"))

        filename = file.filename.lower()
        if not (filename.endswith(".xlsx") or filename.endswith(".xls")):
            flash("Only Excel files (.xlsx/.xls) are allowed!", "danger")
            return redirect(url_for("import_excel"))

        conn = None
        cursor = None
        try:
            # -------------------------------
            # ✅ Read Excel safely
            # -------------------------------
            try:
                if filename.endswith(".xls"):
                   df = pd.read_excel(file, engine="xlrd")
                else:  # .xlsx
                   df = pd.read_excel(file, engine="openpyxl")
                
            except ValueError as ve:
                flash(f"❌ Excel read error: {ve}", "danger")
                return redirect(url_for("import_excel"))

            # -------------------------------
            # ✅ Normalize headers
            # -------------------------------
            df.columns = (
                df.columns
                .str.strip()
                .str.lower()
                .str.replace(" ", "_")
                .str.replace("-", "_")
            )

            # -------------------------------
            # ✅ Column remapping
            # -------------------------------
            col_map = {
                "long": "longitude",
                "land": "longitude",
                "lng": "longitude",
                "lat": "latitude",
                "latitude_": "latitude",
                "planttype": "plant_type",
                "plant_type": "plant_type",
                "plant type": "plant_type",
                "planttype_": "plant_type",
                "workorderdate": "work_order_date",
                "work_order": "work_order_date",
                "workorder": "work_order_date",
                "contractorcontact": "contractor_contact",
                "contractor_contactno": "contractor_contact",
                "contractorcontactno": "contractor_contact",
                "operatorcontact": "operator_contact",
                "operator_contactno": "operator_contact",
                "operatorname": "operator_name",
                "operator_name_": "operator_name",
            }
            df.rename(columns=lambda c: col_map.get(c, c), inplace=True)
            df = df.replace({np.nan: None})

            # -------------------------------
            # ✅ Expected columns
            # -------------------------------
            expected_cols = [
                "name", "title", "description", "code", "cluster", "work_order_date",
                "district", "tehsil", "na", "pp", "uc",
                "division", "zone", "latitude", "longitude",
                "contractor", "contractor_contact", "operator_name", "operator_contact",
                "elec_ref_no", "remarks", "status",
                "population_count", "plant_type", "category"
            ]

            def safe_get(row, col, default=None):
                return row[col] if col in df.columns else default

            # -------------------------------
            # ✅ Insert into DB
            # -------------------------------
            conn = get_db_connection()
            cursor = conn.cursor()
            inserted = 0

            for _, row in df.iterrows():
                values = [safe_get(row, c) for c in expected_cols]

                # Default zone
                if not values[11]:
                    values[11] = "N/A"

                # Progress columns
                civil_work = safe_get(row, "civil_work")
                fp_installed = safe_get(row, "fp_installed")
                electricity = safe_get(row, "electricity")

                def is_done(val):
                    if not val:
                        return False
                    val = str(val).strip().lower()
                    return val in ["1", "yes", "true", "completed", "done", "ok"]

                civil_done = is_done(civil_work)
                fp_done = is_done(fp_installed)
                elec_done = is_done(electricity)

                # Status logic
                excel_status = safe_get(row, "status")
                status = "Not Started"
                if excel_status:
                    s = str(excel_status).strip().lower()
                    if "dysfunctional" in s:
                        status = "In Progress"
                    elif any(x in s for x in ["functional", "revamped", "completed", "revamped(additional)"]):
                        status = "Completed"
                    else:
                        if all([civil_done, fp_done, elec_done]):
                            status = "Completed"
                else:
                    if all([civil_done, fp_done, elec_done]):
                        status = "Completed"

                values[21] = status

                # Population count safety
                try:
                    values[22] = int(values[22]) if values[22] is not None else 0
                except:
                    values[22] = 0

                # Skip duplicates
                cursor.execute("SELECT COUNT(*) FROM project_summary_table WHERE code = %s", (values[3],))
                if cursor.fetchone()[0] > 0:
                    continue

                # Insert
                sql = """
                    INSERT INTO project_summary_table
                    (name, title, description, code,cluster, work_order_date, district, tehsil, na, pp, uc,
                     division, zone, latitude, longitude, contractor, contractor_contact,
                     operator_name, operator_contact, elec_ref_no, remarks, status,
                     population_count, plant_type, category,
                     civil_work, fp_installed, electricity)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
                            %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
                            %s,%s,%s,%s,%s,%s,%s,%s)
                """
                cursor.execute(sql, tuple(values + [int(civil_done), int(fp_done), int(elec_done)]))
                inserted += 1

            conn.commit()
            flash(f"✅ Excel imported successfully! {inserted} new rows added.", "success")

        except Exception as e:
            if conn:
                conn.rollback()
            flash(f"❌ Error importing Excel: {e}", "danger")
            print("❌ Error importing Excel:", e)

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

        return redirect(url_for("admin_dashboard"))

    return render_template("import_excel.html")



# ---------------- Excel Export (Admin Summary)  code start----------------

@app.route("/get_columns")
def get_columns():
    import mysql.connector

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SHOW COLUMNS FROM project_summary_table")
        columns = [row[0] for row in cursor.fetchall()]
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

    return jsonify(columns)

# ---------------- Excel Export (Admin Summary) ----------------
@app.route("/export_excel_admin")
def export_excel_admin():
    ids = request.args.get("ids")         # selected project IDs
    columns = request.args.get("columns") # selected columns
    start = request.args.get("start")     # optional start record
    end = request.args.get("end")         # optional end record

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        # ✅ Select all columns
        cursor.execute("SELECT * FROM project_summary_table WHERE (status IS NULL OR LOWER(status) NOT LIKE %s)", ["%deleted%"])
        
        rows = cursor.fetchall()
        
        # Filter by selected IDs if provided
        if ids:
            id_list = [int(i) for i in ids.split(",") if i.isdigit()]
            rows = [r for r in rows if r["id"] in id_list]

    except Exception as e:
        flash(f"Export error: {str(e)}", "danger")
        return redirect(url_for("admin_dashboard"))
    finally:
        cursor.close()
        conn.close()

    if not rows:
        flash("No data found to export!", "warning")
        return redirect(url_for("admin_dashboard"))

    # ✅ Apply start/end slicing
    if start and end:
        try:
            s = int(start) - 1
            e = int(end)
            rows = rows[s:e]
        except ValueError:
            pass

    df = pd.DataFrame(rows)

    # Ensure progress columns exist
    for col in ["civil_work", "fp_installed", "electricity"]:
        if col not in df.columns:
            df[col] = "Pending"
        df[col] = df[col].fillna("Pending")

    # ✅ Respect DB status and calculate if empty/other
    def calculate_status(row):
        db_status = str(row.get("status", "")).lower()
        if db_status == "completed":
            return "Completed"
        elif db_status == "in progress":
            return "In Progress"
        elif (
            str(row.get("civil_work", "")).lower() == "completed"
            and str(row.get("fp_installed", "")).lower() == "completed"
            and str(row.get("electricity", "")).lower() == "completed"
        ):
            return "Completed"
        return "In Progress"

    df["status"] = df.apply(calculate_status, axis=1)

    # ✅ Keep only selected columns if provided
    if columns:
        selected_cols = [c.strip() for c in columns.split(",") if c.strip() in df.columns]
        if selected_cols:
            df = df[selected_cols]

    # Export to Excel
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        df.to_excel(writer, index=False, sheet_name="Admin Dashboard")
    output.seek(0)

    return send_file(
        output,
        as_attachment=True,
        download_name="admin_dashboard.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# ---------------- Graph code ----------------
@app.route("/graphical_dashboard")
def graphical_dashboard():
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # ✅ Total number of valid (non-deleted) projects for admin dashboard base
        cursor.execute("""
            SELECT COUNT(*) 
            FROM project_summary_table
            WHERE status IS NOT NULL AND status NOT LIKE %s
        """, ("%Deleted%",))
        total_projects = cursor.fetchone()[0] or 1  # avoid division by zero
    finally:
        cursor.close()
        conn.close()

    # ✅ Pass total_projects to the template
    return render_template("graphical_dashboard.html", total_projects=total_projects)


@app.route("/get_graph_data")
def get_graph_data():
    status = request.args.get("status", "all").lower()
    zone_filter = request.args.get("zone", "all").lower()

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT zone, district, status 
            FROM project_summary_table
            WHERE status IS NOT NULL AND status NOT LIKE %s
        """, ("%Deleted%",))
        rows = cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

    # ✅ Base structure for all three zones
    data = {"north": {}, "center": {}, "south": {}}

    # ✅ Populate each zone/district status count
    for row in rows:
        zone = (row.get("zone") or "").lower().strip()
        district = (row.get("district") or "Unknown").strip()
        status_value = (row.get("status") or "").lower().strip()

        if zone in data:
            if district not in data[zone]:
                data[zone][district] = {"completed": 0, "inprogress": 0, "cancelled": 0}

            if status_value == "completed":
                data[zone][district]["completed"] += 1
            elif status_value == "in progress":
                data[zone][district]["inprogress"] += 1
            elif status_value == "cancelled":
                data[zone][district]["cancelled"] += 1

    # ✅ Filter by specific status (if selected)
    if status != "all":
        status_key = status.replace(" ", "")
        for z in data:
            for district in data[z]:
                for s in ["completed", "inprogress", "cancelled"]:
                    if s != status_key:
                        data[z][district][s] = 0

    # ✅ Filter by zone (if selected)
    if zone_filter != "all":
        for z in list(data.keys()):
            if z != zone_filter:
                data[z] = {}

    return jsonify(data)

# Serve manifest.json at root
@app.route('/manifest.json')
def manifest():
    return send_from_directory('static/js', 'manifest.json', mimetype='application/manifest+json')

# Serve service-worker.js at root
@app.route('/service-worker.js')
def service_worker():
    return send_from_directory('static/js', 'service-worker.js')

@app.route('/favicon.ico')
def favicon():
    return send_from_directory(app.static_folder, 'favicon.ico')

@app.route('/profile')
def profile():
    return render_template('profile.html')

# ---------------- Run App ----------------
if __name__ == "__main__":
    # debug=True for local development only
    app.run(debug=True, host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
