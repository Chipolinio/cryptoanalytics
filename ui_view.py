import coordinator as ctrl
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QTextEdit, QPushButton, QLabel, QTableWidget,
                             QTableWidgetItem, QHeaderView, QLineEdit)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Криптоанализатор Виженера")
        self.resize(1100, 750)
        self._current_cleaned = ""

        # СВЕТЛАЯ ТЕМА С ЧЕРНЫМ ТЕКСТОМ
        self.setStyleSheet("""
            QMainWindow { background-color: #FFFFFF; }
            QLabel { color: #000000; font-weight: bold; font-size: 12px; }
            QTextEdit { 
                background-color: #FAFAFA; color: #000000; 
                border: 1px solid #CCCCCC; font-family: 'Consolas', 'Courier New'; font-size: 14px;
            }
            QLineEdit { 
                background-color: #FFFFFF; color: #000000; 
                border: 2px solid #0078D4; padding: 8px; font-weight: bold; font-size: 18px; 
            }
            QPushButton { 
                background-color: #E1E1E1; color: #000000; border: 1px solid #BBBBBB; padding: 10px; 
            }
            QPushButton:hover { background-color: #D0D0D0; }
            QTableWidget { background-color: #FFFFFF; color: #000000; border: 1px solid #CCCCCC; }
            QHeaderView::section { background-color: #F0F0F0; color: #000000; }
        """)

        container = QWidget()
        self.setCentralWidget(container)
        layout = QHBoxLayout(container)

        # Текст
        text_layout = QVBoxLayout()
        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("Вставьте текст здесь...")
        # АВТОМАТИЧЕСКОЕ ФОРМАТИРОВАНИЕ ПРИ ВСТАВКЕ
        self.input_text.textChanged.connect(self.on_text_pasted)

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)

        text_layout.addWidget(QLabel("ИСХОДНЫЙ ТЕКСТ (ЗАШИФРОВАННЫЙ)"))
        text_layout.addWidget(self.input_text)
        text_layout.addWidget(QLabel("РЕЗУЛЬТАТ РАСШИФРОВКИ"))
        text_layout.addWidget(self.output_text)

        # Инструменты
        sidebar = QWidget()
        sidebar.setFixedWidth(320)
        side_layout = QVBoxLayout(sidebar)

        self.btn_auto = QPushButton("Авторасшифровка")
        self.btn_auto.setStyleSheet("background-color: #0078D4; color: white; font-weight: bold;")
        self.btn_auto.clicked.connect(self.on_auto_clicked)

        self.btn_analyze = QPushButton("Анализ длин ключа")
        self.btn_analyze.clicked.connect(self.on_analyze_clicked)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["Длина", "Повторы"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.itemSelectionChanged.connect(self.on_period_selected)

        self.key_field = QLineEdit()
        self.btn_apply = QPushButton("Применить ключ")
        self.btn_apply.clicked.connect(self.on_apply_clicked)

        side_layout.addWidget(self.btn_auto)
        side_layout.addWidget(QLabel("ПОДБОР ПАРАМЕТРОВ"))
        side_layout.addWidget(self.btn_analyze)
        side_layout.addWidget(self.table)
        side_layout.addWidget(QLabel("ТЕКУЩИЙ КЛЮЧ"))
        side_layout.addWidget(self.key_field)
        side_layout.addWidget(self.btn_apply)
        side_layout.addStretch()

        layout.addLayout(text_layout)
        layout.addWidget(sidebar)

    def on_text_pasted(self):
        """Очистка текста от лишних символов (необязательно, но полезно)"""
        # Блокируем сигналы, чтобы не вызвать рекурсию
        self.input_text.blockSignals(True)
        # Если нужно принудительно оставлять только А-Я, можно добавить логику здесь.
        # Но для ЛР лучше оставить как есть, чтобы restore_formatting работал.
        self.input_text.blockSignals(False)

    def on_auto_clicked(self):
        text = self.input_text.toPlainText()
        if not text: return
        res, key = ctrl.auto_crack(text)
        self.output_text.setText(res)
        self.key_field.setText(key)

    def on_analyze_clicked(self):
        text = self.input_text.toPlainText()
        self._current_cleaned, periods = ctrl.get_initial_analysis(text)
        self.table.setRowCount(len(periods))
        for i, (p, w) in enumerate(periods):
            self.table.setItem(i, 0, QTableWidgetItem(str(p)))
            self.table.setItem(i, 1, QTableWidgetItem(str(w)))

    def on_period_selected(self):
        items = self.table.selectedItems()
        if items and self._current_cleaned:
            p = int(items[0].text())
            _, key = ctrl.analyze_period(self._current_cleaned, p)
            self.key_field.setText(key)

    def on_apply_clicked(self):
        res = ctrl.decrypt_with_key(self.input_text.toPlainText(), self.key_field.text())
        self.output_text.setText(res)