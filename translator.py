import os
from dotenv import load_dotenv

load_dotenv()  # Looks for .env in the current directory by default

from langchain.chat_models import init_chat_model

model = init_chat_model("gemini-2.5-flash", model_provider="google_genai")

from langchain_core.messages import HumanMessage, SystemMessage

def translate(text: str, source_lang: str, target_lang: str) -> str:
    message = [
	    SystemMessage(f"Translate the following from  {source_lang} into {target_lang}"),
	    HumanMessage(f"{text}"),
	]

    resp = model.invoke(message)
    return resp.content


if __name__ == "__main__":
	translation = translate('hi', 'English', 'Italian')
	print(translation)

