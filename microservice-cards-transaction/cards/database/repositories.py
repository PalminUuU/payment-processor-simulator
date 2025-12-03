from abc import ABC
from typing import Any, Dict, List

from pymongo import ReturnDocument
from pymongo.errors import BulkWriteError

from .databases import db


class MongoRepository(ABC):
    def __init__(self, collection_name):
        self.collection = db[collection_name]
        self.client = db.client

    def aggregate(self, pipeline):
        return self.collection.aggregate(pipeline)

    def get_all(self):
        return list(self.collection.find())

    def get_by_id(self, id):
        return self.collection.find_one({"_id": id})

    def create(self, data):
        return self.collection.insert_one(data).inserted_id

    def update(self, id, data):
        return self.collection.update_one({"_id": id}, {"$set": data})

    def delete(self, id):
        return self.collection.delete_one({"_id": id})

    def find(self, filter):
        return self.collection.find(filter)

    def find_one(self, filter):
        return self.collection.find_one(filter)

    def find_one_and_update(self, filter, document, upsert=False):
        return self.collection.find_one_and_update(
            filter,
            update={"$set": document},
            return_document=ReturnDocument.AFTER,
            upsert=upsert,
        )

    def batch_creation(self, data: List[Dict[str, Any]]):
        return self.collection.insert_many(data)

    def batch_update(self, match, update):
        return self.collection.update_many(match, update)

class CardRepository(MongoRepository):
    def __init__(self):
        super().__init__("cards")

    def find_by_fields(self, filtro: dict):
        return self.collection.find_one(filtro)

class TransactionsRepository(MongoRepository):
    def __init__(self):
        super().__init__("transactions")

    def insert_transaction(self, data: dict):
        return self.collection.insert_one(data)    

