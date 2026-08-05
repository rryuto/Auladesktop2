from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import(
    QCheckBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget
)

from app import IMAGEM_LOGIN
from app.usuario import Usuario

LARGURA = 760
ALTURA = 420

class PainelImagem(QLabel):
    def __init__(self, caminho_imagem = IMAGEM_LOGIN, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("Imagem")
        self.setAlignment(Qt.AlignCenter)
        self._carregar(caminho_imagem)
    
    def _carregar(self, caminho) -> None:
        pixmap = QPixmap(str(caminho))
        if pixmap.isNull():
            self.setText(f"Imagem não encontrada\n(caminho.name)")
            return
        self.pixmap(
            pixmap.scaled(
                LARGURA // 2,
                ALTURA,
            )
        )