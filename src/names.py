"""Короткие русские имена признаков для графиков. На данные и модели они не влияют."""

RU_COLS = {
    "tenure": "Срок, мес.",
    "MonthlyCharges": "Платёж в месяц",
    "TotalCharges": "Всего заплачено",
    "gender": "Пол",
    "SeniorCitizen": "Пенсионер",
    "Partner": "Есть партнёр",
    "Dependents": "Есть иждивенцы",
    "PhoneService": "Телефон",
    "MultipleLines": "Несколько линий",
    "InternetService": "Интернет",
    "OnlineSecurity": "Онлайн-защита",
    "OnlineBackup": "Резервные копии",
    "DeviceProtection": "Защита устройств",
    "TechSupport": "Техподдержка",
    "StreamingTV": "Стриминг ТВ",
    "StreamingMovies": "Стриминг кино",
    "Contract": "Договор",
    "PaperlessBilling": "Электронный счёт",
    "PaymentMethod": "Оплата",
}

RU_VALUES = {
    "No": "нет",
    "Yes": "да",
    "Female": "женский",
    "Male": "мужской",
    "No phone service": "нет телефона",
    "No internet service": "нет интернета",
    "DSL": "DSL",
    "Fiber optic": "оптика",
    "Month-to-month": "помесячный",
    "One year": "на год",
    "Two year": "на 2 года",
    "Electronic check": "электронный чек",
    "Mailed check": "бумажный чек",
    "Bank transfer (automatic)": "автоплатёж, банк",
    "Credit card (automatic)": "автоплатёж, карта",
}


def ru_name(name):
    """Имя после OneHotEncoder по-русски: Contract_Two year -> Договор: на 2 года."""
    col, _, value = name.partition("_")
    return f"{RU_COLS[col]}: {RU_VALUES[value]}" if value else RU_COLS[col]
