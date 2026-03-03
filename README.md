## AI-Based Plagiarism Detection Tool

This is a simple web app that uses a TF-IDF based machine learning model and cosine similarity to estimate how similar two texts are (as a proxy for plagiarism risk).

### Features

- **Interactive web UI** built with Flask and Bootstrap
- **Paste two texts** (suspected/student vs. reference/source)
- **AI/ML-based similarity score** using TF-IDF + cosine similarity
- **Clear verdict labels** (Low / Moderate / High risk)

### Requirements

- Python 3.9+ installed on your system
- Recommended: a virtual environment

### Setup

1. **Open a terminal** in the project folder:

   ```bash
   cd "plagarism detector"
   ```

2. (Optional but recommended) **Create and activate a virtual environment**:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

### Run the app

```bash
python app.py
```

Then open your browser and go to:

- `http://127.0.0.1:5000/`

Paste your texts and click **Analyze Similarity** to see the similarity percentage and risk verdict.

