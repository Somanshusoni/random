import redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)
r.set("l",200)
print(r.get("k"))