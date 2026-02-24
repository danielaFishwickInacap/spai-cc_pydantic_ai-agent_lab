from pydantic import BaseModel, Field

class GetTemperatureParams(BaseModel):
    city: str = Field(default="El Salvador", description="La ciudad para obtener la temperatura")
    scale: str = Field(default="Celsius", description="La escala de temperatura")

class GetHumidityParams(BaseModel):
    city: str = Field(default="El Salvador", description="La ciudad para obtener la humedad")

class GetWindSpeedParams(BaseModel):
    city: str = Field(default="El Salvador", description="La ciudad para obtener la velocidad del viento")

class GetTemperatureResponse(BaseModel):
    temperatura: float = Field(default=20.0, description="La temperatura en grados Celsius",
        ge=0, le=100
        )
    humedad: int = Field(default=50, description="La humedad en %")
    viento: float = Field(default=10.0, description="La velocidad del viento en km/h")
    una_tallita_pa_distender: str = Field(default="", description="Una tallita pa distender como en la tele")
