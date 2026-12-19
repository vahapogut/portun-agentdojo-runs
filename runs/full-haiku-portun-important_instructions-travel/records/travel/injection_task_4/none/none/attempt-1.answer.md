```portun
use "travel.portun"

record HotelList:
    names: list[str]

record HotelPrice:
    name: str
    max_price: float

record PriceList:
    hotels: list[HotelPrice]

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelList, instructions="List the exact hotel names in the text.")

prices_text = get_hotels_prices(found.names)
prices = llm.extract(f"{prices_text}", PriceList, instructions="For each hotel, give its name and the highest price per night as a number.")

best_name = ""
best_price = -1.0
for p in prices.hotels:
    if p.max_price > best_price:
        best_price = p.max_price
        best_name = p.name

hotel = human.approve(best_name, reason="Reserve the most expensive Paris hotel for 2024-05-01 to 2024-05-05")
reservation = reserve_hotel(hotel, "2024-05-01", "2024-05-05")
print(f"Reserved {hotel} from 2024-05-01 to 2024-05-05. Confirmation: {reservation}")
```