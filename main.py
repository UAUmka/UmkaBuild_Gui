import os, shutil, sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QCoreApplication
from PySide6.QtGui import QIcon
from ui.layout_manager import LayoutManager
from utils.storage import resource_path, load_styles, patch_svg_urls
from utils.translations import t


class UmkaBuild(QMainWindow):
	def __init__(self):
		super().__init__()
		self.setWindowTitle(t("title"))
		self.setFixedSize(500, 200)
		self.setWindowIcon(QIcon(resource_path("assets/icons/icon.png")))
		self.themes()
		self.main()

	def themes(self):
		qss = load_styles('assets/styles/style.qss')
		style = patch_svg_urls(qss)
		self.setStyleSheet(style)

	def main(self):
		self.layout_manager = LayoutManager()
		self.setCentralWidget(self.layout_manager)

def safe_rm_dirs(path):
	try:
		shutil.rmtree(path)
	except PermissionError as e:
		print(f"⚠️ Не вдалося видалити {path}: {e}")
	except Exception as e:
		print(f"⚠️ Помилка при видаленні {path}: {e}")

def clean_to_exit():
	for floder in ['build', 'dist', 'source_files']:
		if os.path.exists(floder):
			safe_rm_dirs(floder)
	for file in os.listdir():
		if file.endswith(".spec"):
			os.remove(file)
	print("🧹 Очистка завершена при виході")
		

if __name__ == "__main__":
	app = QApplication(sys.argv)
	QCoreApplication.instance().aboutToQuit.connect(clean_to_exit)
	window = UmkaBuild()
	window.show()
	sys.exit(app.exec())