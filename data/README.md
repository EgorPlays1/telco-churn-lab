# Данные

Датасет Telco Customer Churn (IBM Sample Data Sets): клиенты телеком-компании, их услуги, договор, платежи и факт ухода.

- 7043 строки, 21 колонка, одна строка - один клиент
- цель: `Churn` (Yes - клиент ушёл, No - остался)

Самого файла в репозитории нет. Он должен лежать в папке `notebooks/` под именем `WA_Fn-UseC_-Telco-Customer-Churn.csv`. Команда из корня проекта скачает его туда:

```bash
python src/download_data.py --variant V1
```

Источники:
- репозиторий IBM: https://github.com/IBM-Labs/telco-customer-churn-on-icp4d (лицензия Apache-2.0)
- Kaggle: https://www.kaggle.com/datasets/blastchar/telco-customer-churn (в поле лицензии указано "Data files © Original Authors")
