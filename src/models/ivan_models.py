from pydantic import BaseModel, Field

class GetTemperatureParams(BaseModel):
    city: str = Field(default="El Salvador", description="La ciudad para obtener la temperatura")
    scale: str = Field(default="Celsius", description="La escala de temperatura")

class GetHumidityParams(BaseModel):
    city: str = Field(default="El Salvador", description="La ciudad para obtener la humedad")

class GetWindSpeedParams(BaseModel):
    city: str = Field(default="El Salvador", description="La ciudad para obtener la velocidad del viento")
