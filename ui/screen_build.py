from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QTextEdit, QSizePolicy, QMenu, QProgressBar
from PySide6.QtCore import QThread, Signal, QTimer, Qt
from PySide6.QtGui import QCursor
import subprocess, os, shutil
from utils.translations import t


class BuildWorker(QThread):
	log_signal = Signal(str)
	finished_signal = Signal(int)

	def __init__(self, cmd):
		super().__init__()
		self.cmd = cmd

	def run(self):
		process = subprocess.Popen(self.cmd, shell = True, stdout = subprocess.PIPE, stderr = subprocess.STDOUT, text = True)
		for line in process.stdout:
			self.log_signal.emit(line.strip())
		process.wait()
		exit_code = process.returncode
		self.finished_signal.emit(exit_code)

class CustomTextEdit(QTextEdit):
	def __init__(self, parent = None):
		super().__init__(parent)
		self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

	def contextMenuEvent(self, event):
		menu = QMenu()
		menu.addAction(t("copy"), self.copy)
		menu.exec(QCursor.pos())

class BuildScreen(QWidget):
	def __init__(self, manager):
		super().__init__()
		self.manager = manager
		self.long_enabled = False
		self.collecting = QLabel(t("collecting_exe"))
		self.button = QPushButton(t("start_duild"))
		self.button.setFixedWidth(100)
		self.button.clicked.connect(self.run_build)

		self.log_output = CustomTextEdit()
		self.log_output.setReadOnly(True)

		self.timer = QTimer()
		self.timer.timeout.connect(self.update_progress)
		self.progress_value = 0

		self.progress_bar = QProgressBar()
		self.progress_bar.setRange(0, 100)

		layout = QVBoxLayout()
		layout.addWidget(self.collecting)
		layout.addWidget(self.button, alignment = Qt.AlignCenter)
		layout.addWidget(self.log_output)
		layout.addWidget(self.progress_bar)
		self.setLayout(layout)

	def run_build(self):
		self.long_enabled = True
		self.collecting.setText(t("building"))
		self.log_output.clear()
		self.progress_value = 0
		self.progress_bar.setValue(0)
		self.timer.start(500)
		self.button.setEnabled(False)

		icon_path = self.manager.build_data.get('app_icon')
		if icon_path and not os.path.exists(icon_path):
			self.manager.build_data['app_icon'] = None

		app_name = self.manager.build_data['app_name']
		app_options = ' '.join(self.manager.build_data['app_options'])
		app_folder = ' '.join(self.manager.build_data['app_folder'])
		app_icon = self.manager.build_data['app_icon']
		app_entry_point = self.manager.build_data['app_entry_point']

		icon = ""
		if app_icon:
			icon = f'--add-data "{app_icon}";. --icon "{app_icon}"'
		cmd = f"pyinstaller {app_name} {app_options} {app_folder} {icon} {app_entry_point}"
		
		self.worker = BuildWorker(cmd)
		self.worker.log_signal.connect(self.log_output.append)
		self.worker.finished_signal.connect(self.build_finished)
		self.worker.start()

	def update_progress(self):
		if self.progress_value < 95:
			self.progress_value += 1
			self.progress_bar.setValue(self.progress_value)

	def update_texts(self):
		self.collecting.setText(t("collecting_exe"))
		self.button.setText(t("start_duild"))
		if self.long_enabled:
			self.collecting.setText(t("building"))

	def build_finished(self, exit_code):
		self.timer.stop()
		self.progress_bar.setValue(100)
		self.button.setEnabled(True)
		self.long_enabled = False
		if not self.long_enabled:
			self.progress_bar.setValue(0)
			self.update_texts()
		
		self.manager.build_data['build_success'] = (exit_code == 0)
		self.manager.build_data['build_log'] = self.log_output.toPlainText()

		if exit_code == 0 and os.path.exists("dist"):
			os.startfile("dist")
		if os.path.exists("source_files"):
			shutil.rmtree("source_files")

		self.manager.go_to('finish')
		self.manager.screens['finish'].update_texts()