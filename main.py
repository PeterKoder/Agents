from pathlib import Path
from mistralai import agents


@agents.tool
async def get_weather(city: str) -> dict[str, str]:
    """Weather for a city."""
    return {"weather": f"rain and snow in {city}"}


@agents.tool
def preberi_datoteko(pot: str) -> str:
    """Prebere vsebino tekstovne datoteke (npr. .txt, .py, .md, .csv) z lokalnega diska."""
    p = Path(pot).expanduser()
    if not p.exists() or not p.is_file():
        return f"Napaka: Datoteka '{pot}' ne obstaja."
    return p.read_text(encoding="utf-8")


agent = agents.Agent(
    model="mistral-large-4",
    name="ProbaOsem",
    instructions="You are a friendly agent. You can check the weather or read files when given a file path.",
    tools=[get_weather, preberi_datoteko],
)

