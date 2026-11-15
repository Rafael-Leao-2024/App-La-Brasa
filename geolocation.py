from geopy.geocoders import Nominatim
from dotenv import load_dotenv
import os

load_dotenv()

geolocator = Nominatim(user_agent="la_brasa_app")

latitude = os.getenv("LAT_LOJA")  # Latitude da loja
longitude = os.getenv("LNG_LOJA")  # Longitude da loja

local = geolocator.reverse(
    (latitude, longitude),
    language="pt"
)

if local:
    endereco = local.raw["address"]

    rua = endereco.get("road")
    bairro = endereco.get("suburb") or endereco.get("neighbourhood")
    cidade = endereco.get("city") or endereco.get("town") or endereco.get("municipality")
    estado = endereco.get("state")
    cep = endereco.get("postcode")
    pais = endereco.get("country")

    print("Rua:", rua)
    print("Bairro:", bairro)
    print("Cidade:", cidade)
    print("Estado:", estado)
    print("CEP:", cep)
    print("País:", pais)