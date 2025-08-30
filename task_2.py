# Завдання 2. Перевірка паліндрому (двостороння черга)

from collections import deque

def is_palindrome(s: str) -> bool:
    """Перевіряє, чи є рядок паліндромом (ігнорує пробіли та регістр)"""
    # залишаємо тільки букви та цифри, все інше ігноруємо
    s = ''.join(ch.lower() for ch in s if ch.isalnum())
    dq = deque(s)

    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True

# приклади використання
print(is_palindrome("Radar"))                 # True
print(is_palindrome("Hello"))                 # False
print(is_palindrome("A man a plan a canal Panama"))  # True