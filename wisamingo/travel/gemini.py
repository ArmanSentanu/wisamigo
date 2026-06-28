from google import genai

client = genai.Client(
    api_key="AQ.Ab8RN6KwdX2iQeR1PTOCGYXVeyhKNTT4XXRsqFVHplynFVS8bQ"
)
while True:

    pesan = input("Kamu: ")

    if pesan.lower() == "exit":
        break

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=pesan
    )

    print("AI:", response.text)