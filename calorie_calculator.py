class CalorieCalculator:
    def __init__(self, daily_limit=2000):
        self.daily_limit = daily_limit
        self.food_entries = []

    def add_food(self, name, calories, quantity=1):
        if not name or name.strip() == "":
            raise ValueError("Название не может быть пустым")
        if calories <= 0:
            raise ValueError("Калории должны быть положительными")
        if quantity <= 0:
            raise ValueError("Количество должно быть положительным")

        total = calories * quantity
        entry = {"name": name, "calories": calories, "quantity": quantity, "total": total}
        self.food_entries.append(entry)
        return entry

    def get_total_calories(self):
        return sum(item["total"] for item in self.food_entries)

    def get_remaining(self):
        return self.daily_limit - self.get_total_calories()

    def get_status(self):
        return "В норме" if self.get_remaining() >= 0 else "Превышен"

    def remove_food(self, index):
        if index < 0 or index >= len(self.food_entries):
            raise IndexError("Неверный индекс")
        self.food_entries.pop(index)
        return True

    def clear_all(self):
        count = len(self.food_entries)
        self.food_entries.clear()
        return count






