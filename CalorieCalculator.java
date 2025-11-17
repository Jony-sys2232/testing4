package com.example.calorie;

import java.util.ArrayList;
import java.util.List;

public class CalorieCalculator {
    private int dailyLimit;
    private List<FoodEntry> foodEntries;

    public CalorieCalculator() {
        this(2000);
    }

    public CalorieCalculator(int dailyLimit) {
        if (dailyLimit <= 0) {
            throw new IllegalArgumentException("Дневной лимит должен быть положительным числом");
        }
        this.dailyLimit = dailyLimit;
        this.foodEntries = new ArrayList<>();
    }

    public static class FoodEntry {
        private String name;
        private int calories;
        private int quantity;
        private int total;

        public FoodEntry(String name, int calories, int quantity, int total) {
            this.name = name;
            this.calories = calories;
            this.quantity = quantity;
            this.total = total;
        }

        // Геттеры
        public String getName() { return name; }
        public int getCalories() { return calories; }
        public int getQuantity() { return quantity; }
        public int getTotal() { return total; }
    }

    public FoodEntry addFood(String name, int calories) {
        return addFood(name, calories, 1);
    }

    public FoodEntry addFood(String name, int calories, int quantity) {
        // Валидация входных данных
        if (name == null || name.trim().isEmpty()) {
            throw new IllegalArgumentException("Название не может быть пустым");
        }
        if (calories <= 0) {
            throw new IllegalArgumentException("Калории должны быть положительными");
        }
        if (quantity <= 0) {
            throw new IllegalArgumentException("Количество должно быть положительным");
        }

        // Создание записи о еде
        int total = calories * quantity;
        FoodEntry entry = new FoodEntry(name.trim(), calories, quantity, total);
        foodEntries.add(entry);

        return entry;
    }

    public int getTotalCalories() {
        return foodEntries.stream()
                .mapToInt(FoodEntry::getTotal)
                .sum();
    }

    public int getRemaining() {
        return dailyLimit - getTotalCalories();
    }

    public String getStatus() {
        int remaining = getRemaining();
        return remaining >= 0 ? "В норме" : "Превышен";
    }

    public boolean removeFood(int index) {
        if (index < 0 || index >= foodEntries.size()) {
            throw new IndexOutOfBoundsException("Неверный индекс: " + index);
        }
        foodEntries.remove(index);
        return true;
    }

    public int clearAll() {
        int count = foodEntries.size();
        foodEntries.clear();
        return count;
    }

    public int getDailyLimit() {
        return dailyLimit;
    }

    public List<FoodEntry> getFoodEntries() {
        return new ArrayList<>(foodEntries);
    }

    public int getFoodCount() {
        return foodEntries.size();
    }
}