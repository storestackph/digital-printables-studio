import streamlit as st
from google import genai
from google.genai import types
from pdf_builder import build_product_pdf
from schema import DigitalProduct

st.set_page_config(page_title="Digital Printables Studio", page_icon="📚")
st.title("Digital Printables Studio")

PRODUCT_CONFIG = {
    "Kids' Workbook": (
        "tracing",
        "Target age (e.g., Ages 3-5)",
        "Include 5 short tracing items per page with simple words and subtext as the tracing letters/word.",
    ),
    "Planner / Organizer": (
        "planner",
        "Audience (e.g., Students, Moms, Freelancers)",
        "Include 6 actionable checklist or focus items per page.",
    ),
    "Memory Book / Photo Album": (
        "photo_album",
        "Occasion (e.g., Baby's First Year, Japan Trip)",
        "Include 2 photo frame caption prompts per page with warm reflection subtext.",
    ),
    "Journal / Travel Diary": (
        "journal",
        "Style (e.g., Gratitude, Solo Travel, Study Log)",
        "Include 3 thoughtful writing prompts per page.",
    ),
}

product_type = st.selectbox("Choose what to generate", list(PRODUCT_CONFIG.keys()))
layout_key, context_label, layout_rule = PRODUCT_CONFIG[product_type]

theme = st.text_input("Topic / Theme (e.g., Farm Animals, Weekly Reset, Tokyo Trip)")
context_detail = st.text_input(context_label)
num_pages = st.slider("Number of interior pages", 2, 12, 5)

if st.button("Generate PDF Bundle", disabled=not theme.strip()):
    api_key = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=api_key)

    prompt = (
        f"Create a {num_pages}-page printable {product_type} about '{theme}' "
        f"for '{context_detail or 'general use'}'. "
        f"Every page MUST use layout='{layout_key}'. {layout_rule}"
    )

    with st.spinner(f"Building your {product_type}..."):
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=DigitalProduct,
            ),
        )
        product = DigitalProduct.model_validate_json(response.text)

    build_product_pdf(product, "output_A4.pdf", paper="A4")
    build_product_pdf(product, "output_Letter.pdf", paper="LETTER")

    st.success(f"Generated: {product.title}")
    with open("output_A4.pdf", "rb") as f:
        st.download_button("Download A4 (Raket.ph)", f, "output_A4.pdf", mime="application/pdf")
    with open("output_Letter.pdf", "rb") as f:
        st.download_button("Download Letter (Gumroad)", f, "output_Letter.pdf", mime="application/pdf")
