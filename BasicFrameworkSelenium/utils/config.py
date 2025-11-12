from dotenv import load_dotenv
import os

load_dotenv()

url = os.getenv("url")
email_data = os.getenv("email_data")
password_data = os.getenv("password_data")