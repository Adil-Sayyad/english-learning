from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGODB_URI")

print("DEBUG MONGO_URI:", MONGO_URI)

if not MONGO_URI:
    raise Exception("❌ MONGODB_URI not found in .env")

client = MongoClient(MONGO_URI)
client.admin.command("ping")

db = client["english_learning"]
word_collection = db["word"]

