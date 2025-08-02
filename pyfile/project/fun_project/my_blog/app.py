from flask import Flask, render_template, request, redirect

app = Flask(__name__)

posts = []

@app.route('/')
def home():
    return render_template('index.html', posts=posts)

@app.route('/add', methods=['POST'])
def add():
    title = request.form['title']
    content = request.form['content']
    posts.append({'title': title, 'content': content})
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
