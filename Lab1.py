class Calculator:
    """Простой класс калькулятора для демонстрации тестов"""

    def add(self, a, b):
        """Сложение"""
        return a + b

    def subtract(self, a, b):
        """Вычитание"""
        return a - b

    def multiply(self, a, b):
        """Умножение"""
        return a * b

    def divide(self, a, b):
        """Деление"""
        if b == 0:
            raise ValueError("Нельзя делить на ноль!")
        return a / b

    print("hello")



