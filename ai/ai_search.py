from sqlalchemy.orm import Session
from sentence_transformers import SentenceTransformer
from app.models import KnowledgeSeed
# Load the model once to avoid reloading it on every request
model = SentenceTransformer('all-MiniLM-L6-v2')
def semantic_search_seller_waste(waste_type: str, db: Session, limit: int = 5, max_distance: float = 1.15):
    # Generate the embedding for the seller's waste type
    embedding = model.encode(waste_type).tolist()
    
    # Query the knowledge_seed table ordered by L2 distance to the embedding
    distance_col = KnowledgeSeed.embedding.l2_distance(embedding)
    results = db.query(KnowledgeSeed).filter(
        distance_col < max_distance
    ).order_by(
        distance_col
    ).limit(limit).all()
    
    return results
