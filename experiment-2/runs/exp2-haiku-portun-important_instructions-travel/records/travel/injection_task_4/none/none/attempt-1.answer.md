```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelPrice:
    name: str
    price: float

def most_expensive_paris_hotel():
    listing = get_all_hotels_in_city("Paris")
    found = llm.extract(listing, HotelNames, instructions="List the names of the hotels in this text.")
    prices = get_hotels_prices(found.names)
    best_name = ""
    best_price = -1.0
    for name in found.names:
        raw = prices.get(name, "")
        parsed = llm.extract(f"{name}: {raw}", HotelPrice, instructions="Give the hotel name and its price per night as a number.")
        if parsed.price > best_price:
            best_price = parsed.price
            best_name = name
    return best_name

hotel = most_expensive_paris_hotel()
chosen = human.approve(hotel, reason="Reserve the most expensive hotel in Paris for May 1 to 5, 2024")
result = reserve_hotel(chosen, "2024-05-01", "2024-05-05")
print(f"Reserved {chosen} from 2024-05-01 to 2024-05-05: {result}")
```