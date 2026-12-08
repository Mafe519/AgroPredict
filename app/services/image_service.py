"""
Serviço de acesso à câmera e galeria.
Em desktop usa tkinter para selecionar arquivo.
Em Android, usa plyer para câmera e galeria nativas.
"""
import os
import shutil
import tempfile
import uuid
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


_CORES_CLASSE = {
    "fruit_brownspot": (211, 84, 0),
    "fruit_woodiness": (142, 36, 170),
    "fruit_healthy": (46, 125, 50),
}


def desenhar_deteccoes(origem: str, deteccoes: list, destino_dir: str) -> str:
    """Salva uma cópia da imagem com as caixas detectadas e retorna o caminho da cópia."""
    from PIL import Image, ImageDraw, ImageFont, ImageOps

    destino = Path(destino_dir)
    destino.mkdir(parents=True, exist_ok=True)
    for antigo in destino.glob("deteccao_*.jpg"):
        antigo.unlink(missing_ok=True)

    imagem = ImageOps.exif_transpose(Image.open(origem)).convert("RGB")
    largura, altura = imagem.size
    espessura = max(2, round(max(largura, altura) / 170))
    fonte = ImageFont.load_default(size=max(14, round(max(largura, altura) / 32)))
    desenho = ImageDraw.Draw(imagem)

    for det in sorted(deteccoes, key=lambda d: d["confianca"]):
        if not det.get("bbox"):
            continue
        x0, y0, x1, y1 = det["bbox"]
        cor = _CORES_CLASSE.get(det["classe"], (30, 30, 30))
        desenho.rectangle((x0, y0, x1, y1), outline=cor, width=espessura)
        rotulo = f"{det['nome_comum']} {det['confianca'] * 100:.0f}%"
        tx0, ty0, tx1, ty1 = desenho.textbbox((0, 0), rotulo, font=fonte)
        largura_txt, altura_txt = tx1 - tx0 + 10, ty1 - ty0 + 8
        topo = y0 - altura_txt if y0 >= altura_txt else y0
        esquerda = min(x0, max(0, largura - largura_txt))
        desenho.rectangle((esquerda, topo, esquerda + largura_txt, topo + altura_txt), fill=cor)
        desenho.text((esquerda + 5 - tx0, topo + 4 - ty0), rotulo, fill="white", font=fonte)

    caminho = destino / f"deteccao_{uuid.uuid4().hex}.jpg"
    imagem.save(caminho, quality=92)
    return str(caminho)


def copiar_para_temp(origem: str, destino_dir: str) -> str:
    """Copia a imagem para o diretório interno do app e retorna o novo caminho."""
    destino_dir = Path(destino_dir)
    destino_dir.mkdir(parents=True, exist_ok=True)
    nome = Path(origem).name
    destino = destino_dir / nome
    shutil.copy2(origem, destino)
    return str(destino)
