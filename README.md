# UmkaBuild GUI — душевний білдер Python → EXE

**UmkaBuild** — це теплий, інтуїтивний графічний інструмент для створення `.exe` з Python-проєктів за допомогою PyInstaller. Створений з любов’ю до розробника, з турботою про UX та з українською душею.

---


## ✨ Можливості

- Перетягування проєкту прямо у вікно
- Налаштування опцій білду
- Підтримка іконки програми
- Живий лог процесу збірки
- Повідомлення про помилки та підказки
- Автоматичне очищення build/dist/.spec
- Перемикач мови (EN / УК)


---


## 💡 Філософія

UmkaBuild — це не просто білдер. Це інструмент, який підтримує, надихає і робить процес збірки приємним. Кожен екран — це крок до впевненості.


---


## 🛠 Залежності

- Python 3.10+
- PySide6
- PyInstaller


---


## 📦 Структура проєкту
```bash
UmkaBuild/ 
├── source_files/			# Сюди копіюється ваш .py проєкт 
├── dist/					# Сюди потрапляє .exe 
├── ui/  					# Логіка
├── utils/              # Збереженя, перекладач
├── data/            	# Збережена команда 
├── main.py             # Сам білдер
```

---

## 🚀 Запуск
```bash
python main.py
```

---

## 🚀 Як почати

1. Клонувати репозиторій  
2. Запустити `main.py`  
3. Перетягнути свій проєкт  
4. Налаштувати опції  
5. Натиснути “Зібрати” — і насолоджуватись `.exe`

---

## 🖥️ Як запустити `.exe`

1. Відкрийте термінал (Win + R → `cmd`)
2. Перейдіть до теки з `UmkaBuild.exe`:  
   `cd шлях_до_текі`
3. Запустіть:  
   `./UmkaBuild.exe`

⚠️ Подвійний клік може не працювати — це нормально. UmkaBuild працює в терміналі.

---

## 📸 Скриншоти
| 🇺🇦 Українська | 🇬🇧 English |
|---------------|------------|
| ![uk_1](screenshots/screenshots_uk_1.png) | ![en_1](screenshots/screenshots_en_1.png) |
| ![uk_2](screenshots/screenshots_uk_2.png) | ![en_2](screenshots/screenshots_en_2.png) |
| ![uk_2](screenshots/screenshots_uk_3.png) | ![en_2](screenshots/screenshots_en_3.png) |
| ![uk_2](screenshots/screenshots_uk_4.png) | ![en_2](screenshots/screenshots_en_4.png) |
| ![uk_2](screenshots/screenshots_uk_5.png) | ![en_2](screenshots/screenshots_en_5.png) |
| ![uk_2](screenshots/screenshots_uk_6.png) | ![en_2](screenshots/screenshots_en_6.png) |
| ![uk_2](screenshots/screenshots_uk_7.png) | ![en_2](screenshots/screenshots_en_7.png) |
| ![uk_2](screenshots/screenshots_uk_8.png) | ![en_2](screenshots/screenshots_en_8.png) |
| ![uk_2](screenshots/screenshots_uk_9.png) | ![en_2](screenshots/screenshots_en_9.png) |
| ![uk_2](screenshots/screenshots_uk_10.png) | ![en_2](screenshots/screenshots_en_10.png) |
| ![uk_2](screenshots/screenshots_uk_11.png) | ![en_2](screenshots/screenshots_en_11.png) |
| ...           | ...        |

📜 Ліцензія
MIT License

🌐 Сайт: umua.pp.ua


❤️ Автор
Створено з душею — Андрій
Відкритий код. Відкрите серце.
