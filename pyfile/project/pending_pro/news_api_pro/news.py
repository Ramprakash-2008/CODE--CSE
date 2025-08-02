from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

API_KEY = "8db36c45e7c8494e81698a783f7fe924"

CITIES = ["Chennai", "Mumbai", "Delhi", "Bangalore", "Hyderabad"]
GENRES = ["general", "business", "entertainment", "health", "science", "sports", "technology"]

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>News Filter</title>
    <style>
        body { font-family: Arial; background: #f2f2f2; padding: 20px; }
        .box { background: white; padding: 20px; border-radius: 8px; max-width: 600px; margin: auto; }
        .news { margin-top: 20px; }
        .news h3 { margin-bottom: 0; }
        .news p { margin-top: 5px; color: #555; }
    </style>
</head>
<body>
    <div class="box">
        <h2>News Search</h2>
        <form method="POST">
            <label>City:</label>
            <select name="city">
                {% for city in cities %}
                    <option value="{{ city }}">{{ city }}</option>
                {% endfor %}
            </select>
            <label>Genre:</label>
            <select name="genre">
                {% for genre in genres %}
                    <option value="{{ genre }}">{{ genre.title() }}</option>
                {% endfor %}
            </select>
            <button type="submit">Search</button>
        </form>

        {% if articles %}
            <div class="news">
                <h2>News Results:</h2>
                {% for article in articles %}
                    <div>
                        <h3><a href="{{ article.url }}" target="_blank">{{ article.title }}</a></h3>
                        <p>{{ article.description }}</p>
                    </div>
                    <hr>
                {% endfor %}
            </div>
        {% elif no_news %}
            <p>No news found for the selected filters.</p>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    articles = []
    no_news = False

    if request.method == 'POST':
        city = request.form.get("city")
        genre = request.form.get("genre")

        query = f"{genre} {city}"
        url = f"https://newsapi.org/v2/everything?q={query}&apiKey={API_KEY}&pageSize=10"

        try:
            res = requests.get(url)
            data = res.json()
            if data.get("articles"):
                articles = data["articles"]
            else:
                no_news = True
        except:
            no_news = True

    return render_template_string(HTML_TEMPLATE, cities=CITIES, genres=GENRES, articles=articles, no_news=no_news)

if __name__ == '__main__':
    app.run(debug=True)
