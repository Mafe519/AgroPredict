"""
Serviço de acesso à câmera e galeria.
Em desktop usa tkinter para selecionar arquivo.
Em Android, usa plyer para câmera e galeria nativas.
"""
import os
import shutil
import tempfile
from pathlib import Path


def _is_android() -> bool:
    try:
        import android  # noqa: F401
        return True
    except ImportError:
        return False


def escolher_da_galeria(callback) -> None:
    """Abre o seletor de imagens e chama callback(caminho) com o caminho selecionado."""
    if _is_android():
        from plyer import filechooser
        filechooser.open_file(
            on_selection=lambda sel: callback(sel[0] if sel else None),
            filters=["*.jpg", "*.jpeg", "*.png"],
        )
    else:
        # Desktop: usa tkinter
        import threading
        def _pick():
            import tkinter as tk
            from tkinter import filedialog
            root = tk.Tk()
            root.withdraw()
            root.attributes("-topmost", True)
            path = filedialog.askopenfilename(
                title="Selecionar imagem",
                filetypes=[("Imagens", "*.jpg *.jpeg *.png"), ("Todos", "*.*")],
            )
            root.destroy()
            callback(path if path else None)
        threading.Thread(target=_pick, daemon=True).start()


def capturar_camera(callback, save_dir: str) -> None:
    """Abre a câmera e chama callback(caminho) com a foto capturada."""
    if _is_android():
        from plyer import camera
        dest = os.path.join(save_dir, "captura_temp.jpg")
        camera.take_picture(filename=dest, on_complete=lambda p: callback(p))
    else:
        # Desktop: abre janela informando que câmera não é suportada no desktop
        callback(None)


def copiar_para_temp(origem: str, destino_dir: str) -> str:
    """Copia a imagem para o diretório interno do app e retorna o novo caminho."""
    destino_dir = Path(destino_dir)
    destino_dir.mkdir(parents=True, exist_ok=True)
    nome = Path(origem).name
    destino = destino_dir / nome
    shutil.copy2(origem, destino)
    return str(destino)
