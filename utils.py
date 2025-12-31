# import json
# from functools import wraps
# from flask import session, flash, redirect, url_for
# from db_config import get_db_connection  # your DB connection provider

# # ---------------- Notifications ----------------
# def create_notification(user_to_notify, message, related_pending_id=None):
#     """
#     Insert a notification row.
#     user_to_notify: int (user id) or 0 for broadcast
#     """
#     conn = get_db_connection()
#     cur = conn.cursor()
#     try:
#         cur.execute("""
#             INSERT INTO notifications (user_to_notify, related_pending_id, message)
#             VALUES (%s, %s, %s)
#         """, (user_to_notify, related_pending_id, message))
#         conn.commit()
#     finally:
#         cur.close()
#         conn.close()

# def get_unread_notification_count(user_id):
#     """
#     Count unread notifications for a user (including broadcasts where user_to_notify = 0).
#     Returns integer.
#     """
#     conn = get_db_connection()
#     cur = conn.cursor()
#     try:
#         cur.execute("""
#             SELECT COUNT(*) FROM notifications
#             WHERE (user_to_notify = %s OR user_to_notify = 0) AND is_read = 0
#         """, (user_id,))
#         count = cur.fetchone()[0]
#     finally:
#         cur.close()
#         conn.close()
#     return int(count or 0)


# # ---------------- Permissions ----------------
# def load_user_permissions(user_id):
#     """
#     Try to load permissions from DB (if you have a permissions table).
#     If not present, return a conservative default list.
#     """
#     try:
#         conn = get_db_connection()
#         cur = conn.cursor(dictionary=True)
#         # Example schema assumed: user_permissions(user_id, permission_name)
#         cur.execute("SELECT permission_name FROM user_permissions WHERE user_id = %s", (user_id,))
#         rows = cur.fetchall()
#         cur.close()
#         conn.close()
#         if rows:
#             return [r["permission_name"] for r in rows]
#     except Exception:
#         # If db table isn't present or query fails, fall back to default permissions:
#         pass

#     # default (change as needed) — conservative set so users can function
#     return ["add_project", "edit_own_project"]


# def _safe_build_url(endpoint_name):
#     """
#     Helper: try to build url_for(endpoint_name) and if it fails, fallback to 'index'.
#     Prevents BuildError when an endpoint isn't defined.
#     """
#     try:
#         return url_for(endpoint_name)
#     except Exception:
#         return url_for("index")


# def safe_redirect(endpoint_name):
#     """
#     Use safe_redirect('some_endpoint') instead of redirect(url_for(...)) directly.
#     """
#     return redirect(_safe_build_url(endpoint_name))


# def requires_permission(permission, allow_own=False):
#     """
#     Decorator to check if user has a given permission.
#     If allow_own=True, user can perform action on their own projects.
#     """
#     def decorator(f):
#         @wraps(f)
#         def wrapper(*args, **kwargs):
#             perms = session.get("permissions", [])
#             user_role = session.get("user_role", "").lower()
#             user_id = session.get("user_id")
#             project_id = kwargs.get("id")  # route parameter

#             # Admin or full access
#             if user_role == "admin" or "all" in perms or permission in perms:
#                 return f(*args, **kwargs)

#             # Check if editing own project
#             if allow_own and "edit_own_project" in perms and project_id:
#                 project_owner_id = get_project_owner_id(project_id)
#                 if project_owner_id == user_id:
#                     return f(*args, **kwargs)

#             flash("⚠️ You do not have permission!", "danger")
#             return redirect(url_for("admin_dashboard"))
#         return wrapper
#     return decorator

# def get_project_owner_id(project_id):
#     conn = get_db_connection()
#     cur = conn.cursor(dictionary=True)
#     cur.execute("SELECT created_by FROM project_summary_table WHERE id=%s", (project_id,))
#     row = cur.fetchone()
#     cur.close()
#     conn.close()
#     return row['created_by'] if row else None
import json
from functools import wraps
from flask import session, flash, redirect, url_for
from db_config import get_db_connection

# ---------------- Notifications ----------------
def create_notification(user_to_notify, message, related_pending_id=None):
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            INSERT INTO notifications 
                (user_to_notify, related_pending_id, message)
            VALUES (%s, %s, %s)
        """, (user_to_notify, related_pending_id, message))
        conn.commit()
    finally:
        cur.close()
        conn.close()


def get_unread_notification_count(user_id):
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT COUNT(*) 
            FROM notifications
            WHERE (user_to_notify = %s OR user_to_notify = 0) 
              AND is_read = 0
        """, (user_id,))
        count = cur.fetchone()[0]
    finally:
        cur.close()
        conn.close()

    return int(count or 0)


# ---------------- Permissions ----------------
def load_user_permissions(user_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT permission_name 
            FROM user_permissions 
            WHERE user_id = %s
        """, (user_id,))
        rows = cur.fetchall()
        cur.close()
        conn.close()

        if rows:
            return [r["permission_name"] for r in rows]

    except Exception:
        pass

    return ["add_project", "edit_own_project"]  # default safe


def _safe_build_url(endpoint_name):
    try:
        return url_for(endpoint_name)
    except:
        return url_for("index")


def safe_redirect(endpoint_name):
    return redirect(_safe_build_url(endpoint_name))


def requires_permission(permission, allow_own=False):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            perms = session.get("permissions", [])
            user_role = session.get("user_role", "").lower()
            user_id = session.get("user_id")

            # Full access conditions
            if user_role == "admin" or "all" in perms or permission in perms:
                return f(*args, **kwargs)

            # Check if editing own project
            if allow_own and "edit_own_project" in perms:
                project_id = kwargs.get("id")
                if project_id:
                    owner_id = get_project_owner_id(project_id)
                    if owner_id == user_id:
                        return f(*args, **kwargs)

            flash("⚠️ You do not have permission!", "danger")
            return safe_redirect("admin_dashboard")
        return wrapper
    return decorator


def get_project_owner_id(project_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("""
            SELECT created_by 
            FROM project_summary_table 
            WHERE id = %s
        """, (project_id,))
        row = cur.fetchone()
    finally:
        cur.close()
        conn.close()

    return row["created_by"] if row else None
