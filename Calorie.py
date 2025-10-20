import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

class CalorieCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор калорий")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Создание базы данных
        self.setup_database()
        
        # Создание интерфейса
        self.create_widgets()
        
    def setup_database(self):
        """Создание и подключение к базе данных"""
        self.conn = sqlite3.connect('calorie_tracker.db')
        self.cursor = self.conn.cursor()
        
        # Создание таблицы для истории питания
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS food_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                food_name TEXT NOT NULL,
                calories INTEGER NOT NULL,
                date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()
    
    def create_widgets(self):
        """Создание элементов интерфейса"""
        # Создание вкладок
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Вкладка 1: Расчет нормы калорий
        self.calc_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.calc_frame, text="Калькулятор нормы")
        
        # Вкладка 2: Учет питания
        self.tracker_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.tracker_frame, text="Учет питания")
        
        # Вкладка 3: История
        self.history_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.history_frame, text="История питания")
        
        self.setup_calculator_tab()
        self.setup_tracker_tab()
        self.setup_history_tab()
    
    def setup_calculator_tab(self):
        """Настройка вкладки калькулятора"""
        # Заголовок
        title_label = ttk.Label(self.calc_frame, text="Расчет суточной нормы калорий", 
                               font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)
        
        # Поля ввода
        input_frame = ttk.Frame(self.calc_frame)
        input_frame.pack(pady=10, padx=20, fill='x')
        
        # Пол
        ttk.Label(input_frame, text="Пол:").grid(row=0, column=0, sticky='w', pady=5)
        self.gender_var = tk.StringVar(value="male")
        ttk.Radiobutton(input_frame, text="Мужской", variable=self.gender_var, value="male").grid(row=0, column=1, sticky='w')
        ttk.Radiobutton(input_frame, text="Женский", variable=self.gender_var, value="female").grid(row=0, column=2, sticky='w')
        
        # Возраст
        ttk.Label(input_frame, text="Возраст:").grid(row=1, column=0, sticky='w', pady=5)
        self.age_var = tk.StringVar()
        age_entry = ttk.Entry(input_frame, textvariable=self.age_var, width=10)
        age_entry.grid(row=1, column=1, sticky='w')
        
        # Вес
        ttk.Label(input_frame, text="Вес (кг):").grid(row=2, column=0, sticky='w', pady=5)
        self.weight_var = tk.StringVar()
        weight_entry = ttk.Entry(input_frame, textvariable=self.weight_var, width=10)
        weight_entry.grid(row=2, column=1, sticky='w')
        
        # Рост
        ttk.Label(input_frame, text="Рост (см):").grid(row=3, column=0, sticky='w', pady=5)
        self.height_var = tk.StringVar()
        height_entry = ttk.Entry(input_frame, textvariable=self.height_var, width=10)
        height_entry.grid(row=3, column=1, sticky='w')
        
        # Уровень активности
        ttk.Label(input_frame, text="Уровень активности:").grid(row=4, column=0, sticky='w', pady=5)
        self.activity_var = tk.StringVar(value="1.375")
        
        # Создаем словарь для уровней активности
        self.activity_levels = {
            "Сидячий образ жизни": "1.2",
            "Легкая активность": "1.375", 
            "Умеренная активность": "1.55",
            "Высокая активность": "1.725",
            "Экстремальная активность": "1.9"
        }
        
        activity_combo = ttk.Combobox(input_frame, textvariable=self.activity_var, 
                                     values=list(self.activity_levels.keys()), 
                                     state="readonly", width=25)
        activity_combo.grid(row=4, column=1, columnspan=2, sticky='w', pady=5)
        
        # Кнопка расчета
        ttk.Button(self.calc_frame, text="Рассчитать норму", 
                  command=self.calculate_calories).pack(pady=10)
        
        # Поле для результата
        self.result_text = tk.Text(self.calc_frame, height=8, width=50, state='disabled')
        self.result_text.pack(pady=10, padx=20, fill='both', expand=True)
    
    def setup_tracker_tab(self):
        """Настройка вкладки учета питания"""
        # Заголовок
        title_label = ttk.Label(self.tracker_frame, text="Учет потребления калорий", 
                               font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)
        
        # Форма добавления пищи
        form_frame = ttk.Frame(self.tracker_frame)
        form_frame.pack(pady=10, padx=20, fill='x')
        
        ttk.Label(form_frame, text="Название продукта:").grid(row=0, column=0, sticky='w', pady=5)
        self.food_name_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.food_name_var, width=30).grid(row=0, column=1, sticky='w', pady=5)
        
        ttk.Label(form_frame, text="Калории:").grid(row=1, column=0, sticky='w', pady=5)
        self.food_calories_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.food_calories_var, width=10).grid(row=1, column=1, sticky='w', pady=5)
        
        ttk.Button(form_frame, text="Добавить прием пищи", 
                  command=self.add_food_entry).grid(row=2, column=0, columnspan=2, pady=10)
        
        # Статистика за сегодня
        stats_frame = ttk.LabelFrame(self.tracker_frame, text="Статистика за сегодня")
        stats_frame.pack(pady=10, padx=20, fill='x')
        
        self.stats_text = tk.Text(stats_frame, height=4, width=50, state='disabled')
        self.stats_text.pack(pady=5, padx=5, fill='both')
        
        # Кнопка обновления статистики
        ttk.Button(self.tracker_frame, text="Обновить статистику", 
                  command=self.update_stats).pack(pady=5)
    
    def setup_history_tab(self):
        """Настройка вкладки истории"""
        # Заголовок
        title_label = ttk.Label(self.history_frame, text="История питания", 
                               font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)
        
        # Поле истории
        self.history_text = tk.Text(self.history_frame, height=15, width=70)
        self.history_text.pack(pady=10, padx=20, fill='both', expand=True)
        
        # Кнопки управления историей
        button_frame = ttk.Frame(self.history_frame)
        button_frame.pack(pady=5)
        
        ttk.Button(button_frame, text="Показать историю", 
                  command=self.show_history).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Очистить историю", 
                  command=self.clear_history).pack(side='left', padx=5)
    
    def get_activity_multiplier(self, activity_name):
        """Получение числового множителя активности из названия"""
        return float(self.activity_levels.get(activity_name, "1.375"))
    
    def calculate_calories(self):
        """Расчет суточной нормы калорий"""
        try:
            # Валидация ввода
            if not self.age_var.get() or not self.weight_var.get() or not self.height_var.get():
                messagebox.showerror("Ошибка", "Заполните все поля")
                return
                
            age = int(self.age_var.get())
            weight = float(self.weight_var.get())
            height = float(self.height_var.get())
            activity_multiplier = self.get_activity_multiplier(self.activity_var.get())
            
            if age <= 0 or weight <= 0 or height <= 0:
                messagebox.showerror("Ошибка", "Все значения должны быть положительными числами")
                return
            
            print(f"Данные для расчета: возраст={age}, вес={weight}, рост={height}, активность={activity_multiplier}")
            
            # Расчет базового метаболизма (формула Миффлина-Сан Жеора)
            if self.gender_var.get() == "male":
                bmr = 10 * weight + 6.25 * height - 5 * age + 5
            else:
                bmr = 10 * weight + 6.25 * height - 5 * age - 161
            
            # Учет уровня активности
            daily_calories = bmr * activity_multiplier
            
            # Расчет для разных целей
            weight_loss = daily_calories * 0.85  # -15%
            weight_gain = daily_calories * 1.15  # +15%
            
            # Вывод результата
            result = f"Ваша суточная норма калорий:\n\n"
            result += f"Базовый метаболизм: {bmr:.0f} ккал\n"
            result += f"Поддержание веса: {daily_calories:.0f} ккал\n"
            result += f"Похудение: {weight_loss:.0f} ккал\n"
            result += f"Набор массы: {weight_gain:.0f} ккал\n\n"
            result += f"Рекомендации:\n"
            result += f"- Для похудения: {weight_loss:.0f} ккал/день\n"
            result += f"- Для поддержания: {daily_calories:.0f} ккал/день\n"
            result += f"- Для набора массы: {weight_gain:.0f} ккал/день"
            
            self.result_text.config(state='normal')
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, result)
            self.result_text.config(state='disabled')
            
        except ValueError as e:
            print(f"Ошибка преобразования: {e}")
            messagebox.showerror("Ошибка", "Пожалуйста, введите корректные числовые значения\n(Возраст - целое число, Вес и Рост - числа)")
        except Exception as e:
            print(f"Общая ошибка: {e}")
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")
    
    def add_food_entry(self):
        """Добавление записи о приеме пищи"""
        try:
            food_name = self.food_name_var.get().strip()
            calories = int(self.food_calories_var.get())
            
            if not food_name:
                messagebox.showerror("Ошибка", "Введите название продукта")
                return
            
            if calories <= 0:
                messagebox.showerror("Ошибка", "Калории должны быть положительным числом")
                return
            
            # Добавление в базу данных
            self.cursor.execute(
                "INSERT INTO food_history (food_name, calories) VALUES (?, ?)",
                (food_name, calories)
            )
            self.conn.commit()
            
            # Очистка полей ввода
            self.food_name_var.set("")
            self.food_calories_var.set("")
            
            messagebox.showinfo("Успех", "Запись добавлена успешно!")
            self.update_stats()
            
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректное число калорий")
    
    def update_stats(self):
        """Обновление статистики за сегодня"""
        today = datetime.now().strftime('%Y-%m-%d')
        
        self.cursor.execute(
            "SELECT SUM(calories) FROM food_history WHERE date(date_added) = date('now')"
        )
        total_calories = self.cursor.fetchone()[0] or 0
        
        self.cursor.execute(
            "SELECT COUNT(*) FROM food_history WHERE date(date_added) = date('now')"
        )
        total_entries = self.cursor.fetchone()[0]
        
        stats = f"Дата: {datetime.now().strftime('%d.%m.%Y')}\n"
        stats += f"Всего приемов пищи: {total_entries}\n"
        stats += f"Общее количество калорий: {total_calories}\n"
        
        if total_entries > 0:
            stats += f"Среднее за прием: {total_calories/total_entries:.0f} ккал"
        else:
            stats += f"Среднее за прием: 0 ккал"
        
        self.stats_text.config(state='normal')
        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(1.0, stats)
        self.stats_text.config(state='disabled')
    
    def show_history(self):
        """Показать историю питания"""
        self.cursor.execute(
            "SELECT food_name, calories, date_added FROM food_history ORDER BY date_added DESC LIMIT 50"
        )
        records = self.cursor.fetchall()
        
        self.history_text.delete(1.0, tk.END)
        
        if not records:
            self.history_text.insert(1.0, "История пуста")
            return
        
        for record in records:
            food_name, calories, date_added = record
            # Обрабатываем разные форматы даты
            try:
                if 'T' in date_added:
                    date_obj = datetime.fromisoformat(date_added.replace('T', ' '))
                else:
                    date_obj = datetime.strptime(date_added, '%Y-%m-%d %H:%M:%S')
                date_str = date_obj.strftime('%d.%m.%Y %H:%M')
            except:
                date_str = date_added
                
            self.history_text.insert(tk.END, f"{date_str}: {food_name} - {calories} ккал\n")
    
    def clear_history(self):
        """Очистка истории питания"""
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите очистить всю историю?"):
            self.cursor.execute("DELETE FROM food_history")
            self.conn.commit()
            self.history_text.delete(1.0, tk.END)
            self.history_text.insert(1.0, "История очищена")
            self.update_stats()
    
    def __del__(self):
        """Закрытие соединения с БД при удалении объекта"""
        if hasattr(self, 'conn'):
            self.conn.close()

# Демонстрационная функция для тестирования расчета
def test_calculation():
    """Тестовая функция для проверки расчета калорий"""
    # Тестовые данные
    test_cases = [
        {"age": 30, "weight": 80, "height": 180, "gender": "male", "activity": 1.55},
        {"age": 25, "weight": 60, "height": 165, "gender": "female", "activity": 1.375}
    ]
    
    for i, test in enumerate(test_cases, 1):
        if test["gender"] == "male":
            bmr = 10 * test["weight"] + 6.25 * test["height"] - 5 * test["age"] + 5
        else:
            bmr = 10 * test["weight"] + 6.25 * test["height"] - 5 * test["age"] - 161
        
        daily_calories = bmr * test["activity"]
        print(f"Тест {i}: BMR={bmr:.0f}, Норма={daily_calories:.0f}")

def main():
    root = tk.Tk()
    app = CalorieCalculator(root)
    
    # Запуск тестового расчета (можно закомментировать)
    # test_calculation()
    
    root.mainloop()

if __name__ == "__main__":
    main()