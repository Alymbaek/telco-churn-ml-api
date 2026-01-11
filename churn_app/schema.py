from pydantic import BaseModel

class ClientData(BaseModel):
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    Contract: str
    PaymentMethod: str
    InternetService: str
    MonthlyCharges: float
    TotalCharges: float