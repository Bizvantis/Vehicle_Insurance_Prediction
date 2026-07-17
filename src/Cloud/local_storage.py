import os
import sys
import pickle
import shutil
from src.Logger import logging
from src.Exception import MyException
from src.Constants import LOCAL_STORAGE_DIR

class LocalStorage:
    """
    Replaces AWS S3 with local filesystem storage.
    Same interface as SimpleStorageService so rest of code works unchanged.
    """
    
    def __init__(self):
        self.storage_dir = LOCAL_STORAGE_DIR
        os.makedirs(self.storage_dir, exist_ok=True)
        logging.info(f"Local storage initialized at: {self.storage_dir}")

    def s3_key_path_available(self, bucket_name: str, s3_key: str) -> bool:
        """Check if model file exists locally."""
        try:
            full_path = os.path.join(self.storage_dir, bucket_name, s3_key)
            exists = os.path.exists(full_path)
            logging.info(f"Checking model path: {full_path} -> exists: {exists}")
            return exists
        except Exception as e:
            raise MyException(e, sys)

    def upload_file(self, from_filename: str, to_filename: str, 
                    bucket_name: str, remove: bool = False) -> None:
        """Save model file to local storage."""
        try:
            dest_path = os.path.join(self.storage_dir, bucket_name, to_filename)
            os.makedirs(os.path.dirname(dest_path), exist_ok=True)
            shutil.copy2(from_filename, dest_path)
            logging.info(f"Model saved locally: {from_filename} → {dest_path}")
            if remove:
                os.remove(from_filename)
                logging.info(f"Removed local file: {from_filename}")
        except Exception as e:
            raise MyException(e, sys)

    def load_model(self, model_name: str, bucket_name: str, 
                   model_dir: str = None) -> object:
        """Load model from local storage."""
        try:
            model_file = os.path.join(model_dir, model_name) if model_dir else model_name
            full_path = os.path.join(self.storage_dir, bucket_name, model_file)
            logging.info(f"Loading model from: {full_path}")
            with open(full_path, 'rb') as f:
                model = pickle.load(f)
            logging.info("Model loaded successfully from local storage.")
            return model
        except Exception as e:
            raise MyException(e, sys)