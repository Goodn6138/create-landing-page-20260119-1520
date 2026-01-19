from flask import Flask, send_from_directory
import os

app = Flask(__name__)

# Serve the landing page
@app.route('/')
def landing_page():
    # Assuming index.html resides in the same directory as app.py
    return send_from_directory(os.path.abspath(os.path.dirname(__file__)), 'index.html')

if __name__ == '__main__':
    # Run in debug mode for development; switch to False in production
    app.run(host='0.0.0.0', port=5000, debug=True)
