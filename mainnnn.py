import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os

HISTORY_FILE = "task_history.json"

DEFAULT_TASKS = [
    {"task": "Прочитать статью", "type": "учёба"},
    {"task": "Сделать зарядку", "type": "спорт"},
    {"task": "Написать отчет", "type": "работа"},
    {"task": "Пойти на пробежку", "type": "спорт"},
    {"task": "Выучить новую программу", "type": "учёба"}
]

TASK_TYPES = ["учёба", "спорт", "работа"]


class RandomTaskGeneratorApp:
    def __init__(self, master):
        self.master = master
        master.title("Random Task Generator")
        master.resizable(False, False)

        # Загрузка истории
        self.history = self.load_history()
        # Рабочий список задач (инициализация)
        self.tasks = DEFAULT_TASKS.copy()

        # Интерфейс
        self.build_ui()
        self.update_history_listbox()

    def build_ui(self):
        #Кнопка генерации задачи
        ttk.Button(self.master, text="Сгенерировать задачу", command=self.generate_task) \
            .pack(pady=10)

        # Отображение текущей задачи
        self.current_task_var = tk.StringVar(value="— задача не выбрана —")
        ttk.Label(self.master, textvariable=self.current_task_var, font=("Arial", 13)) \
            .pack(pady=5)

        # Фильтр по типу задачи
        filter_frame = ttk.Frame(self.master)
        filter_frame.pack(pady=5)
        ttk.Label(filter_frame, text="Фильтр по типу:").pack(side=tk.LEFT, padx=2)
        self.filter_var = tk.StringVar(value="Все")
        filter_options = ["Все"] + TASK_TYPES
        self.filter_menu = ttk.OptionMenu(filter_frame, self.filter_var, "Все", *filter_options,
                                          command=self.update_history_listbox)
        self.filter_menu.pack(side=tk.LEFT)

        # История задач
        ttk.Label(self.master, text="История сгенерированных задач:").pack()
        self.history_listbox = tk.Listbox(self.master, width=45, height=8)
        self.history_listbox.pack(pady=5)

        # Форма для добавления новой задачи
        add_frame = ttk.Frame(self.master)
        add_frame.pack(pady=8)
        ttk.Label(add_frame, text="Новая задача:").pack(side=tk.LEFT)
        self.new_task_entry = ttk.Entry(add_frame, width=22)
        self.new_task_entry.pack(side=tk.LEFT, padx=2)
        ttk.Label(add_frame, text="Тип:").pack(side=tk.LEFT)
        self.new_task_type = ttk.Combobox(add_frame, values=TASK_TYPES, width=8, state="readonly")
        self.new_task_type.pack(side=tk.LEFT)
        self.new_task_type.set(TASK_TYPES[0])
        ttk.Button(add_frame, text="Добавить", command=self.add_task) \
            .pack(side=tk.LEFT, padx=3)

    def generate_task(self):
        # Фильтрация по типу (если выбран фильтр)
        filtered_tasks = self.get_filtered_tasks_for_generation()
        if not filtered_tasks:
            messagebox.showwarning("Нет задач", "Нет задач для выбранного фильтра!")
            return
        task = random.choice(filtered_tasks)
        self.current_task_var.set(f"{task['task']} [{task['type']}]")
        self.history.append(task)
        self.save_history()
        self.update_history_listbox()

    def get_filtered_tasks_for_generation(self):
        filter_type = self.filter_var.get()
        if filter_type == "Все":
            return self.tasks
        else:
            return [t for t in self.tasks if t['type'] == filter_type]

    def update_history_listbox(self, *args):
        filter_type = self.filter_var.get()
        self.history_listbox.delete(0, tk.END)
        for item in self.history:
            if filter_type == "Все" or item["type"] == filter_type:
                self.history_listbox.insert(tk.END, f"{item['task']} [{item['type']}]")

    def add_task(self):
        task_text = self.new_task_entry.get().strip()
        task_type = self.new_task_type.get()
        if not task_text:
            messagebox.showerror("Ошибка", "Задача не может быть пустой")
            return
        if task_type not in TASK_TYPES:
            messagebox.showerror("Ошибка", "Неверный тип задачи")
            return

        new_task = {"task": task_text, "type": task_type}
        self.tasks.append(new_task)
        self.new_task_entry.delete(0, tk.END)
        self.new_task_type.set(TASK_TYPES[0])
        messagebox.showinfo("Успех", "Задача успешно добавлена!")

    def load_history(self):
        if os.path.exists(HISTORY_FILE):
            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return []
        return []

    def save_history(self):
        try:
            with open(HISTORY_FILE, "w", encoding="utf-8") as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
        except Exception as exc:
            messagebox.showerror("Ошибка сохранения", f"Не удалось сохранить историю:\n{exc}")


if __name__ == "__main__":
    root = tk.Tk()
    app = RandomTaskGeneratorApp(root)
    root.mainloop()
