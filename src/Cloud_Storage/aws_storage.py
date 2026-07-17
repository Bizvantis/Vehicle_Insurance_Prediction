from src.Cloud.local_storage import LocalStorage
from src.Exception import MyException
from src.Logger import logging
import sys

class SimpleStorageService:
    """
    Replaced AWS SimpleStorageService with local storage.
    Same class name and method signatures kept intact.
    """

    def __init__(self):
        self.storage = LocalStorage()

    def s3_key_path_available(self, bucket_name: str, s3_key: str) -> bool:
        return self.storage.s3_key_path_available(
            bucket_name=bucket_name,
            s3_key=s3_key
        )

    def upload_file(self, from_filename: str, to_filename: str,
                    bucket_name: str, remove: bool = False) -> None:
        self.storage.upload_file(
            from_filename=from_filename,
            to_filename=to_filename,
            bucket_name=bucket_name,
            remove=remove
        )

    def load_model(self, model_name: str, bucket_name: str,
                   model_dir: str = None) -> object:
        return self.storage.load_model(
            model_name=model_name,
            bucket_name=bucket_name,
            model_dir=model_dir
        )