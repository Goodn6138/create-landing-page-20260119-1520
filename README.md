# Simple Landing Page with Flask

## Overview
This repository contains a minimal web application that serves a static landing page using a **Flask** backend.

- **index.html** – Basic HTML landing page with a title and some styling.
- **app.py** – Flask server that serves `index.html` at the root URL (`/`).
- **requirements.txt** – Lists the Python dependencies (currently only Flask).
- **README.md** – This documentation.

## Getting Started
### Prerequisites
- Python 3.8+ installed on your machine.
- `pip` (Python package installer).

### Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```
2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows use `venv\Scripts\activate`
   ```
3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
```bash
python app.py
```
The server will start on **http://0.0.0.0:5000/**. Open this URL in a web browser to see the landing page.

## Project Structure
```
├── app.py            # Flask backend
├── index.html        # Static landing page
├── requirements.txt  # Python dependencies
└── README.md         # Documentation
```

## Customization
- Edit `index.html` to change the content, styling, or add more elements.
- Modify `app.py` if you need additional routes or API endpoints.

## License
This project is MIT License. Feel free to use and adapt it for your own needs.
