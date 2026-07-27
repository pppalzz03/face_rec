from app.db import get_connection

def register_user_face(name, email, embedding, image_path=None):
    """
    Inserts a user and their 128-dim face vector.
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            # 1. Insert User
            cur.execute(
                "INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id;",
                (name, email)
            )
            user_id = cur.fetchone()[0]

            # 2. Insert Embedding
            cur.execute(
                "INSERT INTO face_embeddings (user_id, embedding, image_path) VALUES (%s, %s, %s);",
                (user_id, embedding, image_path)
            )
            return user_id

def search_face(embedding, threshold=0.4, limit=1):
    """
    Searches for the closest face using Cosine Distance (<=> operator).
    """
    sql = """
        SELECT 
            u.id AS user_id,
            u.name,
            u.email,
            f.image_path,
            (f.embedding <=> %s) AS distance
        FROM face_embeddings f
        JOIN users u ON f.user_id = u.id
        WHERE (f.embedding <=> %s) < %s
        ORDER BY distance ASC
        LIMIT %s;
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (embedding, embedding, threshold, limit))
            results = cur.fetchall()
            
            output = []
            for row in results:
                output.append({
                    "user_id": row[0],
                    "name": row[1],
                    "email": row[2],
                    "image_path": row[3],
                    "distance": float(row[4])
                })
            return output
