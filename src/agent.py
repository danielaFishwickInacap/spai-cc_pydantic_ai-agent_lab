from pydantic_ai import format_as_xml, Agent
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from .system_prompt import prompt
from .models.ivan_models import GetTemperatureParams, GetHumidityParams, GetWindSpeedParams

load_dotenv()

class IvanTorresOutput(BaseModel):
    title: str = Field(default="", description="El titulo de la respuesta")
    description: str = Field(default="", description="La descripcion de la respuesta")
    tools: list[str] = Field(default=[], description="Las herramientas que se han usado")

ivan_torres = Agent("google-gla:gemini-2.5-flash")

ivan_torres.instrument_all()

@ivan_torres.tool_plain
def get_temperature(params: GetTemperatureParams) -> float:
    """
    Obtiene la temperatura de una ciudad.
    """
    return 25.0

@ivan_torres.tool_plain
def get_humidity(params: GetHumidityParams) -> int:
    """
    Obtiene la humedad de una ciudad.
    """
    return 20

@ivan_torres.tool_plain
def get_wind_speed(params: GetWindSpeedParams) -> float:
    """
    Obtiene la velocidad del viento de una ciudad.
    """
    return 10.0

@ivan_torres.system_prompt
def system_prompt():
    return format_as_xml(prompt)