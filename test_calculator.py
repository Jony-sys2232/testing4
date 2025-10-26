import pytest
from calorie_calculator import CalorieCalculator


class TestCalorieCalculator:
    def test_add_food(self):
        calc = CalorieCalculator()
        food = calc.add_food("Яблоко", 50, 2)
        assert food["total"] == 100

    def test_total_calories(self):
        calc = CalorieCalculator()
        calc.add_food("Яблоко", 50)
        calc.add_food("Банан", 100)
        assert calc.get_total_calories() == 150

    def test_remaining(self):
        calc = CalorieCalculator(500)
        calc.add_food("Яблоко", 100)
        assert calc.get_remaining() == 400

    def test_status_good(self):
        calc = CalorieCalculator(500)
        calc.add_food("Яблоко", 100)
        assert calc.get_status() == "В норме"

    def test_status_bad(self):
        calc = CalorieCalculator(50)
        calc.add_food("Яблоко", 100)
        assert calc.get_status() == "Превышен"

    def test_remove_food(self):
        calc = CalorieCalculator()
        calc.add_food("Яблоко", 50)
        result = calc.remove_food(0)
        assert result == True
        assert calc.get_total_calories() == 0

    def test_clear_all(self):
        calc = CalorieCalculator()
        calc.add_food("Яблоко", 50)
        count = calc.clear_all()
        assert count == 1
        assert calc.get_total_calories() == 0

    def test_empty_name_error(self):
        calc = CalorieCalculator()
        with pytest.raises(ValueError):
            calc.add_food("", 100)

    def test_negative_calories_error(self):
        calc = CalorieCalculator()
        with pytest.raises(ValueError):
            calc.add_food("Яблоко", -50)

    def test_invalid_index_error(self):
        calc = CalorieCalculator()
        calc.add_food("Яблоко", 50)
        with pytest.raises(IndexError):
            calc.remove_food(5)