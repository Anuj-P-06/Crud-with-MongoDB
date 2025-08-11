from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

# !!! ENTER YOUR MONGODB URI HERE !!!
uri = "mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority&appName=ClusterFastAPI"

# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))

db = client.todo_db
collection = db["todo_data"]
