"""Учебная программа: формирует уведомление дежурному по станции.
Настройки читаются из config.ini, ключ шлюза и параметры базы - из окружения.
Сетевых вызовов нет: сообщение выводится на экран."""
import configparser
import os


def load_config(path="config.ini"):
    config = configparser.ConfigParser()
    config.read(path, encoding="utf-8")
    return config


def build_message(station, train):
    return "Станция %s: прибытие поезда %s" % (station, train)


if __name__ == "__main__":
    cfg = load_config()
    print("Шлюз:", cfg["gateway"]["url"])
    print("Ключ задан:", bool(os.environ.get("STARIS_API_KEY")))
    print("База:", os.environ.get("DB_HOST", "не задана"))
    print(build_message("Гомель-Пассажирский", "№ 645Б"))
