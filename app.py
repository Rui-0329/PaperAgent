import streamlit as st
import requests, os
import pandas as pd
from utils import search_papers, summarize_text, build_review_markdown

st.set_page_config(page_title="PaperAgent", layout="wide")
st.title("📚 PaperAgent - AI Literature Review Assistant")

api_key = st.text_input("OpenAI API Key", type="password")
query = st.text_input("Search Topic", value="marine fisheries stock assessment")
num = st.slider("Number of papers", 3, 10, 5)

if st.button("Run Analysis"):
    if not api_key:
        st.warning("Please enter your OpenAI API key.")
        st.stop()
    papers = search_papers(query, limit=num)
    rows = []
    progress = st.progress(0)
    for i,p in enumerate(papers):
        summary = summarize_text(api_key, p["title"], p.get("abstract",""))
        rows.append({
            "title": p["title"],
            "year": p.get("year",""),
            "summary": summary
        })
        progress.progress((i+1)/len(papers))
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True)
    os.makedirs("output", exist_ok=True)
    csv_path = "output/results.csv"
    md_path = "output/Review.md"
    df.to_csv(csv_path,index=False)
    with open(md_path,"w",encoding="utf-8") as f:
        f.write(build_review_markdown(query, rows))
    st.success("Finished! Files saved to output/")
    st.download_button("Download CSV", open(csv_path,"rb"), file_name="results.csv")
    st.download_button("Download Review.md", open(md_path,"rb"), file_name="Review.md")
