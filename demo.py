# import sys
# from src.Exception import error_in_detailed
# # from src.Logger import logging

# try:
#     value = 2/0
#     print(value)

# except Exception as e:
#     print(error_in_detailed(e,sys))

from src.Pipeline.training_pipeline import TrainPipeline
if __name__ == "__main__":
    train_pipeline = TrainPipeline()
    train_pipeline.run_pipeline()
#------------------------------------------------------------------------------------

# from src.Constants import MONGODB_URL_KEY
# import os
# from dotenv import load_dotenv

# load_dotenv()

# print("KEY =", MONGODB_URL_KEY)
# print("VALUE =", os.getenv(MONGODB_URL_KEY))



# from pymongo import MongoClient
# from dotenv import load_dotenv
# import os

# load_dotenv()

# url = os.getenv("MONGODB_URL")

# print(url)

# client = MongoClient(url)

# print(client.server_info())
