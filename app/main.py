import os
import sys
from pathlib import Path

# Garante que o diretório raiz está no path
ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, SlideTransition
from kivy.core.window import Window

from app.data.database.seeds import seed


# Tamanho de janela para testes em desktop (simula tela de celular)
Window.size = (400, 780)


class MaracujaApp(MDApp):
    # URL da API — altere para o IP do servidor em produção
    API_URL = os.environ.get("MARACUJA_API_URL", "http://localhost:8000")

    def build(self):
        self.theme_cls.primary_palette = "Green"
        self.theme_cls.theme_style = "Light"

        # Inicializa o banco de dados
        seed()

        sm = ScreenManager(transition=SlideTransition())
        sm.api_url = self.API_URL
        sm.temp_dir = str(Path(__file__).parent / "data" / "local")

        # Importação tardia para evitar problemas de inicialização do Kivy
        from app.presentation.screens import (
            HomeScreen,
            PreviewScreen,
            ResultScreen,
            ReceituarioScreen,
        )

        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(PreviewScreen(name="preview"))
        sm.add_widget(ResultScreen(name="result"))
        sm.add_widget(ReceituarioScreen(name="receituario"))

        sm.current = "home"
        return sm

    def on_start(self):
        self.title = "AgroPredict — Maracujá"


if __name__ == "__main__":
    MaracujaApp().run()
