from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame, QCheckBox, QScrollArea, QPushButton
from PySide6.QtCore import Qt
from utils.storage import load_the_json
from utils.translations import t


class OptionsScreen(QWidget):
	def __init__(self, manager):
		super().__init__()
		self.manager = manager
		self.checkboxes = []
		self.loads = load_the_json()
		
		self.label = QLabel(t("choose_options"))

		checkbox_container = QFrame()
		self.checkbox_layout = QVBoxLayout()
		checkbox_container.setLayout(self.checkbox_layout)

		scroll = QScrollArea()
		scroll.setWidgetResizable(True)
		scroll.setWidget(checkbox_container)

		self.options()

		self.next_button = QPushButton(t("next"))
		self.next_button.setFixedWidth(80)
		self.next_button.clicked.connect(self.go_next)

		layout = QVBoxLayout()
		layout.addWidget(self.label)
		layout.addWidget(scroll)
		layout.addWidget(self.next_button, alignment = Qt.AlignCenter)
		self.setLayout(layout)

	def refresh_options(self):
		self.checkboxes = []
		self.loads = load_the_json()

		for i in reversed(range(self.checkbox_layout.count())):
			widget = self.checkbox_layout.itemAt(i).widget()
			if widget:
				widget.setParent(None)

		self.options()

	def options(self):
		for option in self.loads.get("options_name", []):
			checkbox = QCheckBox(option)
			self.checkboxes.append(checkbox)
			self.checkbox_layout.addWidget(checkbox)

	def update_texts(self):
		self.label.setText(t("choose_options"))
		self.next_button.setText(t("next"))

	def go_next(self):
		selected = [cb.text() for cb in self.checkboxes if cb.isChecked()]
		self.manager.build_data['app_options'] = selected
		self.manager.go_to('build')