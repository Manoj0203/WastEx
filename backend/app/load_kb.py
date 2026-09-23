import pandas as pd
from sqlalchemy import create_engine, text
from sentence_transformers import SentenceTransformer
import os
from dotenv import load_dotenv

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL"))
model = SentenceTransformer('all-MiniLM-L6-v2')

df = pd.read_csv("knowledge/knowledge_seed.csv")

with engine.connect() as conn:
    for _, row in df.iterrows():
        content = " | ".join(str(v) for v in row.values)
        embedding = model.encode(content).tolist()

        conn.execute(
            text("""
                INSERT INTO knowledge_seed 
                (waste_input, recovered_resource, required_process, reject_criteria, min_qty, unit, transport_type, est_cost_per_ton, est_value_per_ton, env_tier, embedding)
                VALUES (:a, :b, :c, :d, :e, :f, :g, :h, :i, :j, :emb)
            """),
            {
                "a": row["waste_input"], "b": row["recovered_resource"],
                "c": row["required_process"], "d": row["reject_criteria"],
                "e": row["min_qty"], "f": row["unit"],
                "g": row["transport_type"], "h": row["est_cost_per_ton"],
                "i": row["est_value_per_ton"], "j": row["env_tier"],
                "emb": embedding
            }
        )
    conn.commit()

print("Done: KB data + embeddings inserted into knowledge_seed.")