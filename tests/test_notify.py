"""Тест формирования сообщения.
Ключ ниже тестовый: он не соответствует ни одному реальному шлюзу."""
from notify import build_message

TEST_KEY = "STARIS-DEMO-KEY-TEST-0000"


def test_build_message():
    assert build_message("Гомель", "1") == "Станция Гомель: прибытие поезда 1"
