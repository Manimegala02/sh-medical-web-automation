import os
from dotenv import load_dotenv

def get_config():
    load_dotenv("automation_project/config/config.env")

    # config = {
    #     "base_url": os.getenv("BASE_URL"),
    #     "phone": os.getenv("PHONE"),
    #     "otp": os.getenv("OTP"),
    # }
    config = {
        "base_url_email": os.getenv("BASE_URL_EMAIL"),
        "email": os.getenv("EMAIL"),
        "password": os.getenv("PASSWORD"),
    }

    return config