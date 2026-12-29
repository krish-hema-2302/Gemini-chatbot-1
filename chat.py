from google import genai

client = genai.Client()
chat = client.chats.create(model="gemini-3.5-flash-lite")

while True:
    q = input("You: ")
    if q.lower() == "exit":
        break
    r = chat.send_message(q)
    print("Bot:", r.text)