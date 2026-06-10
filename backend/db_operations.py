import bcrypt
import psycopg2
from datetime import datetime
from database.db_setup import get_connection


def register_student(name, email, password, phone="", district=""):
    try:
        conn = get_connection()
        cur  = conn.cursor()
        cur.execute("SELECT id FROM students WHERE email = %s", (email,))
        if cur.fetchone():
            return False, "Email already registered!"
        pw_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        cur.execute("""
            INSERT INTO students (name, email, password_hash, phone, district)
            VALUES (%s, %s, %s, %s, %s) RETURNING id
        """, (name, email, pw_hash, phone, district))
        student_id = cur.fetchone()[0]
        conn.commit()
        return True, student_id
    except Exception as e:
        return False, str(e)
    finally:
        cur.close(); conn.close()


def login_student(email, password):
    try:
        conn = get_connection()
        cur  = conn.cursor()
        cur.execute("""
            SELECT id, name, email, password_hash, district
            FROM students WHERE email = %s
        """, (email,))
        row = cur.fetchone()
        if not row:
            return False, "Email not found!"
        sid, name, email_db, pw_hash, district = row
        if not bcrypt.checkpw(password.encode(), pw_hash.encode()):
            return False, "Wrong password!"
        cur.execute("UPDATE students SET last_login = %s WHERE id = %s",
                    (datetime.now(), sid))
        conn.commit()
        return True, {"id": sid, "name": name,
                      "email": email_db, "district": district}
    except Exception as e:
        return False, str(e)
    finally:
        cur.close(); conn.close()


def save_student_profile(student_id, stream, marks, interest,
                          income, study_mode="Any",
                          hobbies="", language="English"):
    try:
        conn = get_connection()
        cur  = conn.cursor()
        cur.execute("""
            INSERT INTO student_profiles
                (student_id, stream, marks_12th, interest,
                 family_income, study_mode, hobbies,
                 language_pref, updated_at)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT (student_id)
            DO UPDATE SET
                stream        = EXCLUDED.stream,
                marks_12th    = EXCLUDED.marks_12th,
                interest      = EXCLUDED.interest,
                family_income = EXCLUDED.family_income,
                updated_at    = EXCLUDED.updated_at
        """, (student_id, stream, marks, interest, income,
              study_mode, hobbies, language, datetime.now()))
        conn.commit()
        return True, "Saved!"
    except Exception as e:
        return False, str(e)
    finally:
        cur.close(); conn.close()


def save_career_result(student_id, top3_careers,
                        ai_roadmap, salary_start, salary_5yr):
    try:
        conn = get_connection()
        cur  = conn.cursor()
        c1, s1 = top3_careers[0]
        c2, s2 = top3_careers[1] if len(top3_careers) > 1 else ("", 0)
        c3, s3 = top3_careers[2] if len(top3_careers) > 2 else ("", 0)
        cur.execute("""
            INSERT INTO career_results
                (student_id, predicted_career, match_score,
                 career_2nd, score_2nd, career_3rd, score_3rd,
                 ai_roadmap, salary_start, salary_5yr)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (student_id, c1, s1, c2, s2, c3, s3,
              ai_roadmap, salary_start, salary_5yr))
        conn.commit()
        return True, "Saved!"
    except Exception as e:
        return False, str(e)
    finally:
        cur.close(); conn.close()


def get_student_results(student_id):
    try:
        conn = get_connection()
        cur  = conn.cursor()
        cur.execute("""
            SELECT predicted_career, match_score,
                   career_2nd, score_2nd,
                   career_3rd, score_3rd,
                   salary_start, salary_5yr, created_at
            FROM career_results
            WHERE student_id = %s
            ORDER BY created_at DESC
        """, (student_id,))
        rows = cur.fetchall()
        results = []
        for r in rows:
            results.append({
                "career": r[0], "score": r[1],
                "career_2": r[2], "score_2": r[3],
                "career_3": r[4], "score_3": r[5],
                "salary_start": r[6], "salary_5yr": r[7],
                "date": r[8].strftime("%d %b %Y %I:%M %p")
            })
        return results
    except Exception as e:
        return []
    finally:
        cur.close(); conn.close()


def get_all_students():
    try:
        conn = get_connection()
        cur  = conn.cursor()
        cur.execute("""
            SELECT s.id, s.name, s.email, s.district,
                   s.created_at, p.stream, p.marks_12th,
                   r.predicted_career
            FROM students s
            LEFT JOIN student_profiles p ON s.id = p.student_id
            LEFT JOIN (
                SELECT DISTINCT ON (student_id)
                    student_id, predicted_career
                FROM career_results
                ORDER BY student_id, created_at DESC
            ) r ON s.id = r.student_id
            ORDER BY s.created_at DESC
        """)
        rows = cur.fetchall()
        students = []
        for r in rows:
            students.append({
                "id": r[0], "name": r[1],
                "email": r[2], "district": r[3],
                "joined": r[4].strftime("%d %b %Y") if r[4] else "-",
                "stream": r[5] or "-",
                "marks": r[6] or "-",
                "career": r[7] or "Not searched yet",
            })
        return students
    except Exception as e:
        return []
    finally:
        cur.close(); conn.close()