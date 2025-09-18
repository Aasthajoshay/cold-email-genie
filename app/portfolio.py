import pandas as pd
import chromadb
import uuid


class Portfolio:
    def __init__(self, file_path="app/resource/my_portfolio.xlsx"):
        self.file_path = file_path
        self.data = pd.read_excel(file_path)
        self.chroma_client = chromadb.PersistentClient("vectorstore")
        self.collection = self.chroma_client.get_or_create_collection(
            name="portfolio"
        )

    def load_portfolio(self):
        if not self.collection.count():
            for _, row in self.data.iterrows():
                self.collection.add(
                    documents=row["Techstack"],  # must be a list
                    metadatas=[{"links": row["Links"]}],  # also must be a list
                    ids=[str(uuid.uuid4())],
                )

    def query_links(self, skills):
    # Handle dicts
        if isinstance(skills, dict):
            flattened = []
            for v in skills.values():
                if isinstance(v, list):
                    flattened.extend(v)
                elif isinstance(v, str) and v != "N/A":
                    flattened.append(v)
            skills = flattened

    # Ensure list of strings
        if isinstance(skills, str):
            skills = [skills]

        skills = [str(s) for s in skills]  # force stringify

        result = self.collection.query(query_texts=skills, n_results=2)
        return result.get("metadatas", [])
