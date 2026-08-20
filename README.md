# AI LinkedIn Post Generator 🚀

An AI-powered LinkedIn post generator built with **Python, LangChain, Google Gemini, Streamlit, and Pandas**. The application generates LinkedIn posts based on a selected **topic, language, and post length**, while using relevant existing posts as few-shot examples to guide the generated writing style.

## ✨ Features

* 🤖 Generate LinkedIn posts using **Google Gemini**
* 🏷️ Select a specific **topic/tag**
* 🌐 Generate posts in **English or Hinglish**
* 📏 Choose post length: **Short, Medium, or Long**
* 🎯 Uses **few-shot prompting** with relevant existing posts
* 🧹 Automatically extracts post metadata such as:

  * Line count
  * Language
  * Tags
* 🔄 Unifies similar tags into standardized categories
* 🖥️ Simple interactive interface built with **Streamlit**

## 🛠️ Tech Stack

* **Python**
* **LangChain**
* **Google Gemini**
* **Streamlit**
* **Pandas**
* **JSON**
* **python-dotenv**

## 🏗️ Project Architecture

```text
Raw LinkedIn Posts
        │
        ▼
   Preprocessing
        │
        ├── Extract line count
        ├── Detect language
        └── Extract tags
        │
        ▼
 Processed Posts Dataset
        │
        ▼
   Few-Shot Filtering
        │
        ├── Topic
        ├── Language
        └── Length
        │
        ▼
 Relevant Examples
        │
        ▼
 Dynamic Prompt
        │
        ▼
 Google Gemini
        │
        ▼
 Generated LinkedIn Post
        │
        ▼
    Streamlit UI
```

## 📂 Project Structure

```text
ai-linkedin-post-generator/
│
├── data/
│   ├── raw_posts.json
│   └── processed_posts.json
│
├── main.py
├── post_generator.py
├── few_shots.py
├── preprocess.py
├── llm_helper.py
├── requirements.txt
└── README.md
```

## ⚙️ How It Works

### 1. Data Preprocessing

The application processes raw LinkedIn posts and uses Gemini to extract metadata including **line count, language, and tags**.

Similar tags are also unified into common categories such as `Job Search`, `Motivation`, and `Self Improvement`.

### 2. Few-Shot Example Selection

Based on the user's selected:

* Topic
* Language
* Post length

the application filters relevant posts from the processed dataset.

Up to two matching posts are added to the prompt as examples, allowing Gemini to follow the desired writing style.

### 3. Post Generation

The selected parameters and relevant examples are passed to Gemini through LangChain, which generates the final LinkedIn post.

### 4. Streamlit Interface

The user can select the topic, language, and length through a simple Streamlit interface and generate the post with a single click.

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/ai-linkedin-post-generator.git
cd ai-linkedin-post-generator
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Do **not** commit your `.env` file or API key to GitHub.

## ▶️ Run the Application

First, preprocess the raw posts if required:

```bash
python preprocess.py
```

Then start the Streamlit application:

```bash
streamlit run main.py
```

The application will open in your browser.

## 🎯 Example

Select:

```text
Topic: Job Search
Language: English
Length: Medium
```

The application retrieves relevant examples from the dataset and uses them as few-shot examples to generate a new LinkedIn post.

## 📌 Key Concepts Demonstrated

* Large Language Models (LLMs)
* Google Gemini API
* LangChain
* Prompt Engineering
* Few-Shot Learning
* NLP Metadata Extraction
* Structured JSON Output
* Data Preprocessing
* Streamlit Application Development

## 📄 License

This project is intended for educational and portfolio purposes.
