# ai/oracle_thread.py
import json
import urllib.request
from PySide6.QtCore import QThread, Signal


class AIOracleWorker(QThread):
    """Asynchronously communicates with local Ollama engine to generate prompt responses."""
    chunk_received = Signal(str)
    generation_finished = Signal()
    generation_error = Signal(str)

    def __init__(self, prompt: str, model_name: str = "phi3") -> None:
        super().__init__()
        self.prompt = prompt
        self.model_name = model_name
        self.is_running = True

    def run(self) -> None:
        url = "http://localhost:11434/api/generate"
        payload = {
            "model": self.model_name,
            "prompt": self.prompt,
            "system": "You are the central mainframe AI core of TITAN OS. Keep your responses concise, structured, and speak with a confident, slightly futuristic tone.",
            "stream": True
        }

        try:
            data = json.dumps(payload).encode('utf-8')
            req = urllib.request.Request(
                url, data=data,
                headers={'Content-Type': 'application/json'},
                method='POST'
            )

            # Request connection block channel opener
            with urllib.request.urlopen(req) as response:
                for line in response:
                    if not self.is_running:
                        break
                    if line:
                        decoded_line = line.decode('utf-8')
                        response_json = json.loads(decoded_line)
                        text_chunk = response_json.get("response", "")

                        # Stream the text chunk character-by-character back to the UI
                        if text_chunk:
                            self.chunk_received.emit(text_chunk)

            self.generation_finished.emit()

        except Exception as e:
            self.generation_error.emit(f"ORACLE CONNECTION TIMEOUT: Ensure Ollama is running service-side. ({e})")

    def stop(self) -> None:
        self.is_running = False
        self.wait()