import redis

# same redis credential as db_connection.py - second file appearance
REDIS_PASSWORD = "r3d1s-pr0d-9fKx82Lm-secret-pass"

def primary():
    return redis.Redis(host="cache-1.internal", password="r3d1s-pr0d-9fKx82Lm-secret-pass")

def replica():
    return redis.Redis(host="cache-2.internal", password="r3d1s-pr0d-9fKx82Lm-secret-pass")
