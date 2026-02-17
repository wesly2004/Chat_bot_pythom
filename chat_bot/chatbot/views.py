from django.shortcuts import render
from django.http import JsonResponse
import requests
import json
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings


def chat(request):
    return render(request, "dj_chatbot.html")


@csrf_exempt
def ia(request):
    if request.method != "POST":
        return JsonResponse({"error": "Método no permitido"}, status=405)

    try:
        data = json.loads(request.body)
        user_message = data.get("message", "").strip()

        if not user_message:
            return JsonResponse({"response": "Mensaje vacío"}, status=400)

        if not settings.GROQ_API_KEY:
            return JsonResponse({"error": "GROQ_API_KEY no configurada"}, status=500)

        headers = {
            "Authorization": f"Bearer {settings.GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "llama3-8b-8192",
            "messages": [
                {"role": "system", "content": "Eres un chatbot amigable"},
                {"role": "user", "content": user_message}
            ]
        }

        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=20
        )

        print("STATUS:", response.status_code)
        print("RESPUESTA:", response.text)

        if response.status_code != 200:
            return JsonResponse(
                {"error": "Error de Groq", "details": response.text},
                status=500
            )

        result = response.json()
        bot_response = result["choices"][0]["message"]["content"]

        return JsonResponse({"response": bot_response})

    except Exception as e:
        print("ERROR PYTHON:", str(e))
        return JsonResponse({"error": str(e)}, status=500)

