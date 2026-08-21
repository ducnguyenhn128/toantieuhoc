# -*- coding: utf-8 -*-
"""
App web noi bo: nhap de (hoac chon dang bai de tu sinh) -> xuat phieu .docx
theo template phieu 2 phan cua project.

Chay:  python3 app.py   roi mo http://127.0.0.1:5000
"""
import os
import io
import re
import datetime
import webbrowser
import threading

from flask import Flask, request, jsonify, send_file, render_template, session, redirect, url_for, flash

import generators as G
import curriculum as C
from worksheet import build_phieu_2phan
from db import (init_db, create_teacher, get_teacher_by_username,
                get_teacher_by_id, list_teachers, verify_password,
                log_action, create_worksheet, get_worksheets, get_logs,
                delete_teacher)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "phieu_da_tao")
os.makedirs(OUT_DIR, exist_ok=True)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "talent-math-local-dev-key")

init_db()

# Create default admin if not exists
if not get_teacher_by_username("admin"):
    create_teacher("admin", os.environ.get("ADMIN_PASSWORD", "admin123"), "Quản trị viên", role="admin")


def _lines(text):
    """Tach textarea thanh list cau (bo dong trong, bo so thu tu dau dong neu co)."""
    out = []
    for ln in (text or "").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        ln = re.sub(r"^\s*(?:câu|cau|bài|bai)?\s*\d+\s*[\.\)\:\-]\s*", "", ln,
                    flags=re.IGNORECASE)
        out.append(ln)
    return out


def _safe(name):
    name = re.sub(r"[^0-9A-Za-zÀ-ỹ _-]", "", name).strip().replace(" ", "_")
    return name or "Phieu"


def _current_teacher():
    tid = session.get("teacher_id")
    if not tid:
        return None
    return get_teacher_by_id(tid)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        teacher = get_teacher_by_username(username)
        if teacher and verify_password(teacher, password):
            session["logged_in"] = True
            session["teacher_id"] = teacher["id"]
            session["username"] = teacher["username"]
            session["role"] = teacher["role"]
            session["full_name"] = teacher["full_name"]
            log_action(teacher["id"], "login", f"Đăng nhập thành công", request.remote_addr)
            return redirect(url_for("index"))
        log_action(None, "login_failed", f"Thất bại: {username}", request.remote_addr)
        return render_template("login.html", loi="Tên đăng nhập hoặc mật khẩu không đúng")
    return render_template("login.html")


@app.route("/logout")
def logout():
    tid = session.get("teacher_id")
    if tid:
        log_action(tid, "logout", "Đăng xuất", request.remote_addr)
    session.clear()
    return redirect(url_for("login"))


@app.before_request
def require_login():
    allowed = ["/login", "/static", "/favicon.ico"]
    if any(request.path.startswith(p) for p in allowed):
        return
    if not session.get("logged_in"):
        return redirect(url_for("login"))


@app.route("/")
def index():
    return render_template("index.html", danh_muc=G.danh_muc(),
                           danh_muc_ky=C.danh_muc_ky())


@app.route("/api/de_theo_ky", methods=["POST"])
def api_de_theo_ky():
    d = request.get_json(force=True)
    try:
        de = C.tao_de_on(int(d["lop"]), d["ky"], seed=d.get("seed") or None)
    except Exception as e:
        return jsonify({"ok": False, "loi": str(e)}), 400
    return jsonify({"ok": True, **de})


@app.route("/api/sinh_de", methods=["POST"])
def api_sinh_de():
    d = request.get_json(force=True)
    try:
        cau = G.sinh_de(d["dang_id"], int(d.get("n", 6)),
                        seed=d.get("seed") or None)
    except Exception as e:
        return jsonify({"ok": False, "loi": str(e)}), 400
    return jsonify({"ok": True, "cau": cau})


