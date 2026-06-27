from flask import Flask, jsonify, render_template
from flask_cors import CORS
import random
from quotes import quotes

app = Flask(__name__)
CORS(app)

last_quote = None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/quote")
def random_quote():
    global last_quote

    quote = random.choice(quotes)

    while quote == last_quote and len(quotes) > 1:
        quote = random.choice(quotes)

    last_quote = quote

    return jsonify(quote)


if __name__ == "__main__":
    app.run(debug=True)