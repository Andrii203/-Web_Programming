from flask import request, redirect, url_for, render_template, session, flash, make_response
from app.users import user_bp

VALID_USERS = {
    "user1": "password123",
    "admin": "admin123",
    "andrii": "ipz31"
}


@user_bp.route("/hi/<string:name>")
def greetings(name):
    upper_name = name.upper()
    age = request.args.get("age", None, int)
    return render_template("hi.html", title="Greeting Page", name=upper_name, age=age)


@user_bp.route("/admin")
def admin():
    to_url = url_for("users.greetings", name="administrator", age=45)
    return redirect(to_url)


@user_bp.route("/login", methods=["GET", "POST"])
def login():
    if "username" in session:
        return redirect(url_for("users.profile"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if username in VALID_USERS and VALID_USERS[username] == password:
            session["username"] = username
            flash(f"Вітаємо, {username}! Ви успішно увійшли в систему.", "success")
            return redirect(url_for("users.profile"))
        else:
            flash("Wrong data! Try again!", "danger")
            return redirect(url_for("users.login"))

    return render_template("login.html", title="Login — Вхід у систему")


@user_bp.route("/profile")
def profile():
    if "username" not in session:
        flash("Будь ласка, увійдіть у систему для доступу до профілю.", "danger")
        return redirect(url_for("users.login"))

    username = session["username"]
    theme = request.cookies.get("profile_theme", "light")
    cookies_dict = dict(request.cookies)
    return render_template(
        "profile.html",
        title=f"Профіль — {username}",
        username=username,
        cookies=cookies_dict,
        theme=theme
    )


@user_bp.route("/logout", methods=["POST"])
def logout():
    session.pop("username", None)
    flash("Ви успішно вийшли із системи.", "info")
    return redirect(url_for("users.login"))


@user_bp.route("/cookies/add", methods=["POST"])
def add_cookie():
    if "username" not in session:
        flash("Доступ заборонено. Авторизуйтесь.", "danger")
        return redirect(url_for("users.login"))

    key = request.form.get("cookie_key", "").strip()
    value = request.form.get("cookie_value", "").strip()
    max_age_raw = request.form.get("cookie_max_age", "").strip()

    if not key:
        flash("Ключ кукі не може бути порожнім.", "warning")
        return redirect(url_for("users.profile"))

    response = make_response(redirect(url_for("users.profile")))
    if max_age_raw.isdigit():
        response.set_cookie(key, value, max_age=int(max_age_raw))
    else:
        response.set_cookie(key, value)

    flash(f"Кукі '{key}' успішно збережено.", "success")
    return response


@user_bp.route("/cookies/delete", methods=["POST"])
def delete_cookie():
    if "username" not in session:
        flash("Доступ заборонено. Авторизуйтесь.", "danger")
        return redirect(url_for("users.login"))

    key = request.form.get("delete_key", "").strip()
    if not key:
        flash("Вкажіть ключ кукі для видалення.", "warning")
        return redirect(url_for("users.profile"))

    response = make_response(redirect(url_for("users.profile")))
    response.delete_cookie(key)
    flash(f"Кукі '{key}' видалено.", "info")
    return response


@user_bp.route("/cookies/clear", methods=["POST"])
def clear_cookies():
    if "username" not in session:
        flash("Доступ заборонено. Авторизуйтесь.", "danger")
        return redirect(url_for("users.login"))

    response = make_response(redirect(url_for("users.profile")))
    for key in request.cookies.keys():
        if key != "session":
            response.delete_cookie(key)
    flash("Усі користувацькі кукі видалено.", "info")
    return response


@user_bp.route("/theme/<string:scheme>")
def set_theme(scheme):
    if "username" not in session:
        flash("Авторизуйтесь для зміни теми.", "danger")
        return redirect(url_for("users.login"))

    selected = scheme if scheme in ("light", "dark") else "light"
    response = make_response(redirect(url_for("users.profile")))
    response.set_cookie("profile_theme", selected, max_age=60 * 60 * 24 * 30)
    flash(f"Кольорову схему змінено на: {selected}.", "success")
    return response
