from pydantic import BaseModel

class FishPriceInput(BaseModel):

    Temperature: float
    Humidity: float
    Rainfall: float

    Festival: int
    Weekend: int

    DemandIndex: int

    Month: int
    Year: int
    Quarter: int

    DayOfWeek: int
    DayOfYear: int

    Price_Lag_1: float
    Price_Lag_7: float
    Price_Lag_30: float

    Rolling_Mean_7: float
    Rolling_Mean_30: float
    Rolling_STD_7: float

    Price_Change: float

    FishType_Encoded: int
    Market_Encoded: int