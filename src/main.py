from openai_client import OpenAIClient
from chat_session import ChatSession

if __name__ == "__main__":
    client = OpenAIClient()
    session = ChatSession(client)
    session.interact()