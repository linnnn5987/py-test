
from google import genai

with open("GEMINI_API_KEY.txt", "r", encoding="utf-8") as f:
    api_key = f.read().strip()

client = genai.Client(api_key=api_key)

print("+---------------------------------------+")
print("+                Gemini AI              +")
print("+              輸入 n 離開對話          +")
print("+             健行資工系林呈穎          +")
print("+---------------------------------------+")

while True:
    user_input = input("用戶：")
    if user_input.strip().lower() == "n":
        print("已結束對話，掰掰！")
        break

    stream = client.models.generate_content_stream(
        model="gemini-3.5-flash", 
        contents=user_input,
    )
    for chunk in stream:
        if chunk.text:
            print(chunk.text, end="", flush=True)
    print()