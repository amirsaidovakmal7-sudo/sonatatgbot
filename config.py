from dotenv import load_dotenv
import os


load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
GOOGLE_SHEET_KEY = os.getenv('GOOGLE_SHEET_KEY')
GOOGLE_SHEET_LINK = os.getenv('GOOGLE_SHEET_LINK')
DATABASE_CONNECT = os.getenv('DATABASE_CONNECT')

