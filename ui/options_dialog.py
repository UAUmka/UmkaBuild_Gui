from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QFrame, QListView, QCheckBox, QLineEdit, QPushButton, QMessageBox
from PySide6.QtCore import QStringListModel
from utils.storage import load_the_json, save_build_to_json
from utils.translations import t


class OptionsDialog(QDialog):
	def __init__(self, parent = None):
		super().__init__(parent)
		self.setWindowTitle(t("options_title"))
		self.setFixedSize(500, 400)

		self.loads = load_the_json()
		self.model = QStringListModel()
		self.model.setStringList(self.loads.get('options_name', []))

		self.run()

	def wiew_options(self):
		self.list_wiew = QListView(self)
		self.list_wiew.setModel(self.model)
		return self.list_wiew

	def new_options(self):
		layout = QHBoxLayout()
		self.name = QLineEdit()
		save_button = QPushButton(t("add"))
		delete_buttons = QPushButton(t("delete"))
		delete_buttons.setObjectName("deleteButton")
		save_button.clicked.connect(self.save_option)
		delete_buttons.clicked.connect(self.delete_option)
		layout.addWidget(self.name)
		layout.addWidget(save_button)
		layout.addWidget(delete_buttons)

		option_widget = QFrame(self)
		option_widget.setLayout(layout)
		return option_widget

	def save_option(self):
		option_name = self.name.text()
		if option_name:
			self.loads['options_name'].append(option_name)
			save_build_to_json(self.loads)
			self.name.clear()
			self.update_options_wiew()

	def delete_option(self):
		selected_indexes = self.list_wiew.selectedIndexes()
		if selected_indexes:
			selected_index = selected_indexes[0].row()
			option_to_delete = self.model.data(selected_indexes[0])

			reply = QMessageBox.question(self, t("confirm"), f'{t("confirm_delete")} "{option_to_delete}"?', QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
			if reply == QMessageBox.Yes:
				del self.loads['options_name'][selected_index]
				save_build_to_json(self.loads)
				self.update_options_wiew()

	def update_options_wiew(self):
		self.model.setStringList(self.loads.get('options_name', []))

	def run(self):
		layout = QVBoxLayout()
		layout.addWidget(self.new_options())
		layout.addWidget(self.wiew_options())
		self.setLayout(layout)