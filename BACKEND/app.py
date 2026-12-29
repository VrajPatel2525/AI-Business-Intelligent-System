# from flask import Flask
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # return "AI BUSINESS INTELLIGENCE SYSTEM - FLASK SERVER RUNNING..!!"
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return "Dashboard Page..!!"



if __name__ == '__main__':
    app.run(debug=True)