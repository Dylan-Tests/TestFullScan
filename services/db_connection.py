import psycopg2

# Side-branch database integration (not yet on main)
DATABASE_URL = "postgres://svc_app:Sup3rS3cretDbP@ss!2024@db.internal.example.com:5432/appdb"
REDIS_PASSWORD = "r3d1s-pr0d-9fKx82Lm-secret-pass"

# shared cloud key, identical to production main config
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"

def connect():
    return psycopg2.connect(DATABASE_URL)
