import time
import subprocess
import platform
from config import WAKE_WORD, COMMAND_TIMEOUT

class CommandProcessor:
    def __init__(self):
        self.commands = {
            "hora": self._get_time,
            "tiempo": self._get_time,
            "abre terminal": self._open_terminal,
            "terminal": self._open_terminal,
            "duerme": self._sleep_mode,
            "pausa": self._sleep_mode,
            "navegador": self._open_browser,
        }
    
    def _open_browser(self):
        os_name = platform.system()
        if os_name == "Windows":
            bat_path = "scripts/open_browser.bat"
            try:
                subprocess.run([bat_path], shell=True, check=True, cwd=".")
            except FileNotFoundError:
                return "Error: No se encontro el script de open_browser.bat. Verifica la ruta"
            except subprocess.CalledProcessError:
                return "Error al ejecutar el script del navegador."

    def process(self, text):
        """Procesa texto y devuelve respuesta (o None si no reconocido)."""
        text_lower = text.lower().strip()
        for cmd, func in self.commands.items():
            if cmd in text_lower:
                return func()
        return "Comando no reconocido. Prueba 'hora actual' o 'abre terminal'"

    def _get_time(self):
        return f"La hora actual es {time.strftime('%H:%M:%S')}"

    def _open_terminal(self):
        # Detecta OS para compatibilidad
        import platform
        if platform.system() == "Windows":
            subprocess.run(["cmd"])
        else:  # Linux
            subprocess.run(["gnome-terminal"] if "gnome" in subprocess.run(["echo $XDG_CURRENT_DESKTOP"], shell=True, capture_output=True).stdout.decode() else ["xterm"])
        return "Abriendo terminal"

    def _sleep_mode(self):
        return "Modo sueño activado. Di mi nombre para reactivar"
