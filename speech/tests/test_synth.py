import io
from django.urls import reverse
import torchaudio

def test_synthesize(client):
    resp = client.post(reverse("synthesize"), {"text": "Test tiếng Việt"})
    assert resp.status_code == 200
    assert resp["Content-Type"] == "audio/wav"
    assert int(resp["X-TTS-Latency-ms"]) < 3000

    data = io.BytesIO(resp.content)
    info = torchaudio.info(data)
    assert info.sample_rate == 22_050
    assert info.num_channels == 1
