import os
import sys
import logging

def error_in_detailed(error:Exception,error_details:sys):

    _, _, exc_tb = error_details.exc_info()

    #get filename
    file_name = exc_tb.tb_frame.f_code.co_filename

    #create a proper format with filename , line number , actual error
    line_number = exc_tb.tb_lineno
    error_msg = f"Occured at file : [{file_name}] at line: [{line_number}] due to: {str(error)}"

    logging.error(error_msg)
    return error_msg

class MyException(Exception):
    """
    Custom exception class for handling errors in the US visa application.
    """
    def __init__(self, error_message: str, error_detail: sys):
        """
        Initializes the USvisaException with a detailed error message.

        :param error_message: A string describing the error.
        :param error_detail: The sys module to access traceback details.
        """
        # Call the base class constructor with the error message
        super().__init__(error_message)

        # Format the detailed error message using the error_message_detail function
        self.error_message = error_in_detailed(error_message, error_detail)

    def __str__(self) -> str:
        """
        Returns the string representation of the error message.
        """
        return self.error_message