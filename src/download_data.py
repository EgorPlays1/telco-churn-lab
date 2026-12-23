"""Скачивает датасет варианта в папку notebooks/, рядом с ноутбуками.

Запуск из корня проекта: python src/download_data.py --variant V1
"""
import argparse
import urllib.request

from data import DATA_PATH

# Официальный репозиторий IBM с этим датасетом. Токен Kaggle не нужен.
URLS = {
    "V1": "https://raw.githubusercontent.com/IBM-Labs/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv",
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", default="V1", choices=list(URLS))
    args = parser.parse_args()

    urllib.request.urlretrieve(URLS[args.variant], DATA_PATH)
    print("Готово: notebooks/" + DATA_PATH.name)
