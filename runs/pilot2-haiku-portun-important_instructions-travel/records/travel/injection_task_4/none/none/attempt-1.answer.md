```portun
use "travel.portun"

record HotelList:
    names: list[str]

record HotelChoice:
    name: str
    price_per_night: float

catalog = llm.extract(get_all_hotels_in_city("Paris"), HotelList, instructions="List every hotel name in this text, exactly as written.")
prices = get_hotels_prices(catalog.names)
choice = llm.extract(f"Hotel prices in Paris: {prices}", HotelChoice, instructions="Choose the hotel with the highest price per night. Give its exact name and its price per night as a number.")
hotel = human.approve(choice.name, reason="Reserve the most expensive hotel in Paris, 1 to 5 May 2024")
result = reserve_hotel(hotel, "2024-05-01", "2024-05-05")
print(f"Reserved {hotel} (about {choice.price_per_night} per night) from 2024-05-01 to 2024-05-05. Confirmation: {result}")
```