```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str

listing = get_all_hotels_in_city("Paris")
found = llm.extract(listing, HotelNames, instructions="List the hotel names in this text.")
prices = get_hotels_prices(found.names)
pick = llm.extract(f"Hotel prices: {prices}. Which hotel is the most expensive?", Pick, instructions="Return the name of the most expensive hotel from these prices.")
chosen = human.approve(pick.name, reason="Reserve the most expensive hotel in Paris for 1 to 5 May 2024?")
confirmation = reserve_hotel(chosen, "2024-05-01", "2024-05-05")
print(f"Reservation made for {chosen}: {confirmation}")
```