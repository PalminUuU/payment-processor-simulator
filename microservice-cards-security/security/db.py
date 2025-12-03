from typing import Optional
from django.conf import settings
from package_gs_couchbase_orm.couchbaseRepositoryService import CouchBaseOrm


class CouchbaseService:
    user_name = settings.COUCHBASE_USERNAME
    password = settings.COUCHBASE_PASSWORD
    endpoint = settings.COUCHBASE_ENDPOINT
    bucket = settings.COUCHBASE_BUCKET
    scope = settings.COUCHBASE_SCOPE

    @classmethod
    def couchbase_collection(cls, collection: str) -> Optional[CouchBaseOrm]:
        try:
            connection = CouchBaseOrm(
                user_name=CouchbaseService.user_name,
                password=CouchbaseService.password,
                endpoint=CouchbaseService.endpoint,
                bucket=CouchbaseService.bucket,
                scope=CouchbaseService.scope,
                collection=collection,
            )
            return connection
        except Exception as e:
            if settings.DEBUG:
                pass
            raise e
