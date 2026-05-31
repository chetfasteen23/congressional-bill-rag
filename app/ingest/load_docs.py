from langchain_community.document_loaders import TextLoader
import os
import requests
from langchain_core.documents import Document
from dotenv import load_dotenv
load_dotenv()

def load_documents():
    docs = []
    folder = "data/raw"

    api_key = os.getenv("CONGRESS_API_KEY")

    url = f"https://api.congress.gov/v3/summaries?limit=10&api_key={api_key}"
    response = requests.get(url)

    info = response.json()

    summaries = info["summaries"]

    for bill in summaries:
        action_date = bill.get("actionDate", "")
        action_description = bill.get("actionDesc", "")
        current_chamber = bill.get("currentChamber", "")
        metadata = {
            "action_date": action_date,
            "action_description": action_description,
            "current_chamber": current_chamber
        }
        
        title = bill["bill"]["title"]
        summary = bill.get("text", "")
        content = f"{title}\n\n{summary}"

        doc = Document(
            page_content=content,
            metadata=metadata
        )

        docs.append(doc)




    return docs