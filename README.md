# 📄 LCEL Document Summarization Pipeline

A modular document summarization system built using **LangChain Expression Language (LCEL)**.
Supports both **Map-Reduce** and **Refine** strategies for handling large documents efficiently.

---

## 🚀 Features

* ✅ Built using **LCEL (pipe operator `|`)**
* ✅ Supports **Map-Reduce (fast)** and **Refine (high-quality)** strategies
* ✅ Works with **large documents (10k+ words)**
* ✅ Modular & easy to extend
* ✅ Clean metadata output

---

## 🧠 How It Works

### 🔹 Pipeline Flow

```
document → text_splitter → summarization → final_summary
```

### 🔹 Strategies

#### 1. Map-Reduce

* Split document into chunks
* Summarize each chunk in parallel (Map)
* Combine all summaries (Reduce)

👉 Best for: Speed & large-scale summarization

---

#### 2. Refine

* Start with empty summary
* Iteratively improve summary using each chunk

👉 Best for: Coherence & storytelling

---

## 📥 Input Format

```python
{
  "document": "string",
  "strategy": "map_reduce | refine",
  "llm_model": "string"
}
```

---

## 📤 Output Format

```python
{
  "summary": "Final summarized text",
  "metadata": {
    "strategy": "map_reduce",
    "chunks_processed": 10
  }
}
```

---

## 🛠️ Installation

```bash
pip install -r requirements.txt
```

---

## 🔑 Setup API Key

```bash
export OPENAI_API_KEY=your_api_key
```

(For Windows)

```bash
set OPENAI_API_KEY=your_api_key
```

---

## ▶️ Usage

```bash
python main.py
```

Make sure you have a `sample.txt` file in the same directory.

---

## 🧪 Example

### Input

* 10,000-word research paper
* Strategy: `map_reduce`

### Output

* High-quality 5–6 sentence summary covering key insights

---

## ⚡ Real Use Cases

* 📚 Research paper summarization
* 📰 News aggregation systems
* 📄 Legal / policy document summarization
* 🧠 AI knowledge assistants

---

## 📂 Project Structure

```
lcel_summarizer/
│── main.py
│── requirements.txt
│── README.md
│── sample.txt
```

---

## 🔮 Future Improvements

* Add **PDF loader (PyPDF)**
* Integrate **RAG pipeline**
* Add **LangGraph workflow**
* Support **streaming summaries**

---

## 🏷️ Tech Stack

* LangChain
* LCEL
* OpenAI LLM
* Python

---

## 💡 Interview Tip

Understanding **LCEL vs traditional LLMChain** shows you're up-to-date with modern LangChain practices.

---

## 📜 License

MIT License

---

## 🙌 Author

Your Name
GitHub: https://github.com/your-username
