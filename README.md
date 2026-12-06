# AI-Powered News Credibility Analysis System

## 1. Project Overview

The AI-Powered News Credibility Analysis System is a web-based application designed to help users examine news articles and discover whether published fact-checking information is available for their claims.

Users can submit news articles through a URL or by pasting article content. The application extracts candidate claims, searches the Google Fact Check Tools API and displays available fact-check information.

The system also provides a dashboard and analysis history to help users review previous analyses.

## 2. Objectives

- Analyze news articles submitted through URLs or pasted text.
- Extract important candidate claims from news content.
- Search published fact-checking records.
- Display available fact-check ratings and publisher information.
- Examine basic publisher transparency indicators.
- Maintain a history of previously analyzed articles.
- Present analysis statistics through a dashboard.

## 3. Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript
- Chart.js

### Backend
- Python 3.12
- Flask

### Database
- SQLite
- Flask-SQLAlchemy

### APIs and Libraries
- Google Fact Check Tools API
- Requests
- BeautifulSoup
- Trafilatura
- spaCy
- NLTK
- Scikit-learn
- Pandas
- NumPy

## 4. Main Features

1. News Article Submission – Accepts article URLs and pasted news content.
2. Article Extraction – Extracts article text and title from supported webpages.
3. Claim Extraction – Identifies candidate factual sentences.
4. Fact-Check Search – Searches Google's published fact-check database.
5. Publisher Information – Displays basic source transparency indicators.
6. Analysis Results – Displays available fact-check information and explanations.
7. Dashboard – Displays analysis statistics using charts.
8. Analysis History – Stores and displays previous analyses.

## 5. Project Folder Structure

```text
AI_NEWS_CREDIBILITY_SYSTEM/
│
├── app.py
├── analyzer.py
├── config.py
├── database.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── services/
│   ├── article_extractor.py
│   ├── source_checker.py
│   ├── claim_extractor.py
│   ├── evidence_retriever.py
│   └── claim_verifier.py
│
├── templates/
│   ├── index.html
│   ├── dashboard.html
│   ├── result.html
│   ├── history.html
│   └── about.html
│
├── static/
│   ├── css/
│   └── js/
│
├── dataset/
├── models/
└── instance/
```

## 6. Installation and Execution

### Step 1: Clone or download the project

Download the project folder to your computer.

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the API key

Create a `.env` file in the project root:

```env
GOOGLE_FACT_CHECK_API_KEY=your_google_api_key
FLASK_SECRET_KEY=your_secret_key
```

Never upload your real API key