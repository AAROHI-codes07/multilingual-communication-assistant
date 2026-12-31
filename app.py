

import streamlit as st
import requests
import html

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Multilingual Assistant",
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
    "Chinese": "zh",
    "Arabic": "ar",
    "Russian": "ru",
    "Bengali": "bn",
    "Urdu": "ur",
    "Sanskrit": "sa"
}

# --------------------------------
# LANGUAGE SELECTION
# --------------------------------

col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Translate from:",
        list(languages.keys())
    )

with col2:
    target_language = st.selectbox(
        "Translate into:",
        list(languages.keys()),
        index=1
    )

# --------------------------------
# TEXT INPUT
# --------------------------------

user_text = st.text_area(
    "Enter your message:",
    placeholder="Type something here...",
    height=150
)

# --------------------------------
# TRANSLATION FUNCTION
# --------------------------------

def translate_text(text, source, target):

    url = "https://api.mymemory.translated.net/get"

    parameters = {
        "q": text,
        "langpair": source + "|" + target
    }

    response = requests.get(
        url,
        params=parameters,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    if data.get("responseStatus") != 200:
        raise ValueError(
            data.get("responseDetails", "Translation failed.")
        )

    translated = data["responseData"]["translatedText"]

    return html.unescape(translated)


# --------------------------------
# TRANSLATE BUTTON
# --------------------------------

if st.button("🌐 Translate", use_container_width=True):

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

            st.success("Translation completed!")

            st.subheader("Translated Message")

            st.text_area(
                "Your translation:",
                value=result,
                height=150
            )

            st.download_button(
                "Download Translation",
                data=result,
                file_name="translation.txt",
                mime="text/plain"
            )

        except Exception as error:

            st.error(
                "Translation could not be completed."
            )

            st.caption(str(error))


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Multilingual Communication Assistant | "
    "Designed to connect people across languages.") 



