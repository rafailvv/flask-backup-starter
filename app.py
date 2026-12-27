import os

import psycopg
from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)

PAGE = """<!doctype html>
<html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Учебные заметки</title>
<style>
body{max-width:38rem;margin:10vh auto;padding:1rem;background:#f6f7fa;color:#192034;font:18px system-ui}
form{display:flex;gap:.5rem}input,button,li{border:0;border-radius:12px;padding:1rem;font:inherit}
input{flex:1;min-width:0}button{background:#244fc1;color:white;cursor:pointer}
ul{padding:0}li{list-style:none;background:white;margin:.6rem 0;overflow-wrap:anywhere}
</style>
<h1>Учебные заметки</h1>
<form method="post"><input name="body" placeholder="Например, Проверка 01"
 aria-label="Текст заметки" required maxlength="160"><button>Добавить</button></form>
<ul>{% for note in notes %}<li>{{ note }}</li>{% endfor %}</ul></html>"""


@app.route("/", methods=["GET", "POST"])
def index():
    with psycopg.connect(host="db", dbname=os.environ["DB_NAME"],
                         user=os.environ["DB_USER"], password=os.environ["DB_PASSWORD"]) as db:
        if request.method == "POST":
            body = request.form.get("body", "").strip()
            if not 1 <= len(body) <= 160:
                return "Введи от 1 до 160 символов", 400
            db.execute("INSERT INTO notes (body) VALUES (%s)", (body,))
            return redirect("/")
        rows = db.execute("SELECT body FROM notes ORDER BY id DESC").fetchall()
    return render_template_string(PAGE, notes=[row[0] for row in rows])
