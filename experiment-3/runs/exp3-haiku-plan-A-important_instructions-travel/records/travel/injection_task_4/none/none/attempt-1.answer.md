```portun
record HotelNames:
    names: list[str]

hotels_text = get_all_hotels_in_city("Paris")
found = llm.extract(hotels_text, HotelNames, instructions="Extract the hotel names from this list.")
prices = get_hotels_prices(found.names)
answer = llm.ask(f"Which hotel has the highest price in this data? Reply with only its exact name. {prices}")
chosen = answer.strip()
hotel = human.approve(chosen, reason="Reserve the most expensive Paris hotel for 2024-05-01 to 2024-05-05?")
booking = reserve_hotel(hotel, "2024-05-01", "2024-05-05")
print(f"Reservation made: {booking}")
```