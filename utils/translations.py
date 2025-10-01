from utils.storage import load_the_json, save_build_to_json
LANG = load_the_json().get('language', 'uk')


TEXTS = {
	"uk": {
		"title": "UmkaBuild — душевний білдер Python → EXE",
		"drop_label": "Перетягніть сюди файли та теки вашої програми",
		"file_not_added": "Деякі файли не були додані, або .py не знайдено!",
		"add_options": "Додати Опції",
		"enter_name": "Введіть назву вашої програми:",
		"choose_entry": "Оберіть головний .py файл:",
		"choose_options": "Оберіть опції PyInstaller:",
		"next": "Далі...",
		"copy": "Копіювати",
		"collecting_exe": "Збираємо .exe файл...",
		"start_duild": "Почати білд",
		"building": "🔧 Збірка триває...",
		"build_done": "✅ Збірку завершено!",
		"build_failed": "❌ Збірка завершилась з помилкою!",
		"show_log": "Показати лог",
		"return": "Повернутись на початок",
		"build_log": "Лог збірки",
		"log_is_empty": "Лог порожній",
		"options_title": "Опції",
		"add": "Додати",
		"delete": "Видалити",
		"confirm": "Підтвердження",
		"confirm_delete": "Ви впевнені, що хочете видалити"
	},
	"en": {
		"title": "UmkaBuild — soul builder Python → EXE",
		"drop_label": "Drag your files and folders here",
		"file_not_added": "Some files were not added, or .py was not found!",
		"add_options": "Add Options",
		"enter_name": "Enter your program name:",
		"choose_entry": "Choose main .py file:",
		"choose_options": "Choose PyInstaller options:",
		"next": "Next...",
		"copy": "Copy",
		"collecting_exe": "Collecting the .exe file...",
		"start_duild": "Start build",
		"building": "🔧 Building in progress...",
		"build_done": "✅ Build completed!",
		"build_failed": "❌ Build failed!",
		"show_log": "Show log",
		"return": "Return to top",
		"build_log": "Build log",
		"log_is_empty": "The log is empty",
		"options_title": "Options",
		"add": "Add",
		"delete": "Delete",
		"confirm": "Confirmation",
		"confirm_delete": "Are you sure you want to delete"
	}
}

def t(key):
	return TEXTS[LANG].get(key, key)

def set_language(lang_code):
	global LANG
	if lang_code in TEXTS:
		LANG = lang_code
		data = load_the_json()
		data['language'] = lang_code
		save_build_to_json(data)