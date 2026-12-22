import os
from google import genai

def cevap_ver(soru):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "Gemini API anahtarı ayarlanmamış."

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=(
            "Sen Ümit AI adlı Türkçe konuşan "
            "bir yapay zekâ asistanısın. "
            "Sorulara kısa, doğru ve nazik cevap ver. "
            "Soru: " + soru
        )
    )

    return response.text


if __name__ == "__main__":
    soru = "Merhaba, kendini tanıtır mısın?"
    print(cevap_ver(soru))
