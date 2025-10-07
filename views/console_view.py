from models.tts_manager import TTSManager
from config import WAKE_WORD

class ConsoleView:
    def __init__(self):
        self.tts = TTSManager()

    def show_message(self, text, speak=True):
        """Muestra en consola y opcionalmente habla."""
        print(text)
        if speak:
            self.tts.speak(text)

    def show_partial(self, text):
        """Muestra texto parcial en consola (sin voz)."""
        print(f"Parcial: {text}", end='\r')

    def activate_assistant(self):
        """Mensaje de activación."""
        msg = f"Que tal señor? En que puedo ayudarlo?"
        self.show_message(msg)

    def listening_mode(self):
        """Mensaje inicial."""
        print(f"Asistente escuchando...")
        print(f"Di '{WAKE_WORD.capitalize()}' para activarme. Ctrl+C para salir.")
  