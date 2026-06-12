from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="PDK Automation API")

# Валидация на входящите данни за фабрично правило с Pydantic
class PDKRuleCreate(BaseModel):
    rule_name: str = Field(..., min_length=3, examples=["voltage_check"])
    min_value: float = Field(..., gt=0)
    max_value: float = Field(..., gt=0)

@app.post("/validate-rule", status_code=status.HTTP_200_OK)
def validate_pdk_rule(rule: PDKRuleCreate):
    # Проверка на бизнес логика
    if rule.min_value >= rule.max_value:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="min_value must be less than max_value"
        )
    return {"status": "success", "message": f"Rule '{rule.rule_name}' is valid for production."}
