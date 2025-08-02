from flask import Flask, request, redirect, session, render_template_string
import os, csv, datetime, requests

app = Flask(__name__)
app.secret_key = 'secretkey'

NEWS_API_KEY = '8db36c45e7c8494e81698a783f7fe924'
LOG_FILE = 'log.csv'

STYLE = """
<style>
body { font-family: Arial; margin: 0; padding: 0; background: #f5f5f5; }
.login-box, .card, .navbar { background: white; margin: 20px auto; padding: 20px; border-radius: 10px; max-width: 600px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
.login-box input, select, button { padding: 10px; margin: 5px; width: 90%; }
button { background: #2196F3; color: white; border: none; cursor: pointer; }
.card h3 { margin: 0; }
.card small { color: gray; }
.card a { color: #2196F3; text-decoration: none; }
.navbar { background: #2196F3; color: white; padding: 15px; text-align: center; font-weight: bold; }
</style>
"""

LOGIN_TEMPLATE = f'''
<html><head><title>Login</title>{STYLE}</head><body>
<div class='login-box'>
<h2>Login</h2>
<form method='post'>
<input name='user' placeholder='Enter username'>
<button>Login</button>
</form>
</div>
</body></html>
'''

NEWS_TEMPLATE = '''
<html><head><title>News Feed</title>{STYLE}</head><body>
<div class='navbar'>Welcome, {{session['user']}} | <a href='/logout' style='color:white;'>Logout</a></div>
<form method='post' style='text-align:center;padding:20px;'>
<input name='city' placeholder='Enter City' value='{{ city }}'>
<select name='genre'>
  <option value=''>Select Genre</option>
  <option value='Politics'>Politics</option>
  <option value='Sports'>Sports</option>
  <option value='Technology'>Technology</option>
  <option value='Entertainment'>Entertainment</option>
</select>
<button>Search News</button>
</form>
{% for n in news_list %}
  <div class='card'>
    <h3>{{ n[1] }}</h3>
    <small><b>{{ n[3] }}</b> | {{ n[4] }} | {{ n[5] }}</small>
    <p>{{ n[2][:300] }}...</p>
    <a href="{{ n[0] }}" target="_blank">Read Full</a>
  </div>
{% endfor %}
</body></html>
'''

def fetch_news(city="", genre=""):
    url = "https://newsapi.org/v2/everything"
    query = f"{genre} {city}".strip()
    params = {
        'q': query if query else 'india',
        'sortBy': 'publishedAt',
        'apiKey': NEWS_API_KEY,
        'language': 'en',
        'pageSize': 10
    }
    try:
        response = requests.get(url, params=params)
        data = response.json()
        news_list = []
        for article in data.get('articles', []):
            news_list.append([
                article['url'],
                article['title'],
                article['description'] or '',
                article['source']['name'],
                article['publishedAt'],
                article['author'] or ''
            ])
        return news_list
    except Exception as e:
        print("Error fetching news:", e)
        return []

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form['user']
        session['user'] = user
        log_login(user)
        return redirect('/news')
    return LOGIN_TEMPLATE

def log_login(user):
    now = datetime.datetime.now()
    log_entry = [user, now.strftime('%Y-%m-%d'), now.strftime('%H:%M:%S')]
    file_exists = os.path.exists(LOG_FILE)
    with open(LOG_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['Username', 'Date', 'Time'])
        writer.writerow(log_entry)

@app.route('/news', methods=['GET', 'POST'])
def news():
    if 'user' not in session:
        return redirect('/')
    city = ''
    genre = ''
    news_list = []
    if request.method == 'POST':
        city = request.form.get('city', '')
        genre = request.form.get('genre', '')
    news_list = fetch_news(city, genre)
    return render_template_string(NEWS_TEMPLATE, news_list=news_list, city=city)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
