import os
from flask import Flask, render_template, request, send_from_directory, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template("index.html")

@app.route("/secret")
def secret():
    return "<h1>Ты нашёл тайную страницу!</h1>"