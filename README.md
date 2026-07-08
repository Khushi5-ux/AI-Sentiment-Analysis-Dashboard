# 📊 AI Sentiment Analysis Dashboard

An AI-powered web application that analyzes customer reviews using both traditional NLP and Transformer-based models. The dashboard provides interactive visualizations, AI-generated business insights, and downloadable analysis reports.

## 🌐 Live Demo

🔗 **Live App:** https://ai-sentiment-analysis-dashboard-kpxce4wmkfbkcqdcgytwfs.streamlit.app/

🔗 **GitHub Repository:** https://github.com/Khushi5-ux/AI-Sentiment-Analysis-Dashboard

---

# 🚀 Features

- Upload customer reviews in CSV format
- Analyze sentiment using **VADER**
- Analyze sentiment using **RoBERTa Transformer**
- Switch between both models for comparison
- Interactive sentiment dashboard
- Pie Chart & Bar Chart visualization
- Word Cloud generation
- Confidence Score visualization
- AI-generated customer insights using **Groq LLM**
- Search and filter reviews
- Export analyzed data to CSV

---

# 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Frontend | Streamlit |
| Data Processing | Pandas |
| Visualization | Matplotlib, WordCloud |
| NLP | VADER Sentiment |
| Transformer Model | RoBERTa (Hugging Face) |
| AI Summary | Groq (Llama 3.3 70B) |
| Version Control | Git & GitHub |
| Deployment | Streamlit Community Cloud |

---

# 📸 Application Preview

### Dashboard Overview

<img width="959" height="386" alt="image" src="https://github.com/user-attachments/assets/34ec8bc3-94a8-4cbb-9e75-2c325c382e93" />

---

### Visual Analytics

<img width="952" height="413" alt="image" src="https://github.com/user-attachments/assets/f96026c6-3c39-41c3-8b92-21abccfd3e34" />


---

### AI Customer Insights

<img width="933" height="389" alt="image" src="https://github.com/user-attachments/assets/132706e1-8cec-4908-af71-cdd26e13a19c" />


---

### Filter & Export

<img width="935" height="335" alt="image" src="https://github.com/user-attachments/assets/e4421cec-706c-42b5-aa69-fea51f50314b" />


---

# 📂 Project Structure

```text
AI-Sentiment-Analysis-Dashboard/
│
├── dashboard.py
├── analyzer.py
├── transformer_analyzer.py
├── ai_summary.py
├── charts.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── data/
    └── reviews.csv
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Khushi5-ux/AI-Sentiment-Analysis-Dashboard.git
```

Move into the project

```bash
cd AI-Sentiment-Analysis-Dashboard
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GROQ_API_KEY=your_api_key
```

Run the application

```bash
streamlit run dashboard.py
```

---

# 💡 Future Improvements

- Support Excel and JSON uploads
- Real-time review monitoring
- Multi-language sentiment analysis
- Trend analysis over time
- Docker deployment
- Authentication and user accounts

---

# 👨‍💻 Author

**Khushi Pal**

GitHub: https://github.com/Khushi5-ux

LinkedIn: www.linkedin.com/in/khushi-pal-954966248

---

If you found this project useful, consider giving it a ⭐ on GitHub.
