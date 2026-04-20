# Hybrid Text Summarizer using NLP

## Overview

This project is a **Hybrid Text Summarization System** developed using Python.
It generates concise summaries from long text by combining multiple Natural Language Processing techniques.

The system supports:

* Manual text input
* TXT file upload
* PDF file upload

---

## Features

* Extractive text summarization
* Hybrid scoring model
* Supports `.txt` and `.pdf` files
* Adjustable summary length
* Interactive web interface

---

## Technologies Used

* Python
* Streamlit
* Regular Expressions

---

## Algorithms Implemented

* TF-IDF (Term Frequency – Inverse Document Frequency)
* Cosine Similarity
* Sentence Position Scoring
* Vector Space Model

These are implemented **from scratch without using NLP libraries**.

---

## How It Works

1. User inputs text or uploads a file
2. Text is split into sentences
3. Stopwords are removed
4. TF-IDF scores are calculated
5. Sentences are converted into vectors
6. Cosine similarity is computed
7. Sentence importance is calculated using a hybrid model
8. Top-ranked sentences are selected as the summary

---

## Project Structure

hybrid-text-summarizer/
│
├── summarizer.py      # Core algorithm
├── webapp.py          # Streamlit UI
├── file_handler.py    # File reading (TXT/PDF)
├── README.md

---

## How to Run

###  Install dependencies

pip install streamlit PyPDF2

### Run the application

streamlit run webapp.py

### Open in browser

http://localhost:8501

---


### Application Interface

![App Screenshot](screenshot.png)

---

## Author

Tanim Ferdous

