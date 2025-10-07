import time
import sys
from models.voice_recognizer import VoiceRecognizer
from models.command_processor import CommandProcessor
from views.console_view import ConsoleView
from config import WAKE_WORD, COMMAND_TIMEOUT

class AssistantController:
    def __init__(self):
        self.recognizer = VoiceRecognizer()
        self.processor = CommandProcessor()
        self.view = ConsoleView()
        self.active_mode = False
        self.view.listening_mode()

    def detect_wake_word(self, text):
        return WAKE_WORD.lower() in text.lower()

    def run(self):
        """Loop principal del asistente."""
        listening = True
        start_time = time.time() if self.active_mode else None

        try:
            while listening:
                text, is_final = self.recognizer.listen_chunk()

                if is_final:
                    if self.active_mode:
                        response = self.processor.process(text)
                        self.view.show_message(response)
                        self.active_mode = False  # Vuelve a pasivo
                        self.recognizer.reset()
                        start_time = None
                    elif text and self.detect_wake_word(text):
                        # Wake word: Activa
                        self.view.activate_assistant()
                        self.active_mode = True
                        self.recognizer.reset()
                        start_time = time.time()
                    else:
                        self.recognizer.reset()
                else:
                    # Parcial
                    if self.active_mode:
                        self.view.show_partial(text)
                    elif text and self.detect_wake_word(text):
                        self.view.activate_assistant()
                        self.active_mode = True
                        self.recognizer.reset()
                        start_time = time.time()

                # Timeout para modo activo
                if self.active_mode and start_time and (time.time() - start_time > COMMAND_TIMEOUT):
                    self.view.show_message("No entendí. Volviendo a modo escucha", speak=True)
                    self.active_mode = False
                    self.recognizer.reset()

        except KeyboardInterrupt:
            self.view.show_message("Adiós", speak=True)
            listening = False
        finally:
            self.recognizer.close()
  