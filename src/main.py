import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton)

VAT_RATE = 0.20       # НДС 20%
ITEMS_COUNT = 15      # количество единиц инвентаря

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Информационная система учет склада оборудования колледжа")
        self.resize(700, 450)

        container = QWidget()
        layout = QVBoxLayout(container)

        self.lbl_info = QLabel("Статус: Система инициализирована в виртуальном окружении venv")
        self.btn_check = QPushButton("Проверить отладчик (Debugger)")
        self.btn_check.clicked.connect(self.on_btn_click)

        layout.addWidget(self.lbl_info)
        layout.addWidget(self.btn_check)
        self.setCentralWidget(container)

    def on_btn_click(self):
        item_price = 1000
        quan = 15
        amount = quan * item_price
        nds = amount / 100 * 20
        amount_nds = amount + nds

        self.lbl_info.setText(
            f"Сумма за единицу инвентаря: {item_price}\n"
            f"Количество единиц инвентаря: {quan}\n"
            f"Цена за все единицы без НДС: {amount}\n"
            f"Цена за все единицы с НДС: {amount_nds}"
        )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())