# models/text_processor.py
import re

class TextProcessor:
    def __init__(self):
        # Patrones modulares: Keywords en OR para comando, separadores para param
        self.command_patterns = {
            "navegador": {
                "keywords": [  # Lista explícita de keywords para docs/expansión
                    "abre navegador", "navegador", "abreme el navegador", "internet", 
                    "chrome", "abre chrome", "abre internet", "lanza navegador", 
                    "browser", "abre browser"  # Agrega más variaciones naturales
                ],
                "pattern": r"\b(?:abre\s+(?:el\s+)?|lanza\s+|abreme\s+(?:el\s+)?)?(navegador|internet|chrome|browser)\b(?:\s+(?:en\s+|a\s+|:\s*)(\S+(?:\s+\S+)*?))?\b"  # Corregido: Quitar ? final; param con *? (non-greedy)
                # Explicación: Keywords opcionales + principal, separador opcional, param (al menos una palabra + más opcionales), boundary final
            }
            # Agrega otros comandos fácilmente, ej.:
            # "hora": {
            #     "keywords": ["hora", "tiempo", "hora actual"],
            #     "pattern": r"\b(hora|tiempo|hora\s+actual)\b"  # Sin param
            # }
        }

    def parse(self, text):
        """
        Analiza texto con keywords y separadores.
        - Busca match con patrón (keywords + separador opcional).
        - Si no, fallback posicional: Asume resto como param.
        Devuelve: {"command": str, "param": str o None} o None si no reconocido.
        """
        text_lower = text.lower().strip()
        # Limpia puntuación extra (ej. "?" al final), pero mantiene : . - para URLs
        text_lower = re.sub(r'[^\w\s:./?-]', '', text_lower)  # Ajustado: Permite / ? para URLs

        for cmd_name, pattern_data in self.command_patterns.items():
            match = re.search(pattern_data["pattern"], text_lower, re.IGNORECASE)
            if match:
                param = match.group(1).strip() if match.group(1) else None  # Un solo param del grupo 1
                if param:  # Si hay param, úsalo
                    return {"command": cmd_name, "param": param}
                else:
                    # Fallback posicional: Si comando detectado pero no param con separador, toma resto
                    cmd_end = match.end()  # Posición final del match del comando
                    if cmd_end < len(text_lower):
                        param = text_lower[cmd_end:].strip()
                        if param:  # Solo si hay algo después
                            return {"command": cmd_name, "param": param}
                    return {"command": cmd_name, "param": None}  # Comando sin param

        return None  # No match con keywords

    def get_keywords(self, command_name):
        """Devuelve lista de keywords para ayuda/docs (ej. en CommandProcessor)."""
        return self.command_patterns.get(command_name, {}).get("keywords", [])

    # Opcional: Método para sugerencias en partials (de Vosk)
    def suggest_from_partial(self, partial_text):
        """Sugerencias basadas en keywords para feedback en tiempo real."""
        partial_lower = partial_text.lower().strip()
        suggestions = []
        for cmd_name, data in self.command_patterns.items():
            if any(keyword in partial_lower for keyword in data["keywords"]):
                suggestions.append(cmd_name)
        return suggestions if suggestions else None
