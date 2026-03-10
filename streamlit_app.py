import streamlit as st
import re

st.set_page_config(page_title="AI Text Cleaner", page_icon="✨")

st.title("✨ AI Text Cleaner & Humanizer")

st.write("Paste messy AI generated text and clean it instantly.")

text = st.text_area("Paste your text here", height=300)

# ---------- FUNCTIONS ----------

def remove_extra_spaces(text):
    return re.sub(r'\s+', ' ', text)

def remove_extra_lines(text):
    return re.sub(r'\n\s*\n+', '\n\n', text)

def fix_bullets(text):
    text = re.sub(r'\s*•\s*', '\n• ', text)
    text = re.sub(r'\s*-\s*', '\n- ', text)
    return text

def remove_emojis(text):
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"
        "\U0001F300-\U0001F5FF"
        "\U0001F680-\U0001F6FF"
        "]+",
        flags=re.UNICODE,
    )
    return emoji_pattern.sub('', text)

def remove_special_characters(text):
    return re.sub(r'[^\w\s.,!?;:\n-]', '', text)

def ai_prompt_cleaner(text):
    phrases = [
        "sure, here is",
        "certainly",
        "as an ai language model",
        "i hope this helps",
        "here’s the rewritten text"
    ]
    
    for p in phrases:
        text = re.sub(p, '', text, flags=re.IGNORECASE)
    
    return text.strip()

def humanize_text(text):
    text = re.sub(r'\bmoreover\b', 'also', text, flags=re.I)
    text = re.sub(r'\badditionally\b', 'also', text, flags=re.I)
    text = re.sub(r'\btherefore\b', 'so', text, flags=re.I)
    text = re.sub(r'\bfurthermore\b', 'also', text, flags=re.I)
    return text


# ---------- AUTO CLEAN FUNCTION ----------

def auto_clean(text):
    text = remove_extra_spaces(text)
    text = remove_extra_lines(text)
    text = fix_bullets(text)
    text = remove_emojis(text)
    text = ai_prompt_cleaner(text)
    return text.strip()


# ---------- BUTTONS ----------

st.subheader("Quick Clean")

auto_btn = st.button("⚡ Auto Clean")

st.subheader("Manual Tools")

col1, col2, col3 = st.columns(3)

with col1:
    space_btn = st.button("Remove Spaces")

with col2:
    line_btn = st.button("Remove Line Breaks")

with col3:
    bullet_btn = st.button("Fix Bullets")

col4, col5, col6 = st.columns(3)

with col4:
    emoji_btn = st.button("Remove Emojis")

with col5:
    special_btn = st.button("Remove Special Chars")

with col6:
    prompt_btn = st.button("AI Prompt Cleaner")

human_btn = st.button("✨ Humanize Text")


# ---------- PROCESS ----------

result = text

if auto_btn:
    result = auto_clean(result)

if space_btn:
    result = remove_extra_spaces(result)

if line_btn:
    result = remove_extra_lines(result)

if bullet_btn:
    result = fix_bullets(result)

if emoji_btn:
    result = remove_emojis(result)

if special_btn:
    result = remove_special_characters(result)

if prompt_btn:
    result = ai_prompt_cleaner(result)

if human_btn:
    result = humanize_text(result)


# ---------- OUTPUT ----------

st.subheader("Cleaned Text")

st.text_area("", result, height=300)

st.code(result)

st.caption("Tip: Use the copy icon in the code box to copy the text.")
