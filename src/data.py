"""Загрузка данных, разбиение и предобработка. Этот код общий для всех трёх ноутбуков."""
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Корень проекта - это папка над src/. Путь к данным не зависит от того, откуда запущен код.
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "notebooks" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"


def load():
    """Читает датасет и возвращает очищенную таблицу."""
    df = pd.read_csv(DATA_PATH)

    # Номер клиента уникален, закономерностей в нём нет.
    df = df.drop(columns="customerID")

    # У новых клиентов (tenure = 0) в TotalCharges стоит пробел: им ещё ничего не начислили.
    # Поэтому ставим 0. Это постоянное значение, по данным оно не считается, так что утечки нет.
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"].replace(" ", "0"))

    # SeniorCitizen записан как 0/1, но это категория. Приводим к виду остальных признаков.
    df["SeniorCitizen"] = df["SeniorCitizen"].map({0: "No", 1: "Yes"})

    # Цель: 1 - клиент ушёл, 0 - остался.
    df["Churn"] = df["Churn"].map({"No": 0, "Yes": 1})
    return df


def split(df):
    """Делит данные на train и test 80/20 с сохранением долей классов."""
    X = df.drop(columns="Churn")
    y = df["Churn"]
    return train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)


def preprocessor(X, scale=True):
    """Предобработка для Pipeline. Здесь она только описана, обучается вместе с моделью на train.

    scale=True  - числовые признаки стандартизируются (нужно логистической регрессии)
    scale=False - числовые признаки остаются в месяцах и долларах (удобно для дерева)
    """
    num_cols = X.select_dtypes("number").columns.tolist()
    cat_cols = X.select_dtypes(exclude="number").columns.tolist()

    prep = ColumnTransformer(
        [
            ("num", StandardScaler() if scale else "passthrough", num_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat_cols),
        ],
        verbose_feature_names_out=False,  # имена вида Contract_Two year, без приставок num__ и cat__
    )
    return prep.set_output(transform="pandas")  # на выходе таблица с именами признаков
