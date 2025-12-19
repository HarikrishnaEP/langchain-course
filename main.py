# import os
# from pathlib import Path
# from dotenv import load_dotenv, dotenv_values

# BASE_DIR = Path(__file__).resolve().parent
# ENV_PATH = BASE_DIR / ".env"

# print("ENV EXISTS:", ENV_PATH.exists())
# print("ENV RAW VALUES:", dotenv_values(ENV_PATH))  # 👈 IMPORTANT

# load_dotenv(dotenv_path=ENV_PATH)

# print("OLLAMA_API_KEY:", os.getenv("OLLAMA_API_KEY"))

from dotenv import load_dotenv

load_dotenv()  # take environment variables from .env.file

def main():
    print("Hello from langchain-course!")

if __name__ == "__main__":
        main()  
