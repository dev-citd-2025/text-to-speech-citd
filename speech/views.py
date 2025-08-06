import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .services.tts_engine import synthesize_text

@csrf_exempt
def synthesize(request):
    if request.method == "POST":
        data = json.loads(request.body)
        text = data.get("text", "")
        speaker = data.get("speaker", None)
        audio_path = synthesize_text(text, speaker=speaker)
        return JsonResponse({"audio_url": f"/{audio_path}"})
