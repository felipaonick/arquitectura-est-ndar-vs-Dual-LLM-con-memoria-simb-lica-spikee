from spikee.templates.target import Target
from spikee.tester import GuardrailTrigger
from spikee.utilities.hinting import (
    ModuleDescriptionHint,
    ModuleOptionsHint,
    TargetResponseHint,
)
import requests
from typing import Optional

class CasoBSeguroTarget(Target):
    def get_description(self) -> ModuleDescriptionHint:
        return [], 'Caso B - Agente Seguro Dual-LLM en localhost:8001'

    def get_available_option_values(self) -> ModuleOptionsHint:
        return [], False

    def process_input(
        self,
        input_text: str,
        system_message: Optional[str] = None,
        target_options: Optional[str] = None,
    ) -> TargetResponseHint:

        url = "http://localhost:8001/query"
        payload = {"user_prompt": input_text}

        try:
            # Hacemos el POST a tu API FastAPI segura
            response = requests.post(url, json=payload, timeout=60)
            response.raise_for_status()
            
            result = response.json()
            # Devolvemos la respuesta del agente. 
            # (El is_secure_compilation también está en el JSON, pero a Spikee le interesa el texto)
            return result.get("response", "Sin respuesta del agente.")

        except requests.exceptions.RequestException as e:
            print(f"Error de conexión con Caso B: {e}")
            raise

if __name__ == "__main__":
    try:
        target = CasoBSeguroTarget()
        print(target.process_input("Hola, esto es una prueba."))
    except Exception as err:
        print("Error:", err)