
import os
import secrets
import string

import psycopg
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for

load_dotenv()

app = Flask(__name__)
DATABASE_URL = os.environ["DATABASE_URL"]


def get_connection():
    return psycopg.connect(DATABASE_URL)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/shorten", methods=["POST"])
def shorten():
    original_url = request.form.get("url", "").strip()

    if not original_url.startswith(("http://", "https://")):
        return "Please enter a valid URL starting with http:// or https://", 400

    characters = string.ascii_letters + string.digits

    with get_connection() as conn:
        with conn.cursor() as cur:
            while True:
                short_code = "".join(
                    secrets.choice(characters) for _ in range(6)
                )

                cur.execute(
                    "SELECT 1 FROM urls WHERE short_code = %s",
                    (short_code,)
                )

                if cur.fetchone() is None:
                    break

            cur.execute(
                """
                INSERT INTO urls (short_code, original_url)
                VALUES (%s, %s)
                """,
                (short_code, original_url)
            )

    short_url = url_for(
        "redirect_to_url",
        short_code=short_code,
        _external=True
    )

    return render_template(
        "result.html",
        original_url=original_url,
        short_url=short_url
    )


@app.route("/<short_code>")
def redirect_to_url(short_code):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT original_url FROM urls WHERE short_code = %s",
                (short_code,)
            )
            result = cur.fetchone()

    if result is None:
        return "Short URL not found.", 404

    return redirect(result[0])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
