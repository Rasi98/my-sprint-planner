from pymongo.mongo_client import MongoClient
import certifi
import os
from dotenv import load_dotenv

load_dotenv()

uri = os.getenv("DB_CONNECTION_STRING")

# Create a new client and connect to the server
client: MongoClient = MongoClient(uri, tlsCAFile=certifi.where())

db = client.sprint
sprint_collection = db["sprint_collection"]
