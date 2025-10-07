
import pyaudio
import json
from vosk import Model, KaldiRecognizer
import os
from config import MODEL_PATH, SAMPLE_RATE, CHUNK_SIZE, VOSK_LOG_LEVEL

os.environ['VOSK_LOG_LEVEL'] = VOSK_LOG_LEVEL

class VoiceRecognizer:
    def __init__(self):
        self.model = self._load_model()
        self.recognizer = KaldiRecognizer(self.model, SAMPLE_RATE)
        self.recognizer.SetWords(True)
        self.p = pyaudio.PyAudio()
        self.stream = self._setup_stream()

    def _load_model(self):
        try:
            return Model(MODEL_PATH)
        except Exception as e:
            raise ValueError(f"Error cargando modelo: {e}")

    def _setup_stream(self):
        stream = self.p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=SAMPLE_RATE,
            input=True,
            frames_per_buffer=CHUNK_SIZE
        )
        stream.start_stream()
        return stream

    def listen_chunk(self):
        """Escucha un chunk de audio y procesa."""
        data = self.stream.read(CHUNK_SIZE, exception_on_overflow=False)
        if self.recognizer.AcceptWaveform(data):
            result = json.loads(self.recognizer.Result())
            return result.get("text", "").lower().strip(), True  # Texto, es_final=True
        else:
            partial = json.loads(self.recognizer.PartialResult())
            return partial.get("partial", "").lower(), False  # Parcial

    def reset(self):
        """Limpia buffer del recognizer."""
        self.recognizer.Reset()

    def close(self):
        self.stream.stop_stream()
        self.stream.close()
        self.p.terminate()
