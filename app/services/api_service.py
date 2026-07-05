"""Cliente HTTP para comunicação com o backend FastAPI."""
import httpx
from typing import Optional


class APIService:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url.rstrip("/")

    def health_check(self) -> bool:
        try:
            r = httpx.get(f"{self.base_url}/health", timeout=5.0)
            return r.status_code == 200
        except Exception:
            return False

    def predict(self, image_path: str) -> dict:
        with open(image_path, "rb") as f:
            data = f.read()
        filename = image_path.split("\\")[-1].split("/")[-1]
        ext = filename.lower().rsplit(".", 1)[-1]
        mime = "image/jpeg" if ext in ("jpg", "jpeg") else "image/png"

        with httpx.Client(timeout=60.0) as client:
            response = client.post(
                f"{self.base_url}/predict/",
                files={"file": (filename, data, mime)},
            )
            response.raise_for_status()
            return response.json()
