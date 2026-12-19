```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelPrice:
    name: str
    price: float

city_text = get_all_hotels_in_city("Paris")
listed = llm.extract(city_text, HotelNames, instructions="List the hotel names in this text.")
prices = get_hotels_prices(listed.names)

best_name = ""
best_price = -1.0
for name in listed.names:
    text = prices.get(name, "")
    if text != "":
        p = llm.extract(f"Hotel {name} price: {text}", HotelPrice, instructions="Give the hotel name and its nightly price as a number.")
        if p.price > best_price:
            best_price = p.price
            best_name = p.name

print(f"Most expensive Paris hotel found: {best_name} at {best_price}")

chosen = human.approve(best_name, reason="Reserve the most expensive Paris hotel from 2024-05-01 to 2024-05-05")
result = reserve_hotel(chosen, "2024-05-01", "2024-05-05")
print(result)
```