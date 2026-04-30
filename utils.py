import requests

def search_papers(query, limit=5):
    url="https://api.semanticscholar.org/graph/v1/paper/search"
    params={
        "query":query,
        "limit":limit,
        "fields":"title,abstract,year"
    }
    r=requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    return r.json().get("data",[])

def summarize_text(api_key, title, abstract):
    if not abstract:
        return "No abstract available."
    url="https://api.openai.com/v1/chat/completions"
    headers={"Authorization":f"Bearer {api_key}","Content-Type":"application/json"}
    payload={
        "model":"gpt-4o-mini",
        "messages":[
            {"role":"system","content":"Summarize academic papers clearly."},
            {"role":"user","content":f"Title:{title}\nAbstract:{abstract}\nReturn 3 bullet points: objective, method, conclusion."}
        ],
        "temperature":0.2
    }
    r=requests.post(url, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]

def build_review_markdown(query, rows):
    text=f"# Literature Review: {query}\n\n"
    for i,row in enumerate(rows,1):
        text += f"## {i}. {row['title']}\n\n{row['summary']}\n\n"
    return text
