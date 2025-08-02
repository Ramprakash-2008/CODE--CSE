from flask import Flask, render_template, request, redirect, url_for, session, send_file, flash
import os
import sqlite3
from datetime import datetime
import pandas as pd
from utils.downloader import download_video
from utils.trimmer import trim_video
from utils.watermark_remover import remove_watermark
from utils.speed_changer import change_speed
from utils.converter import convert_video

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
    conn = sqlite3.connect(DATABASE)
    return conn

# ----------- Routes ------------

@app.route('/')
def home():
    return redirect('/login')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        conn = get_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO users (username, reg_time) VALUES (?, ?)", (username, datetime.now()))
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
    session.pop('username', None)
    return redirect('/login')

@app.route('/downloader', methods=['GET', 'POST'])
def downloader():
    if 'username' not in session:
        return redirect('/login')
    if request.method == 'POST':
        url = request.form['url']
        session['download_url'] = url
        log_download(session['username'], url)
        return redirect('/tools')
    return render_template('downloader.html')

@app.route('/tools')
def tools():
    if 'username' not in session:
        return redirect('/login')

    # Example: fetch tool result data from session or a global cache
    message = session.pop('tool_message', None)
    download_ready = session.pop('download_ready', False)
    file_path = session.pop('file_path', None)

    return render_template(
        'tools.html',
        message=message,
        download_ready=download_ready,
        file_path=file_path
    )


@app.route('/download_original')
def download_original():
    if 'username' not in session:
        return redirect('/login')
    path = download_video(session['download_url'])
    return send_file(path, as_attachment=True)

@app.route('/trimmer', methods=['GET', 'POST'])
def trimmer():
    if 'username' not in session:
        return redirect('/login')

    trimmed_video = None
    message = None

    if request.method == 'POST':
        start = int(request.form['start'])
        end = int(request.form['end'])

        # Case 1: Uploading from local file
        if 'video' in request.files and request.files['video'].filename != '':
            file = request.files['video']
            filename = secure_filename(file.filename)
            local_path = os.path.join('uploads', filename)
            file.save(local_path)

            trimmed_video = trim_video(local_path, start, end)

        # Case 2: Downloading from online URL
        elif 'url' in request.form and request.form['url'].strip() != '':
            url = request.form['url']
            try:
                download_path = download_video(url)  # your yt-dlp logic here
                trimmed_video = trim_video(download_path, start, end)
            except Exception as e:
                message = f"Error downloading video: {str(e)}"
        else:
            message = "Please upload a video or provide a URL."

    return render_template('trimmer.html', trimmed_video=trimmed_video, message=message)

@app.route("/watermark", methods=["GET", "POST"])
def remove_watermark():
    if request.method == "POST":
        video_file = request.files.get("video_file")
        video_url = request.form.get("video_url")
        coords = request.form.get("coords")

        if not coords:
            flash("Please provide watermark coordinates.")
            return redirect(request.url)

        if video_file and video_file.filename != "":
            input_path = save_to_temp(video_file)
        elif video_url:
            input_path = download_from_url(video_url)
            if input_path is None:
                flash("Failed to download video from URL.")
                return redirect(request.url)
        else:
            flash("Please upload a file or paste a video URL.")
            return redirect(request.url)

        try:
            x, y, w, h = map(int, coords.split(','))
        except:
            flash("Invalid coordinate format.")
            return redirect(request.url)

        output_path = input_path.rsplit('.', 1)[0] + "_no_watermark.mp4"
        cmd = f'ffmpeg -i "{input_path}" -vf "delogo=x={x}:y={y}:w={w}:h={h}" -c:a copy "{output_path}"'
        try:
            os.system(cmd)
            return send_file(output_path, as_attachment=True)
        except Exception as e:
            flash(f"Watermark removal error: {e}")
            return redirect(request.url)
    return render_template("watermark.html")


@app.route('/speed', methods=['GET', 'POST'])
def speed():
    if 'username' not in session:
        return redirect('/login')

    if request.method == 'POST':
        # Handle uploaded local video file
        if 'local_file' in request.files and request.files['local_file'].filename != '':
            video = request.files['local_file']
            speed_factor = float(request.form.get('speed_factor', 1.0))

            filename = secure_filename(video.filename)
            input_path = os.path.join('static', 'uploads', filename)
            os.makedirs(os.path.dirname(input_path), exist_ok=True)
            video.save(input_path)

            output_filename = f"speed_{int(time.time())}.mp4"
            output_path = os.path.join('static', 'processed', output_filename)
            os.makedirs(os.path.dirname(output_path), exist_ok=True)

            change_speed(input_path, speed_factor, output_path)
            return send_file(output_path, as_attachment=True)

        # Handle YouTube download path stored in session
        elif 'speed_factor_url' in request.form:
            speed_factor = float(request.form.get('speed_factor_url', 1.0))
            input_path = session.get('download_url')

            if not input_path or not os.path.exists(input_path):
                flash('No valid downloaded YouTube video found. Please use the downloader first.', 'error')
                return redirect('/speed')

            output_filename = f"speed_{int(time.time())}.mp4"
            output_path = os.path.join('static', 'processed', output_filename)
            os.makedirs(os.path.dirname(output_path), exist_ok=True)

            change_speed(input_path, speed_factor, output_path)
            return send_file(output_path, as_attachment=True)

        else:
            flash("No file or URL video selected.", "error")
            return redirect('/speed')

    return render_template('speed.html')


@app.route("/convert", methods=["GET", "POST"])
def convert_video():
    if request.method == "POST":
        video_file = request.files.get("video_file")
        video_url = request.form.get("video_url")
        output_format = request.form.get("format")

        if not output_format:
            flash("Select an output format.")
            return redirect(request.url)

        if video_file and video_file.filename != "":
            input_path = save_to_temp(video_file)
        elif video_url:
            input_path = download_from_url(video_url)
            if input_path is None:
                flash("Failed to download video from URL.")
                return redirect(request.url)
        else:
            flash("Please upload a file or paste a video URL.")
            return redirect(request.url)

        output_path = input_path.rsplit('.', 1)[0] + f"_converted.{output_format}"
        try:
            os.system(f'ffmpeg -i "{input_path}" "{output_path}"')
            return send_file(output_path, as_attachment=True)
        except Exception as e:
            flash(f"Conversion error: {e}")
            return redirect(request.url)
    return render_template("convert.html")


# ------------------ Admin ------------------

@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        if request.form['password'] == 'admin123':
            session['admin'] = True
            return redirect('/admin_dashboard')
        else:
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
    cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    users = cur.fetchall()
    conn.close()
    return render_template('registered_users.html', users=users)

@app.route('/download_history')
def download_history():
    data = pd.read_csv('download_logs.csv')
    return render_template('download_history.html', logs=data.to_records())

@app.route('/login_logs')
def login_logs():
    data = pd.read_csv('login_logs.csv')
    return render_template('login_logs.html', logs=data.to_records())

@app.route('/download_logs_excel')
def download_logs_excel():

    df = pd.read_csv('login_logs.csv')
    path = 'login_logs.xlsx'
    df.to_excel(path, index=False)
    return send_file(path, as_attachment=True)

@app.route('/download_history_excel')
def download_history_excel():
    df = pd.read_csv('download_logs.csv')
    path = 'download_history.xlsx'
    df.to_excel(path, index=False)
    return send_file(path, as_attachment=True)

if __name__ == '__main__':
    if not os.path.exists(DATABASE):
        conn = sqlite3.connect(DATABASE)
        conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, reg_time TEXT)")
        conn.close()
    app.run(debug=True)
