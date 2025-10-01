from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget, QPushButton
from PySide6.QtCore import Qt
import os
from utils.translations import t


class EntryScreen(QWidget):
	def __init__(self, manager):
		super().__init__()
		self.manager = manager
		
		self.label = QLabel(t("choose_entry"))
		
		self.list_widget = QListWidget()
		self.next_button = QPushButton(t("next"))
		self.next_button.setFixedWidth(80)
		self.next_button.clicked.connect(self.go_next)

		layout = QVBoxLayout()
		layout.addWidget(self.label)
		layout.addWidget(self.list_widget)
		layout.addWidget(self.next_button, alignment = Qt.AlignCenter)
		self.setLayout(layout)

	def load_py_files(self):
		self.list_widget.clear()
		py_files = []
		ico_file = None

		for file in os.listdir("source_files"):
			if file.endswith(".py"):
				py_files.append(file)
			if file.endswith(".ico") and ico_file is None:
				ico_file = file

		if ico_file is not None:
			icon = os.path.join("source_files", ico_file)
			self.manager.build_data['app_icon'] = icon
			ico_file = None

		if len(py_files) == 1:
			self.manager.build_data['app_entry_point'] = os.path.join("source_files", py_files[0])
			self.manager.go_to('options')
			return

		for file in py_files:
			self.list_widget.addItem(file)

	def autoload_data(self):
		self.manager.build_data['app_folder'] = []
		for root, dirs, files in os.walk("source_files"):
			for folder in dirs:
				full_path = os.path.join(root, folder)
				relative_path = os.path.relpath(full_path, "source_files")

				if folder == '__pycache__':
					continue

				if os.path.exists(full_path):
					add_data = f'--add-data "{full_path};{relative_path}"'
					self.manager.build_data['app_folder'].append(add_data)

	def update_texts(self):
		self.next_button.setText(t("next"))
		self.label.setText(t("choose_entry"))

	def go_next(self):
		selected = self.list_widget.currentItem()
		if selected:
			self.manager.build_data['app_entry_point'] = os.path.join("source_files", selected.text())
			self.manager.go_to('options')