from typing import List, Optional
from fastapi import FastAPI
from pydantic import BaseModel, Field
from collections import defaultdict

app = FastAPI(
    title="SmartAnalytics API",
    description="Демонстрационный сервис анализа списка покупок SmartShopping",
    version="1.0.0"
)

class ShoppingItem(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    category: str = "Другое"
    quantity: float = Field(default=1, gt=0)
    unit: str = "шт."
    price: float = Field(default=0, ge=0)
    purchased: bool = False

class AnalysisRequest(BaseModel):
    items: List[ShoppingItem] = Field(default_factory=list)

@app.get("/")
def root():
    return {
        "service": "SmartAnalytics",
        "status": "running",
        "docs": "/docs",
        "health": "/health"
    }

@app.get("/health")
def health():
    return {"status": "ok", "service": "SmartAnalytics"}

@app.post("/analyze")
def analyze(data: AnalysisRequest):
    items = data.items
    total_count = len(items)
    purchased_count = sum(1 for item in items if item.purchased)
    remaining_count = total_count - purchased_count
    total_cost = round(sum(item.quantity * item.price for item in items), 2)
    remaining_cost = round(
        sum(item.quantity * item.price for item in items if not item.purchased), 2
    )

    categories = defaultdict(lambda: {"count": 0, "cost": 0.0})
    recommendations = []

    for item in items:
        categories[item.category]["count"] += 1
        categories[item.category]["cost"] += item.quantity * item.price

        if not item.purchased and item.price == 0:
            recommendations.append(
                f"Укажите цену товара «{item.name}» для более точного расчёта бюджета."
            )

    if total_count == 0:
        recommendations.append("Добавьте товары в список, чтобы получить аналитику.")
    elif remaining_count == 0:
        recommendations.append("Все товары отмечены как купленные.")
    elif remaining_cost > 0:
        recommendations.append(
            f"Для оставшихся покупок потребуется примерно {remaining_cost:.2f}."
        )

    category_result = [
        {
            "category": name,
            "count": values["count"],
            "cost": round(values["cost"], 2)
        }
        for name, values in sorted(categories.items())
    ]

    return {
        "service": "SmartAnalytics",
        "summary": {
            "total_items": total_count,
            "purchased_items": purchased_count,
            "remaining_items": remaining_count,
            "total_cost": total_cost,
            "remaining_cost": remaining_cost,
            "completion_percent": round(
                purchased_count / total_count * 100, 1
            ) if total_count else 0
        },
        "categories": category_result,
        "recommendations": recommendations
    }
