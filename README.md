# 💬 Cameroon Data Assistant - AI Chatbot

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white) ![License](https://img.shields.io/badge/license-Apache--2.0-blue)

A bilingual (English / French) AI chatbot that helps NGO staff, small businesses, students and analysts in Cameroon work with data.

> **Business question:** How can people without a data team get quick, reliable help with indicators, Python, SQL and Power BI, in the language they work in?

---

## What It Does

- Answers in the language you write in: English or French.
- Explains indicators used in Cameroon: food prices, food consumption scores, mobile money, microfinance PAR30 and crop yields.
- Suggests Python, SQL and Power BI (DAX) solutions and explains results in plain language.
- Uses XAF for money and says when it is unsure instead of guessing.

## My Customizations

| Change | Why |
|--------|-----|
| Data-assistant system prompt for Cameroon | Focused, consistent answers about local data work |
| Bilingual welcome, caption and input box | Cameroon is officially bilingual |
| System prompt kept out of the chat history | Users see only the conversation |
| `MODEL` setting at the top of the file | Switch model in one line |
| Sidebar links to my source code and data projects | Connects the app to my portfolio |

## Run It Locally

```bash
git clone https://github.com/TERRA237/cameroon-data-assistant-chatbot.git
cd cameroon-data-assistant-chatbot
pip install -r requirements.txt
streamlit run Chatbot.py
```

Paste your OpenAI API key in the sidebar. The key is used only for your session and is never stored in the repository.

The `pages/` folder keeps the original examples: chat with files, chat with web search, LangChain quickstart, prompt templates and user feedback.

## Credits

Built on [streamlit/llm-examples](https://github.com/streamlit/llm-examples) by Streamlit, used under the Apache-2.0 licence. See `LICENSE`.

## Author

**Mbur Terence L.** - Data Analyst / Data Scientist | Python, Power BI, SQL | Applied AI & Automation
[GitHub @TERRA237](https://github.com/TERRA237) · [LinkedIn](https://www.linkedin.com/in/mbur-terence-lufung/)
