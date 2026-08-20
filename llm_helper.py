from dotenv import load_dotenv
import os 
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
llm=ChatGoogleGenerativeAI(
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    model="gemini-flash-latest",
    temperature=0.6,
)

# if __name__=='__main__':
#     response=llm.invoke("what is samosa")
#     print(response.content)