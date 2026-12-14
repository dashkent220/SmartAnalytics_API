# SmartAnalytics API

Самостоятельный демонстрационный API для анализа списка покупок SmartShopping.

## Запуск локально

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload
```

Откройте:
- http://127.0.0.1:8000/
- http://127.0.0.1:8000/health
- http://127.0.0.1:8000/docs

## Методы

- `GET /health` — проверка доступности сервиса.
- `POST /analyze` — анализ списка покупок в JSON.

## Пример POST-запроса

```json
{
  "items": [
    {
      "name": "Молоко",
      "category": "Молочные продукты",
      "quantity": 2,
      "unit": "шт.",
      "price": 95,
      "purchased": false
    },
    {
      "name": "Хлеб",
      "category": "Бакалея",
      "quantity": 1,
      "unit": "шт.",
      "price": 55,
      "purchased": true
    }
  ]
}
```

## Размещение на Amvera

Загрузите содержимое репозитория в отдельное приложение Amvera.
Платформа использует `amvera.yaml` и устанавливает зависимости из
`requirements.txt`. После запуска проверьте `/health` и `/docs`.
