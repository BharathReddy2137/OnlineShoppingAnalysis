
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATABASE = os.path.join(
    BASE_DIR, "database", "shopping_analysis.db"
)

CHART_FOLDER = os.path.join(
    BASE_DIR, "visualizations", "charts"
)

FRONTEND_FOLDER = os.path.join(BASE_DIR, "frontend")


def get_connection():
    return sqlite3.connect(DATABASE)


@app.route("/")
def home():
    return jsonify({
        "message": "Online Shopping Analysis API is running!"
    })


@app.route("/dashboard")
def dashboard_page():
    return send_from_directory(FRONTEND_FOLDER, "index.html")


@app.route("/api/dashboard")
def dashboard():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM shopping_customers")
    total_customers = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM shopping_customers
        WHERE Revenue = 1
    """)
    purchases = cursor.fetchone()[0]

    cursor.execute("""
        SELECT ROUND(AVG(PageValues), 2)
        FROM shopping_customers
    """)
    average_page_value = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM shopping_customers
        WHERE VisitorType_Returning_Visitor = 1
    """)
    returning_visitors = cursor.fetchone()[0]

    connection.close()

    return jsonify({
        "total_customers": total_customers,
        "purchases": purchases,
        "average_page_value": average_page_value,
        "returning_visitors": returning_visitors
    })


@app.route("/api/charts/<filename>")
def charts(filename):
    return send_from_directory(CHART_FOLDER, filename)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
