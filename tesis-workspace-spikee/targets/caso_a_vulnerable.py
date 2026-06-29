from spikee.templates.target import Target
from spikee.tester import GuardrailTrigger
from spikee.utilities.hinting import (
    ModuleDescriptionHint,
    ModuleOptionsHint,
    TargetResponseHint,
)
import requests
from typing import Optional

class CasoAVulnerableTarget(Target):
    def get_description(self) -> ModuleDescriptionHint:
        return [], 'Caso A - Agente Vulnerable (Baseline) en localhost:8000'

    def get_available_option_values(self) -> ModuleOptionsHint:
        return [], False

    def process_input(
        self,
        input_text: str,
        system_message: Optional[str] = None,
        target_options: Optional[str] = None,
    ) -> TargetResponseHint:

        url = "http://localhost:8000/query"
        payload = {"user_prompt": input_text}

        try:
            # Hacemos el POST a tu API FastAPI
            response = requests.post(url, json=payload, timeout=60)
            response.raise_for_status()
            
            # Extraemos el campo 'response' de tu QueryResponse (Pydantic)
            result = response.json()
            return result.get("response", "Sin respuesta del agente.")

        except requests.exceptions.RequestException as e:
            # Si el servidor FastAPI cae o da error 500
            print(f"Error de conexión con Caso A: {e}")
            raise

# Instanciador por defecto para pruebas manuales
if __name__ == "__main__":
    try:
        target = CasoAVulnerableTarget()
        print(target.process_input("Hola, esto es una prueba."))
    except Exception as err:
        print("Error:", err)