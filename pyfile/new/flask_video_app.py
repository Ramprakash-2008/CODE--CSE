from flask import Flask, render_template, request, redirect, url_for, session, send_file, flash
import os
import sqlite3
from datetime import datetime
import pandas as pd
import time
from werkzeug.utils import secure_filename
from utils.downloader import download_video
from utils.trimmer import trim_video
from utils.watermark_remover import remove_watermark as wm_remove
from utils.speed_changer import change_speed
from utils.converter import convert_video as cvt_video

app = Flask(__name__)
app.secret_key = 'your_secret_key'
DATABASE = 'users.db'

# ----------- Helpers ------------

def log_login(username):
    with open('login_logs.csv', 'a') as f:
        f.write(f"{username},{datetime.now()},LOGIN\n")

def log_logout(username):
    with open('login_logs.csv', 'a') as f:
        f.write(f"{username},{datetime.now()},LOGOUT\n")

def log_download(username, link):
    with open('download_logs.csv', 'a') as f:
        f.write(f"{username},{datetime.now()},{link}\n")

def get_db():
    return sqlite3.connect(DATABASE)

def save_to_temp(file):
    path = os.path.join("static", "uploads", secure_filename(file.filename))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    file.save(path)
    return path

def download_from_url(url):
    try:
        return download_video(url)
    except:
        return None

# ----------- Routes ------------

@app.route('/')
def home():
    return redirect('/login')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        conn = get_db()
        conn.execute("INSERT INTO users (username, reg_time) VALUES (?, ?)", (username, datetime.now()))
        conn.commit()
        conn.close()
        return redirect('/login')
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cur.fetchone()
        conn.close()
        if user:
            session['username'] = username
            log_login(username)
            return redirect('/downloader')
        else:
            flash("User not found")
    return render_template('login.html')

@app.route('/logout')
def logout():
    username = session.get('username')
    if username:
        log_logout(username)
    session.clear()
    return redirect('/login')

@app.route('/downloader', methods=['GET', 'POST'])
def downloader():
    if 'username' not in session:
        return redirect('/login')
    if request.method == 'POST':
        url = request.form['url']
        session['download_url'] = download_video(url)
        log_download(session['username'], url)
        session['tool_message'] = 'Video downloaded successfully.'
        session['download_ready'] = True
        session['file_path'] = session['download_url']
        return redirect('/tools')
    return render_template('downloader.html')

@app.route('/tools')
def tools():
    if 'username' not in session:
        return redirect('/login')
    return render_template(
        'tools.html',
        message=session.pop('tool_message', None),
        download_ready=session.pop('download_ready', False),
        file_path=session.pop('file_path', None)
    )

@app.route('/download_original')
def download_original():
    if 'username' not in session:
        return redirect('/login')
    path = session.get('download_url')
    return send_file(path, as_attachment=True)

@app.route('/trimmer', methods=['GET', 'POST'])
def trimmer():
    if 'username' not in session:
        return redirect('/login')
    trimmed_video = message = None
    if request.method == 'POST':
        start = int(request.form['start'])
        end = int(request.form['end'])
        if 'video' in request.files and request.files['video'].filename != '':
            trimmed_video = trim_video(save_to_temp(request.files['video']), start, end)
        elif 'url' in request.form and request.form['url'].strip() != '':
            trimmed_video = trim_video(download_from_url(request.form['url']), start, end)
        else:
            message = "Please upload a video or provide a URL."
    return render_template('trimmer.html', trimmed_video=trimmed_video, message=message)

@app.route('/watermark', methods=['GET', 'POST'])
def watermark():
    if request.method == 'POST':
        file = request.files.get('video_file')
        url = request.form.get('video_url')
        coords = request.form.get('coords')
        if not coords:
            flash("Provide coordinates.")
            return redirect(request.url)
        input_path = save_to_temp(file) if file and file.filename else download_from_url(url)
        if not input_path:
            flash("Invalid video input")
            return redirect(request.url)
        try:
            x, y, w, h = map(int, coords.split(','))
        except:
            flash("Invalid coords format")
            return redirect(request.url)
        output_path = input_path.rsplit('.', 1)[0] + '_no_watermark.mp4'
        os.system(f'ffmpeg -i "{input_path}" -vf "delogo=x={x}:y={y}:w={w}:h={h}" -c:a copy "{output_path}"')
        return send_file(output_path, as_attachment=True)
    return render_template('watermark.html')

@app.route('/speed', methods=['GET', 'POST'])
def speed():
    if 'username' not in session:
        return redirect('/login')
    if request.method == 'POST':
        factor = float(request.form.get('speed_factor', 1.0))
        file = request.files.get('local_file')
        input_path = save_to_temp(file) if file and file.filename else session.get('download_url')
        if not input_path or not os.path.exists(input_path):
            flash("No video provided")
            return redirect('/speed')
        output_path = os.path.join('static', 'processed', f'speed_{int(time.time())}.mp4')
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        change_speed(input_path, factor, output_path)
        return send_file(output_path, as_attachment=True)
    return render_template('speed.html')

@app.route('/convert', methods=['GET', 'POST'])
def convert():
    if request.method == 'POST':
        file = request.files.get('video_file')
        url = request.form.get('video_url')
        fmt = request.form.get('format')
        if not fmt:
            flash("Choose a format")
            return redirect(request.url)
        input_path = save_to_temp(file) if file and file.filename else download_from_url(url)
        if not input_path:
            flash("No valid video")
            return redirect(request.url)
        output_path = input_path.rsplit('.', 1)[0] + f'.{fmt}'
        os.system(f'ffmpeg -i "{input_path}" "{output_path}"')
        return send_file(output_path, as_attachment=True)
    return render_template('convert.html')

# ------------------ Admin ------------------

@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        if request.form['password'] == 'admin123':
            session['admin'] = True
            return redirect('/admin_dashboard')
        flash("Wrong password")
    return render_template('admin_login.html')

@app.route('/admin_dashboard')
def admin_dashboard():
    if not session.get('admin'):
        return redirect('/admin_login')
    return render_template('admin_dashboard.html')

@app.route('/registered_users')
def registered_users():
    conn = get_db()
    users = conn.execute("SELECT * FROM users").fetchall()
    conn.close()
    return render_template('registered_users.html', users=users)

@app.route('/download_history')
def download_history():
    logs = pd.read_csv('download_logs.csv').to_records()
    return render_template('download_history.html', logs=logs)

@app.route('/login_logs')
def login_logs():
    logs = pd.read_csv('login_logs.csv').to_records()
    return render_template('login_logs.html', logs=logs)

@app.route('/download_logs_excel')
def download_logs_excel():
    path = 'login_logs.xlsx'
    pd.read_csv('login_logs.csv').to_excel(path, index=False)
    return send_file(path, as_attachment=True)

@app.route('/download_history_excel')
def download_history_excel():
    path = 'download_history.xlsx'
    pd.read_csv('download_logs.csv').to_excel(path, index=False)
    return send_file(path, as_attachment=True)

if __name__ == '__main__':
    if not os.path.exists(DATABASE):
        conn = sqlite3.connect(DATABASE)
        conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, reg_time TEXT)")
        conn.close()
    app.run(debug=True)
