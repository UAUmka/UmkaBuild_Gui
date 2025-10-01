from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton
from PySide6.QtCore import Qt
from utils.translations import t


class NameScreen(QWidget):
	def __init__(self, manager):
		super().__init__()
		self.manager = manager
		
		self.label = QLabel(t("enter_name"))

		self.name_input = QLineEdit()
		self.next_button = QPushButton(t("next"))
		self.next_button.setFixedWidth(80)
		self.next_button.clicked.connect(self.go_next)

		layout = QVBoxLayout()
		layout.addWidget(self.label)
		layout.addWidget(self.name_input)
		layout.addWidget(self.next_button, alignment = Qt.AlignCenter)
		layout.setAlignment(Qt.AlignTop)
		self.setLayout(layout)

	def update_texts(self):
		self.next_button.setText(t("next"))
		self.label.setText(t("enter_name"))

	def go_next(self):
		name = self.name_input.text().strip()
		app_name = f'--name "{name}"'
		if name:
			self.manager.build_data['app_name'] = app_name
			self.name_input.clear()
			self.manager.go_to('entry')