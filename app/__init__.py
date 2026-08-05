from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
IMAGEM_LOGIN = BASE_DIR / "login.jpg"
IMAGEM_PERFIL = BASE_DIR / "image.png"

__all__ = ["BASE_DIR", "IAMGEM_LOGIN", "IMAGEM_PERFIL"]


