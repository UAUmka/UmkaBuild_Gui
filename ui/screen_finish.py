from PySide6.QtWidgets import QWidget, QDialog, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt
import os, shutil
from ui.screen_build import CustomTextEdit
from utils.translations import t


class FinishScreen(QWidget):
	def __init__(self, manager):
		super().__init__()
		self.manager = manager
		
		self.label = QLabel()

		self.log_button = QPushButton(t("show_log"))
		self.log_button.setObjectName("optionButton")
		self.log_button.setFixedWidth(100)
		self.log_button.clicked.connect(self.show_log)

		self.restart_button = QPushButton(t("return"))
		self.restart_button.setFixedWidth(180)
		self.restart_button.clicked.connect(self.restart)

		layout = QVBoxLayout()
		layout.addWidget(self.label)
		layout.addWidget(self.log_button, alignment = Qt.AlignCenter)
		layout.addWidget(self.restart_button, alignment = Qt.AlignCenter)
		self.setLayout(layout)

	def show_log(self):
		dialog = QDialog(self)
		dialog.setWindowTitle(t("build_log"))
		dialog.setFixedSize(700, 500)

		text_area = CustomTextEdit()
		text_area.setReadOnly(True)
		text_area.setText(self.manager.build_data.get("build_log", t("log_is_empty")))

		layout = QVBoxLayout()
		layout.addWidget(text_area)
		dialog.setLayout(layout)
		dialog.exec()

	def restart(self):
		self.build_data = {
			"app_name": None,
			"app_folder": [],
			"app_entry_point": [],
			"app_icon": None,
			"app_options": [],
			"build_success": None,
			"build_log": []
		}

		self.clean_provious_build()
		self.manager.go_to('drop')
		self.manager.screens['drop'].reset_label()

	def clean_provious_build(self):
		for floder in ['build', 'dist']:
			if os.path.exists(floder):
				shutil.rmtree(floder)
		for file in os.listdir():
			if file.endswith(".spec"):
				os.remove(file)

	def update_texts(self):
		success = self.manager.build_data.get("build_success", False)
		self.label.setText(t("build_done") if success else t("build_failed"))
		self.log_button.setText(t("show_log"))
		self.restart_button.setText(t("return"))