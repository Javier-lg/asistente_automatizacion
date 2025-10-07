# test_text_processor.py
from models.text_processor import TextProcessor  # Ajusta la ruta si el archivo está en otro lugar (ej. si estás en models/, usa from text_processor import TextProcessor)

def run_tests():
    """Ejecuta pruebas hardcodeadas para validar el parsing."""
    processor = TextProcessor()
    test_phrases = [
        "abre el navegador: google.com youtube.com",  # Con ":" y múltiples
        "abre navegador en https://github.com",       # Con "en"
        "navegador google.com",                       # Sin separador (posicional)
        "abre chrome: youtube",                       # Variación keyword
        "abre navegador",                             # Solo comando (sin param)
        "lanza browser a facebook.com",               # Con "a" y variación
        "dime la hora",                               # No reconocido (agrega patrón si quieres)
        "navegador google.com?",                      # Con puntuación
        "abre el navegador en la dirección: https://www.example.com"  # Frase larga con separador
    ]
    
    print("=== PRUEBAS HARCODEADAS ===")
    for phrase in test_phrases:
        result = processor.parse(phrase)
        print(f"Input: '{phrase}'")
        print(f"Output: {result}")
        print("-" * 50)
    
    print("\n=== MODO INTERACTIVO ===")
    print("Escribe frases para probar (escribe 'exit' para salir). Ej: 'navegador youtube'")
    while True:
        user_input = input("\nTu frase: ").strip()
        if user_input.lower() == 'exit':
            break
        result = processor.parse(user_input)
        print(f"Output: {result}")
        # Debug extra: Muestra keywords para el comando si se detecta
        if result and result["command"] == "navegador":
            print(f"Keywords disponibles: {processor.get_keywords('navegador')}")

if __name__ == "__main__":
    run_tests()
