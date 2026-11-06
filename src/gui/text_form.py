import re
import sys
import unicodedata

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QLabel, QLineEdit, QTextEdit, QPushButton,
                             QMessageBox)
from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator


class TextAppWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛПЗ №2: Текстовые компоненты ИС (Вариант 1)")
        self.resize(750, 500)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)

        # 1. Заголовок
        lbl_title = QLabel("Регистрация карточки учета информационной системы")
        lbl_title.setStyleSheet("font-size: 16px; font-weight: bold; color: #1e3a8a; margin-bottom: 10px;")
        main_layout.addWidget(lbl_title)

        # 2. Инвентарный номер сервера (QLineEdit + валидатор)
        main_layout.addWidget(QLabel("Инвентарный номер сервера (Формат: SRV-1234):"))
        self.txt_code = QLineEdit()
        self.txt_code.setPlaceholderText("Введите инвентарный номер...")
        regex = QRegularExpression(r"^SRV-[0-9]{4}$")
        self.txt_code.setValidator(QRegularExpressionValidator(regex, self.txt_code))
        main_layout.addWidget(self.txt_code)

        # 3. Пароль
        main_layout.addWidget(QLabel("Пароль доступа:"))
        self.txt_pass = QLineEdit()
        self.txt_pass.setEchoMode(QLineEdit.EchoMode.Password)
        self.txt_pass.setPlaceholderText("Введите надежный пароль...")
        main_layout.addWidget(self.txt_pass)

        # 4. Описание (QTextEdit)
        main_layout.addWidget(QLabel("Служебное примечание / Описание инцидента:"))
        self.txt_notes = QTextEdit()
        self.txt_notes.setPlaceholderText("Введите подробный текст примечания...")
        self.txt_notes.textChanged.connect(self.update_stats)
        main_layout.addWidget(self.txt_notes)

        # 5. Статистика текста
        self.lbl_stats = QLabel()
        self.lbl_stats.setStyleSheet("color: #475569; font-style: italic;")
        main_layout.addWidget(self.lbl_stats)
        self.update_stats()

        # 6. Кнопки
        btn_layout = QHBoxLayout()
        self.btn_process = QPushButton("Сохранить и обработать")
        self.btn_clear = QPushButton("Очистить поля")

        self.btn_process.setStyleSheet("background-color: #2563eb; color: white; padding: 6px; font-weight: bold;")
        self.btn_clear.setStyleSheet("background-color: #e2e8f0; color: #1e293b; padding: 6px;")

        self.btn_process.clicked.connect(self.on_process)
        self.btn_clear.clicked.connect(self.on_clear)

        btn_layout.addWidget(self.btn_process)
        btn_layout.addWidget(self.btn_clear)
        main_layout.addLayout(btn_layout)

    @staticmethod
    def count_sentences(text):
        """Предложение заканчивается на . ! ? или …; пустые фрагменты не считаются."""
        parts = re.split(r"[.!?…]+", text)
        return sum(1 for p in parts if p.strip())

    @staticmethod
    def count_punctuation(text):
        """Знаки препинания: символы Unicode-категории P* (. , ! ? : ; - « » … и т.д.)."""
        return sum(1 for ch in text if unicodedata.category(ch).startswith("P"))

    def update_stats(self):
        text = self.txt_notes.toPlainText()
        char_count = len(text)
        word_count = len(text.split())
        line_count = len(text.splitlines())
        sentence_count = self.count_sentences(text)
        punct_count = self.count_punctuation(text)
        self.lbl_stats.setText(
            f"Символов: {char_count} | Слов: {word_count} | Строк: {line_count} | "
            f"Предложений: {sentence_count} | Знаков препинания: {punct_count}"
        )

    def on_process(self):
        code = self.txt_code.text().strip()
        password = self.txt_pass.text()
        notes = self.txt_notes.toPlainText().strip()

        if not self.txt_code.hasAcceptableInput():
            QMessageBox.warning(self, "Ошибка валидации",
                                "Инвентарный номер не соответствует формату 'SRV-1234'!")
            self.txt_code.setFocus()
            return

        if len(password) < 8:
            QMessageBox.warning(self, "Ошибка валидации",
                                "Пароль должен содержать не менее 8 символов!")
            self.txt_pass.setFocus()
            return

        if not notes:
            QMessageBox.warning(self, "Ошибка валидации", "Заполните служебное примечание!")
            self.txt_notes.setFocus()
            return

        QMessageBox.information(self, "Успех", f"Карточка {code} успешно принята к обработке!")

    def on_clear(self):
        self.txt_code.clear()
        self.txt_pass.clear()
        self.txt_notes.clear()
        self.update_stats()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = TextAppWindow()
    win.show()
    sys.exit(app.exec())