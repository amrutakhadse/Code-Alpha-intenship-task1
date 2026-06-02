import streamlit as st
import requests
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌐",
    layout="wide"
)

# Language dictionary
LANGUAGES = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Chinese (Simplified)": "zh",
    "Hindi": "hi",
    "Arabic": "ar",
    "Dutch": "nl",
    "Polish": "pl",
    "Turkish": "tr",
    "Korean": "ko"
}

def translate_text(text, source_lang, target_lang):
    """
    Translate text using MyMemory Translation API (free, no API key required)
    """
    if not text.strip():
        return ""
    
    try:
        # MyMemory API endpoint
        url = f"https://api.mymemory.translated.net/get?q={text}&langpair={source_lang}|{target_lang}"
        
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        if data['responseStatus'] == 200:
            return data['responseData']['translatedText']
        else:
            return f"Error: {data.get('responseDetails', 'Translation failed')}"
    
    except requests.exceptions.RequestException as e:
        return f"Network Error: Unable to connect to translation service. Please check your internet connection."
    except Exception as e:
        return f"Error: {str(e)}"

# Main UI
st.title("🌐 Language Translation Tool")
st.markdown("---")
st.markdown("Enter text below and select languages to translate.")

# Create two columns for source and target language selection
col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Source Language",
        options=list(LANGUAGES.keys()),
        index=0,
        key="source_lang"
    )

with col2:
    target_language = st.selectbox(
        "Target Language",
        options=list(LANGUAGES.keys()),
        index=1,
        key="target_lang"
    )

# Text input area
source_text = st.text_area(
    "Enter text to translate:",
    height=150,
    placeholder="Type or paste your text here..."
)

# Translate button
if st.button("Translate", type="primary", use_container_width=True):
    if source_text.strip():
        with st.spinner("Translating..."):
            source_lang_code = LANGUAGES[source_language]
            target_lang_code = LANGUAGES[target_language]
            
            # Prevent translation if source and target are the same
            if source_lang_code == target_lang_code:
                st.warning("Source and target languages are the same. Please select different languages.")
            else:
                translated_text = translate_text(source_text, source_lang_code, target_lang_code)
                
                # Display translated text
                st.markdown("### Translated Text:")
                st.success(translated_text)
                
                # Copy button
                if translated_text and not translated_text.startswith("Error"):
                    st.code(translated_text, language=None)
                    st.info("💡 Tip: You can copy the translated text from the code block above.")
    else:
        st.warning("Please enter some text to translate.")

# Footer
st.markdown("---")
st.markdown("Powered by MyMemory Translation API | Built with Streamlit")
