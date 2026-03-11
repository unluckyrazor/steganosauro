from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QFileDialog, QStackedWidget, QFrame
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
import sys

from encode_jpg import encode_dct
from decode_jpg import decode_dct

SLATE = "#6b7280"
ROSE  = "#e8918a"
CREAM = "#f5e6c8"

STYLE = f"""
    QMainWindow, QWidget {{
        background-color: {SLATE};
    }}
    QLabel {{
        color: {SLATE};
        font-family: 'Comic Sans MS';
        font-size: 11px;
    }}
    QLineEdit {{
        background-color: {CREAM};
        color: {SLATE};
        font-family: 'Comic Sans MS';
        font-size: 11px;
        border: none;
        padding: 6px 10px;
        border-radius: 6px;
    }}
    QPushButton#browseBtn {{
        background-color: {CREAM};
        color: {ROSE};
        font-size: 14px;
        border: none;
        border-radius: 6px;
        padding: 4px 8px;
    }}
    QPushButton#browseBtn:hover {{
        background-color: {ROSE};
        color: {CREAM};
    }}
    QPushButton#navBtn {{
        background-color: {SLATE};
        color: {CREAM};
        font-family: 'Comic Sans MS';
        font-size: 12px;
        font-weight: bold;
        border: none;
        border-radius: 20px;
        padding: 8px 20px;
    }}
    QPushButton#navBtn:hover {{
        background-color: {ROSE};
    }}
    QPushButton#actionBtn {{
        background-color: {ROSE};
        color: {CREAM};
        font-family: 'Comic Sans MS';
        font-size: 12px;
        font-weight: bold;
        border: none;
        border-radius: 20px;
        padding: 12px 30px;
    }}
    QPushButton#actionBtn:hover {{
        background-color: {SLATE};
    }}
"""

