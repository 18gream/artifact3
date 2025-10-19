from pymongo import MongoClient

class AnimalShelter:
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password):
        # Connect to MongoDB locally
        self.client = MongoClient('mongodb://localhost:27017')
        
        # Replace with your actual database and collection names
        self.database = self.client['AAC']
        self.collection = self.database['animals']

    def create(self, data):
        if data is not None:
            result = self.collection.insert_one(data)
            return result
        else:
            raise Exception("Nothing to save: data is empty")

    def read(self, query):
        if query is not None:
            return list(self.collection.find(query))
        else:
            return list(self.collection.find())

    def update(self, query, new_data):
        if query is not None:
            result = self.collection.update_many(query, {"$set": new_data})
            return result
        else:
            raise Exception("Nothing to update: query is empty")

    def delete(self, query):
        if query is not None:
            result = self.collection.delete_many(query)
            return result
        else:
            raise Exception("Nothing to delete: query is empty")
