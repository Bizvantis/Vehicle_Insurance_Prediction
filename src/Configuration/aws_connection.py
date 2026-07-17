"""
this is a local storage class which is used to store the model in local storage and not in AWS S3 bucket.
"""

from src.Cloud.local_storage import LocalStorage

class S3Client:
    """
    Replaced AWS S3Client with local storage.
    Kept same class name so nothing else breaks.
    """
    def __init__(self, region_name=None):
        self.storage = LocalStorage()