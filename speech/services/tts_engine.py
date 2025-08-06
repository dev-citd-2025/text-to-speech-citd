import os
from TTS.api import TTS

tts = TTS(model_name="tts_models/en/vctk/vits", progress_bar=False, gpu=False)
default_output = "media/output.wav"

def synthesize_text(text: str, output_path: str = default_output, speaker: str = None) -> str:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    tts.tts_to_file(text=text, speaker=speaker, file_path=output_path)
    return output_path