@app.route("/api/xuat", methods=["POST"])
def api_xuat():
    d = request.get_json(force=True)
    title = (d.get("title") or "PHIẾU LUYỆN TẬP").strip()
    ten_truong = (d.get("ten_truong") or "Talent Math").strip()
    part1 = _lines(d.get("part1"))
    part2 = _lines(d.get("part2"))
    if not part1 and not part2:
        return jsonify({"ok": False, "loi": "Chưa có câu hỏi nào ở Phần 1 hoặc Phần 2."}), 400

    kw = dict(
        title=title, part1=part1, part2=part2, ten_truong=ten_truong,
        instr_p1=(d.get("instr_p1") or "Trả lời ngắn (ghi đáp số vào ô bên phải):").strip(),
        instr_p2=(d.get("instr_p2") or "Giải bài toán sau (trình bày bài giải vào ô li):").strip(),
        p2_cols=int(d.get("p2_cols", 1)),
        p2_grid_rows=int(d.get("p2_grid_rows", 14)),
        p2_sq_cm=float(d.get("p2_sq_cm", 0.6)),
        fsz=int(d.get("fsz", 13)),
    )

    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    fname = f"{_safe(title)}_{stamp}.docx"
    fpath = os.path.join(OUT_DIR, fname)
    build_phieu_2phan(out=fpath, **kw)

    # Log worksheet creation
    tid = session.get("teacher_id")
    grade = d.get("grade") or None
    period = d.get("period") or None
    export_date = d.get("export_date") or None
    if tid:
        create_worksheet(tid, title, grade, period, fpath, export_date=export_date)
        log_action(tid, "export_worksheet", f"Xuất: {title} | Lớp {grade or '-'} | {period or '-'} | Ngày {export_date or '-'}", request.remote_addr)

    with open(fpath, "rb") as f:
        data = f.read()
    return send_file(
        io.BytesIO(data),
        as_attachment=True,
        download_name=fname,
        mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )


# ---- Admin: teacher management ----

@app.route("/admin/teachers")
def admin_teachers():
    if session.get("role") != "admin":
        return redirect(url_for("index"))
    teachers = list_teachers()
    return render_template("admin_teachers.html", teachers=teachers)


@app.route("/admin/teachers/add", methods=["POST"])
def admin_add_teacher():
    if session.get("role") != "admin":
        return jsonify({"ok": False, "loi": "Không có quyền"}), 403
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    full_name = request.form.get("full_name", "").strip()
    role = request.form.get("role", "teacher")
    if not username or not password or not full_name:
        flash("Thiếu thông tin", "error")
        return redirect(url_for("admin_teachers"))
    tid = create_teacher(username, password, full_name, role)
    if tid:
        log_action(session.get("teacher_id"), "create_teacher", f"Tạo giáo viên: {username} ({full_name})", request.remote_addr)
        flash("Đã thêm giáo viên", "ok")
    else:
        flash("Tên đăng nhập đã tồn tại", "error")
    return redirect(url_for("admin_teachers"))


@app.route("/admin/teachers/delete/<int:tid>", methods=["POST"])
def admin_delete_teacher(tid):
    if session.get("role") != "admin":
        return jsonify({"ok": False, "loi": "Không có quyền"}), 403
    if tid == session.get("teacher_id"):
        flash("Không thể xóa chính mình", "error")
        return redirect(url_for("admin_teachers"))
    delete_teacher(tid)
    log_action(session.get("teacher_id"), "delete_teacher", f"Xóa giáo viên id={tid}", request.remote_addr)
    flash("Đã xóa", "ok")
    return redirect(url_for("admin_teachers"))


@app.route("/admin/logs")
def admin_logs():
    if session.get("role") != "admin":
        return redirect(url_for("index"))
    logs = get_logs(limit=200)
    return render_template("admin_logs.html", logs=logs)


@app.route("/admin/worksheets")
def admin_worksheets():
    if session.get("role") != "admin":
        return redirect(url_for("index"))
    wss = get_worksheets(limit=100)
    return render_template("admin_worksheets.html", worksheets=wss)


def _open_browser():
    webbrowser.open("http://127.0.0.1:5000")


if __name__ == "__main__":
    threading.Timer(1.2, _open_browser).start()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