class FieldWidget(QWidget):
    def __init__(self, label_text, browse_cmd, save=False, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setStyleSheet(f"background-color: {CREAM}; border-radius: 8px;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        lbl = QLabel(label_text)
        lbl.setStyleSheet(f"color: {SLATE}; background: transparent;")
        layout.addWidget(lbl)

        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(4)

        self.entry = QLineEdit()
        row.addWidget(self.entry)

        btn = QPushButton("●")
        btn.setObjectName("browseBtn")
        btn.setFixedWidth(32)
        btn.clicked.connect(browse_cmd)
        row.addWidget(btn)

        layout.addLayout(row)

    def get(self):
        return self.entry.text()

    def set(self, value):
        self.entry.setText(value)


class TabFrame(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setStyleSheet(f"background-color: {CREAM}; border-radius: 0px;")
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(40, 20, 40, 20)
        self.layout.setSpacing(10)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Steganosauro")
        self.setFixedSize(520, 620)
        self.setStyleSheet(STYLE)

        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # header
        header = QWidget()
        header.setStyleSheet(f"background-color: {SLATE};")
        header_layout = QVBoxLayout(header)
        header_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.setContentsMargins(0, 30, 0, 10)

        title = QLabel("STEGANOSAURO")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"color: {ROSE}; font-family: 'Comic Sans MS'; font-size: 18px; font-weight: bold; background: transparent;")
        header_layout.addWidget(title)

        divider = QFrame()
        divider.setFixedSize(200, 4)
        divider.setStyleSheet(f"background-color: {ROSE};")
        header_layout.addWidget(divider, alignment=Qt.AlignmentFlag.AlignCenter)
        root.addWidget(header)

        # nav
        nav = QWidget()
        nav.setStyleSheet(f"background-color: {SLATE};")
        nav_layout = QHBoxLayout(nav)
        nav_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        nav_layout.setContentsMargins(0, 10, 0, 10)

        self.btn_enc = QPushButton("ENCODE")
        self.btn_enc.setObjectName("navBtn")
        self.btn_enc.clicked.connect(self.show_encode)

        self.btn_dec = QPushButton("DECODE")
        self.btn_dec.setObjectName("navBtn")
        self.btn_dec.clicked.connect(self.show_decode)

        nav_layout.addWidget(self.btn_enc)
        nav_layout.addWidget(self.btn_dec)
        root.addWidget(nav)

        # stacked frames
        self.stack = QStackedWidget()
        root.addWidget(self.stack)

        self.build_encode_tab()
        self.build_decode_tab()

        self.show_encode()

    def build_encode_tab(self):
        tab = TabFrame()

        self.field_cover  = FieldWidget("Cover Image",  self.browse_cover)
        self.field_secret = FieldWidget("Secret File",  self.browse_secret)
        self.field_output = FieldWidget("Output Path",  self.browse_output, save=True)

        tab.layout.addWidget(self.field_cover)
        tab.layout.addWidget(self.field_secret)
        tab.layout.addWidget(self.field_output)
        tab.layout.addSpacing(10)

        self.encode_status = QLabel("")
        self.encode_status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.encode_status.setStyleSheet(f"color: {ROSE}; font-family: 'Comic Sans MS'; font-weight: bold; background: transparent;")
        tab.layout.addWidget(self.encode_status)

        self.encode_btn = QPushButton("START ENCODING")
        self.encode_btn.setObjectName("actionBtn")
        self.encode_btn.clicked.connect(self.run_encode)
        tab.layout.addWidget(self.encode_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        tab.layout.addStretch()

        self.stack.addWidget(tab)

    def build_decode_tab(self):
        tab = TabFrame()

        self.field_stego = FieldWidget("Stego Image", self.browse_stego)
        tab.layout.addWidget(self.field_stego)

        # output name (no browse button)
        out_container = QWidget()
        out_container.setStyleSheet(f"background-color: {CREAM};")
        out_layout = QVBoxLayout(out_container)
        out_layout.setContentsMargins(0, 0, 0, 0)
        out_layout.setSpacing(4)

        out_lbl = QLabel("Output Name")
        out_lbl.setStyleSheet(f"color: {SLATE}; background: transparent;")
        out_layout.addWidget(out_lbl)

        self.field_out = QLineEdit()
        out_layout.addWidget(self.field_out)

        hint = QLabel("extension is added automatically")
        hint.setStyleSheet(f"color: {ROSE}; font-size: 8px; background: transparent;")
        out_layout.addWidget(hint)

        tab.layout.addWidget(out_container)
        tab.layout.addSpacing(10)

        self.decode_status = QLabel("")
        self.decode_status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.decode_status.setStyleSheet(f"color: {ROSE}; font-family: 'Comic Sans MS'; font-weight: bold; background: transparent;")
        tab.layout.addWidget(self.decode_status)

        self.decode_btn = QPushButton("START DECODING")
        self.decode_btn.setObjectName("actionBtn")
        self.decode_btn.clicked.connect(self.run_decode)
        tab.layout.addWidget(self.decode_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        tab.layout.addStretch()

        self.stack.addWidget(tab)

    def show_encode(self):
        self.stack.setCurrentIndex(0)
        self.btn_enc.setStyleSheet(f"background-color: {ROSE}; color: {CREAM}; font-family: 'Comic Sans MS'; font-size: 12px; font-weight: bold; border: none; border-radius: 20px; padding: 8px 20px;")
        self.btn_dec.setStyleSheet(f"background-color: {SLATE}; color: {CREAM}; font-family: 'Comic Sans MS'; font-size: 12px; font-weight: bold; border: none; border-radius: 20px; padding: 8px 20px;")

    def show_decode(self):
        self.stack.setCurrentIndex(1)
        self.btn_dec.setStyleSheet(f"background-color: {ROSE}; color: {CREAM}; font-family: 'Comic Sans MS'; font-size: 12px; font-weight: bold; border: none; border-radius: 20px; padding: 8px 20px;")
        self.btn_enc.setStyleSheet(f"background-color: {SLATE}; color: {CREAM}; font-family: 'Comic Sans MS'; font-size: 12px; font-weight: bold; border: none; border-radius: 20px; padding: 8px 20px;")

    def browse_cover(self):
        path, _ = QFileDialog.getOpenFileName(filter="Images (*.png *.jpg)")
        if path: self.field_cover.set(path)

    def browse_secret(self):
        path, _ = QFileDialog.getOpenFileName(filter="All files (*.*)")
        if path: self.field_secret.set(path)

    def browse_output(self):
        path, _ = QFileDialog.getSaveFileName(filter="JPEG (*.jpg)")
        if path: self.field_output.set(path)

    def browse_stego(self):
        path, _ = QFileDialog.getOpenFileName(filter="Images (*.png *.jpg)")
        if path: self.field_stego.set(path)

    def run_encode(self):
        if not self.field_cover.get() or not self.field_secret.get() or not self.field_output.get():
            self.encode_status.setStyleSheet(f"color: {ROSE}; font-family: 'Comic Sans MS'; font-weight: bold; background: transparent;")
            self.encode_status.setText("Fill all fields")
            return

        self.encode_btn.setText("ENCODING...")
        self.encode_status.setText("")
        QApplication.processEvents()  # equivalent of window.update()

        try:
            success, message = encode_dct(self.field_cover.get(),
                                          self.field_output.get(),
                                          self.field_secret.get())
        except Exception as e:
            self.encode_btn.setText("START ENCODING")
            self.encode_status.setText(f"Unexpected error: {e}")
            return

        self.encode_btn.setText("START ENCODING")
        color = "#6dbf7e" if success else ROSE
        self.encode_status.setStyleSheet(f"color: {color}; font-family: 'Comic Sans MS'; font-weight: bold; background: transparent;")
        self.encode_status.setText(message)

    def run_decode(self):
        if not self.field_stego.get() or not self.field_out.text():
            self.decode_status.setText("Fill all fields")
            return

        self.decode_btn.setText("DECODING...")
        self.decode_status.setText("")
        QApplication.processEvents()

        try:
            success, message = decode_dct(self.field_stego.get(),
                                          self.field_out.text())
        except Exception as e:
            self.decode_btn.setText("START DECODING")
            self.decode_status.setText(f"Unexpected error: {e}")
            return

        self.decode_btn.setText("START DECODING")
        color = "#6dbf7e" if success else ROSE
        self.decode_status.setStyleSheet(f"color: {color}; font-family: 'Comic Sans MS'; font-weight: bold; background: transparent;")
        self.decode_status.setText(message)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())