from django.shortcuts import render
from django.http import JsonResponse
import requests
import os


def chat(request):
    return render(request, "dj_chatbot.html")


def ia(request):
    if request.method != "POST":
        return JsonResponse({"error": "Solo POST permitido"}, status=405)

    mensaje = request.POST.get("message")

    if not mensaje:
        return JsonResponse({"error": "Mensaje vacío"}, status=400)

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return JsonResponse({"error": "GROQ_API_KEY no está definida"}, status=500)

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "llama3-8b-8192",
        "messages": [
            {"role": "user", "content": mensaje}
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()

        respuesta_ia = response.json()["choices"][0]["message"]["content"]

        return JsonResponse({"response": respuesta_ia})

    except requests.exceptions.RequestException as e:
        return JsonResponse({"error": str(e)}, status=500)


    