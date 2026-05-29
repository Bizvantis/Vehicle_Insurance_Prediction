import sys
from src.Exception import error_in_detailed
# from src.Logger import logging

try:
    value = 2/0
    print(value)

except Exception as e:
    print(error_in_detailed(e,sys))