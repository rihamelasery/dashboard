from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import pandas as pd
import os
import sys

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import chart generator
from chart_generator import generate_all_charts

# Load data
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, 'products.csv')
df = pd.read_csv(csv_path)

# Generate charts for both light and dark modes
print(" Generating 18 charts for Light and Dark modes with Plotly...")
charts_data = generate_all_charts(df)
print(" Charts ready!")

# Create Flask app
app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')

@app.route('/style.css')
def serve_css():
    return send_from_directory('../frontend', 'style.css')

@app.route('/script.js')
def serve_js():
    return send_from_directory('../frontend', 'script.js')

@app.route('/api/charts')
def get_charts():
    return jsonify(charts_data)

@app.route('/api/products')
def get_products():
    return jsonify(df.to_dict(orient='records'))

@app.route('/api/kpis')
def get_kpis():
    return jsonify({
        'total_products': len(df),
        'avg_price': round(df['price'].mean(), 2),
        'avg_sales': round(df['sales'].mean(), 0),
        'total_sales': int(df['sales'].sum())
    })

if __name__ == '__main__':
    print("\n" + "="*50)
    print("SERVER RUNNING at http://127.0.0.1:5000")
    print("ALL 18 CHARTS GENERATED WITH PLOTLY (INTERACTIVE + DARK MODE SUPPORT)")
    print("USING PANDAS, NUMPY, PLOTLY, SCIPY")
    print("="*50 + "\n")
    app.run(host="0.0.0.0", port=5000)