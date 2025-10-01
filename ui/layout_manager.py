from PySide6.QtWidgets import QStackedWidget
from ui.drop_screen import DropScreen
from ui.screen_name import NameScreen
from ui.screen_entry import EntryScreen
from ui.screen_options import OptionsScreen
from ui.screen_build import BuildScreen
from ui.screen_finish import FinishScreen


class LayoutManager(QStackedWidget):
	def __init__(self):
		super().__init__()
		self.screens = {}
		self.build_data = {
			"app_name": None,
			"app_folder": [],
			"app_entry_point": [],
			"app_icon": None,
			"app_options": []
		}

		self.init_screens()
		self.setCurrentWidget(self.screens['drop'])

	def init_screens(self):
		self.screens['drop'] = DropScreen(self)
		self.screens['name'] = NameScreen(self)
		self.screens['entry'] = EntryScreen(self)
		self.screens['options'] = OptionsScreen(self)
		self.screens['build'] = BuildScreen(self)
		self.screens['finish'] = FinishScreen(self)

		for screen in self.screens.values():
			self.addWidget(screen)

	def go_to(self, name):
		self.setCurrentWidget(self.screens[name])
		if name == 'entry':
			self.screens['entry'].load_py_files()
			self.screens['entry'].autoload_data()