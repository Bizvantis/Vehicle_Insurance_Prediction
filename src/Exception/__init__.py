import os
import sys
import logging

def error_in_detailed(error:Exception,error_details:sys):

    _, _, exc_tb = error_details.exc_info()

    #get filename
    file_name = exc_tb.tb_frame.f_code.co_filename

    #create a proper format with filename , line number , actual error
    line_number = exc_tb.tb_lineno
    error_msg = f"Occured at file: [{file_name}] at line: [{line_number}] due to: {str(error)}"

    logging.error(error_msg)
    return error_msg

