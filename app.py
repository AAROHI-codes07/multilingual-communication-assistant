import streamlit as st
import html
import re
from deep_translator import GoogleTranslator

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Multilingual Communication Assistant",
    page_icon="🌍",
    layout="centered"
)

# --------------------------------
# APPLICATION TITLE
# --------------------------------

st.title("🌍 Multilingual Communication Assistant")

st.write(
    "Break language barriers and communicate with the world!"
)

st.divider()

# --------------------------------
# LANGUAGE DATA
# --------------------------------

languages = {
    "English": "en",
    "Hindi": "hi",
    "Japanese": "ja",
    "Korean": "ko",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Russian": "ru",
    "Bengali": "bn",
    "Urdu": "ur",
    "Sanskrit": "sa"
}

# --------------------------------
# TRANSLATION FUNCTION
# --------------------------------

def translate_text(text, source, target):

    text = text.strip()

    if not text:
        raise ValueError("Please enter some text.")

    if len(text) > 4500:
        raise ValueError(
            "Please keep your message under 4500 characters."
        )

    try:
        translator = GoogleTranslator(
            source=source,
            target=target
        )

        translated = translator.translate(text)

        if not translated or not translated.strip():
            raise ValueError(
                "The translation service returned an empty result."
            )

        translated = html.unescape(translated.strip())

        if translated.lower() == text.lower():
            # Identical text can be valid for names,
            # technical terms and shared vocabulary.
            st.warning(
                "The translated text is identical to the original. "
                "Check whether the selected languages are correct."
            )

        return translated

    except Exception as error:
        raise RuntimeError(
            f"Translation service error: {error}"
        ) from error


# --------------------------------
# LANGUAGE SELECTION
# --------------------------------

col1, col2 = st.columns(2)

with col1:

    source_language = st.selectbox(
        "Translate from:",
        list(languages.keys()),
        index=0
    )

with col2:

    target_language = st.selectbox(
        "Translate into:",
        list(languages.keys()),
        index=1
    )

# --------------------------------
# TRANSLATION MODE
# --------------------------------

translation_mode = st.radio(
    "Translation style:",
    ["Natural translation", "Literal translation"],
    horizontal=True
)

st.caption(
    "Natural translation focuses on meaning and context. "
    "Literal translation stays closer to the original wording."
)

# --------------------------------
# TEXT INPUT
# --------------------------------

user_text = st.text_area(
    "Enter your message:",
    placeholder="Example: I am not going to the market today.",
    height=150,
    max_chars=4500
)

st.caption(f"Characters: {len(user_text)} / 4500")

# --------------------------------
# TRANSLATION HISTORY
# --------------------------------

if "translation_history" not in st.session_state:
    st.session_state.translation_history = []

# --------------------------------
# TRANSLATE BUTTON
# --------------------------------

if st.button(
    "🌐 Translate",
    use_container_width=True,
    type="primary"
):

    if not user_text.strip():

        st.warning("Please enter some text first.")

    elif source_language == target_language:

        st.info("Please select two different languages.")

    else:

        try:

            with st.spinner("Translating your message..."):

                result = translate_text(
                    user_text,
                    languages[source_language],
                    languages[target_language]
                )

            st.session_state.translated_result = result

            st.session_state.translation_history.insert(
                0,
                {
                    "source": source_language,
                    "target": target_language,
                    "original": user_text,
                    "translated": result
                }
            )

            st.success("Translation completed!")

        except Exception as error:

            st.error("Translation could not be completed.")

            st.caption(str(error))

# --------------------------------
# TRANSLATION RESULT
# --------------------------------

if "translated_result" in st.session_state:

    st.divider()

    st.subheader("Translated Message")

    st.text_area(
        "Your translation:",
        value=st.session_state.translated_result,
        height=150,
        key="display_translation"
    )

    st.download_button(
        "⬇️ Download Translation",
        data=st.session_state.translated_result,
        file_name="translation.txt",
        mime="text/plain",
        use_container_width=True
    )

# --------------------------------
# TRANSLATION HISTORY
# --------------------------------

if st.session_state.translation_history:

    st.divider()

    with st.expander("🕘 Translation History"):

        for index, item in enumerate(
            st.session_state.translation_history
        ):

            st.markdown(
                f"**{item['source']} → {item['target']}**"
            )

            st.write("Original:", item["original"])

            st.write("Translated:", item["translated"])

            st.divider()

        if st.button("Clear History"):

            st.session_state.translation_history = []

            if "translated_result" in st.session_state:
                del st.session_state.translated_result

            st.rerun()

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Multilingual Communication Assistant | "
    "Designed to connect people across languages."
)



          
        
       
   
      
