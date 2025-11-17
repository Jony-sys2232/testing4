package com.example.calorie;

import org.testng.Assert;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Test;
import org.testng.annotations.DataProvider;

public class CalorieCalculatorTest {
    private CalorieCalculator calculator;

    @BeforeMethod
    public void setUp() {
        calculator = new CalorieCalculator();
    }

    // 1. Тест добавления продукта
    @Test(groups = {"basic", "addition"})
    public void testAddFood() {
        // ARRANGE
        String foodName = "Яблоко";
        int calories = 50;
        int quantity = 2;
        int expectedTotal = 100;

        // ACT
        CalorieCalculator.FoodEntry food = calculator.addFood(foodName, calories, quantity);

        // ASSERT
        Assert.assertEquals(food.getName(), foodName, "Название продукта должно совпадать");
        Assert.assertEquals(food.getCalories(), calories, "Калории должны совпадать");
        Assert.assertEquals(food.getQuantity(), quantity, "Количество должно совпадать");
        Assert.assertEquals(food.getTotal(), expectedTotal, "Общие калории должны быть рассчитаны правильно");
    }

    // 2. Тест общего количества калорий
    @Test(groups = {"basic", "calculation"})
    public void testTotalCalories() {
        // ARRANGE
        calculator.addFood("Яблоко", 50);
        calculator.addFood("Банан", 100);
        int expectedTotal = 150;

        // ACT
        int actualTotal = calculator.getTotalCalories();

        // ASSERT
        Assert.assertEquals(actualTotal, expectedTotal, "Общее количество калорий должно быть 150");
    }

    // 3. Тест оставшихся калорий
    @Test(groups = {"basic", "calculation"})
    public void testRemaining() {
        // ARRANGE
        CalorieCalculator customCalculator = new CalorieCalculator(500);
        customCalculator.addFood("Яблоко", 100);
        int expectedRemaining = 400;

        // ACT
        int actualRemaining = customCalculator.getRemaining();

        // ASSERT
        Assert.assertEquals(actualRemaining, expectedRemaining, "Оставшиеся калории должны быть 400");
    }

    // 4. Тест статуса "В норме"
    @Test(groups = {"status", "validation"})
    public void testStatusGood() {
        // ARRANGE
        CalorieCalculator customCalculator = new CalorieCalculator(500);
        customCalculator.addFood("Яблоко", 100);
        String expectedStatus = "В норме";

        // ACT
        String actualStatus = customCalculator.getStatus();

        // ASSERT
        Assert.assertEquals(actualStatus, expectedStatus, "Статус должен быть 'В норме'");
    }

    // 5. Тест статуса "Превышен"
    @Test(groups = {"status", "validation"})
    public void testStatusBad() {
        // ARRANGE
        CalorieCalculator customCalculator = new CalorieCalculator(50);
        customCalculator.addFood("Яблоко", 100);
        String expectedStatus = "Превышен";

        // ACT
        String actualStatus = customCalculator.getStatus();

        // ASSERT
        Assert.assertEquals(actualStatus, expectedStatus, "Статус должен быть 'Превышен'");
    }

    // 6. Тест удаления продукта
    @Test(groups = {"modification"})
    public void testRemoveFood() {
        // ARRANGE
        calculator.addFood("Яблоко", 50);
        Assert.assertEquals(calculator.getTotalCalories(), 50, "Перед удалением должно быть 50 калорий");

        // ACT
        boolean result = calculator.removeFood(0);

        // ASSERT
        Assert.assertTrue(result, "Удаление должно вернуть true");
        Assert.assertEquals(calculator.getTotalCalories(), 0, "После удаления должно быть 0 калорий");
    }

    // 7. Тест очистки всех записей
    @Test(groups = {"modification"})
    public void testClearAll() {
        // ARRANGE
        calculator.addFood("Яблоко", 50);
        calculator.addFood("Банан", 100);
        Assert.assertEquals(calculator.getTotalCalories(), 150, "Перед очисткой должно быть 150 калорий");

        // ACT
        int count = calculator.clearAll();

        // ASSERT
        Assert.assertEquals(count, 2, "Должно быть очищено 2 записи");
        Assert.assertEquals(calculator.getTotalCalories(), 0, "После очистки должно быть 0 калорий");
    }

    // 8. Тест исключения - пустое название
    @Test(groups = {"exceptions"}, expectedExceptions = IllegalArgumentException.class)
    public void testEmptyNameError() {
        // ACT & ASSERT
        calculator.addFood("", 100);
    }

    // 9. Тест исключения - отрицательные калории
    @Test(groups = {"exceptions"}, expectedExceptions = IllegalArgumentException.class)
    public void testNegativeCaloriesError() {
        // ACT & ASSERT
        calculator.addFood("Яблоко", -50);
    }

    // 10. Тест исключения - неверный индекс
    @Test(groups = {"exceptions"}, expectedExceptions = IndexOutOfBoundsException.class)
    public void testInvalidIndexError() {
        // ARRANGE
        calculator.addFood("Яблоко", 50);

        // ACT & ASSERT
        calculator.removeFood(5);
    }

    // 11. DataProvider для параметризованного теста
    @DataProvider(name = "foodTestData")
    public Object[][] foodTestData() {
        return new Object[][] {
                {"Яблоко", 50, 1, 50},
                {"Банан", 100, 2, 200},
                {"Хлеб", 80, 3, 240},
                {"Йогурт", 120, 1, 120}
        };
    }

    // 12. Параметризованный тест с использованием DataProvider
    @Test(groups = {"data-driven"}, dataProvider = "foodTestData")
    public void testAddFoodWithDataProvider(String name, int calories, int quantity, int expectedTotal) {
        // ACT
        CalorieCalculator.FoodEntry food = calculator.addFood(name, calories, quantity);

        // ASSERT
        Assert.assertEquals(food.getTotal(), expectedTotal,
                String.format("Общие калории для %s должны быть %d", name, expectedTotal));
    }

    // 13. Тест конструктора с лимитом
    @Test(groups = {"initialization"})
    public void testConstructorWithLimit() {
        // ARRANGE
        int dailyLimit = 1500;

        // ACT
        CalorieCalculator customCalculator = new CalorieCalculator(dailyLimit);

        // ASSERT
        Assert.assertEquals(customCalculator.getDailyLimit(), dailyLimit, "Лимит должен быть установлен правильно");
    }

    // 14. Тест исключения в конструкторе
    @Test(groups = {"exceptions"}, expectedExceptions = IllegalArgumentException.class)
    public void testConstructorWithInvalidLimit() {
        // ACT & ASSERT
        new CalorieCalculator(0);
    }
}