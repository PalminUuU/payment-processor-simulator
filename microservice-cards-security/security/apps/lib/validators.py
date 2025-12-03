from bson import ObjectId

def is_valid_object_id( object_id: str ):
    try:
        object_id = ObjectId(object_id)
        return True
    except Exception:
        return False