from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt
import os, shutil
from ui.options_dialog import OptionsDialog
from utils.storage import save_build_to_json, load_the_json
from utils.translations import set_language, t


ALLOWED_EXTENSIONS = {".py", ".ico", ".png", ".jpg", ".jpeg", ".svg", ".ttf", ".otf", ".qss"}

class DropScreen(QWidget):
	def __init__(self, manager):
		super().__init__()
		self.manager = manager
		self.loads = load_the_json()
		self.setAcceptDrops(True)

		self.add_options = QPushButton(t("add_options"), self)
		self.add_options.setObjectName("optionButton")
		self.add_options.clicked.connect(self.open_options)

		lang_button = QPushButton("EN / УК")
		lang_button.setObjectName("optionButton")
		lang_button.setFixedWidth(80)
		lang_button.clicked.connect(self.toggle_language)

		self.label = QLabel(t("drop_label"))
		self.label.setObjectName("dropLabel")
		self.label.setAlignment(Qt.AlignCenter)
		self.label.style().unpolish(self.label)
		self.label.style().polish(self.label)
		self.label.update()

		layout = QVBoxLayout()
		layout_option = QHBoxLayout()

		layout_option.addWidget(self.add_options)
		layout_option.addWidget(lang_button)
		layout.addLayout(layout_option)
		layout.addWidget(self.label)

		self.setLayout(layout)

		self.clean_provious_build()

	def dragEnterEvent(self, event):
		if event.mimeData().hasUrls():
			event.acceptProposedAction()

	def dropEvent(self, event):
		self.is_source_emty()
		source_dir = "source_files"
		invalid_files = []

		for url in event.mimeData().urls():
			path = url.toLocalFile()

			if os.path.isfile(path):
				ext = os.path.splitext(path)[1].lower()
				if ext in ALLOWED_EXTENSIONS:
					shutil.copy2(path, source_dir)
				else:
					invalid_files.append(path)
			elif os.path.isdir(path):
				dest = os.path.join(source_dir, os.path.basename(path))
				if os.path.exists(dest):
					shutil.rmtree(dest)
				shutil.copytree(path, dest)

		if not self.file_errors(source_dir, invalid_files):
			self.label.setText(t("file_not_added"))
			self.label.setObjectName("dropLabelErrors")
			self.label.style().unpolish(self.label)
			self.label.style().polish(self.label)
			self.label.update()
			return
		self.manager.go_to('name')

	def open_options(self):
		option_dialog = OptionsDialog(self)
		option_dialog.exec()
		self.manager.screens['options'].refresh_options()

	def safe_rm_dirs(self, path):
		try:
			shutil.rmtree(path)
		except PermissionError as e:
			print(f"⚠️ Не вдалося видалити {path}: {e}")
		except Exception as e:
			print(f"⚠️ Помилка при видаленні {path}: {e}")

	def clean_provious_build(self):
		for floder in ['build', 'dist', 'source_files']:
			if os.path.exists(floder):
				self.safe_rm_dirs(floder)
		for file in os.listdir():
			if file.endswith(".spec"):
				os.remove(file)

	def is_source_emty(self):
		if not os.path.exists("source_files"):
			os.makedirs("source_files")
			return True

	def toggle_language(self):
		from utils.translations import LANG
		new_lang = "en" if LANG == "uk" else "uk"
		set_language(new_lang)
		self.manager.screens['drop'].update_texts()
		self.manager.screens['name'].update_texts()
		self.manager.screens['entry'].update_texts()
		self.manager.screens['options'].update_texts()
		self.manager.screens['build'].update_texts()
		self.manager.screens['finish'].update_texts()

	def update_texts(self):
		self.add_options.setText(t("add_options"))
		self.label.setText(t("drop_label"))

	def reset_label(self):
		self.label.setText(t("drop_label"))
		self.label.setObjectName("dropLabel")
		self.label.style().unpolish(self.label)
		self.label.style().polish(self.label)
		self.label.update()

	def file_errors(self, path, err_file):
		for _, _, files in os.walk(path):
			for file in files:
				if file.endswith(".py") or err_file:
					return True
		return False
		err_file = []