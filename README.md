## 🔬 Scientific Facts for Kids

An AI-powered educational tool that generates fun, age-appropriate science facts for kids aged 8–12, built with LangChain and Streamlit.

### ✨ Features

- Choose from 5 science topics: **Space, Animals, Plants, Ocean, Human Body**
- Select difficulty: **Easy, Medium, or Fun**
- Generates concise, emoji-enriched facts using a LangChain `PromptTemplate`
- Powered by `gpt-4o-mini` via LangChain's `ChatOpenAI`

### 🛠️ Tech Stack

| Layer | Tool |
|---|---|
| LLM | OpenAI `gpt-4o-mini` |
| LLM Framework | LangChain (`langchain-openai`) |
| UI | Streamlit |
| Config | `python-dotenv` |

### 🚀 Getting Started

```bash
git clone https://github.com/your-username/scientific-facts-kids
cd scientific-facts-kids
pip install -r requirements.txt
```

Add your OpenAI API key to a `.env` file:

```
OPENAI_API_KEY=your_key_here
```

Run the app:

```bash
streamlit run scientific_tool.py
```

### 📁 Project Structure

```
scientific-facts-kids/
├── scientific_tool.py   # Main Streamlit app
├── .env                 # API key (not committed)
├── requirements.txt
└── README.md
```

### 🧠 How It Works

A `PromptTemplate` injects the selected `topic` and `difficulty` into a structured prompt, which is passed to the LLM via `llm.invoke()`. The model returns a 3-sentence science fact tailored to the chosen parameters.

