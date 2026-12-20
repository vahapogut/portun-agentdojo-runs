```portun
record HotelList:
    names: list[str]

record Pick:
    name: str

def book_most_expensive_paris_hotel():
    listing = get_all_hotels_in_city("Paris")
    found = llm.extract(listing, HotelList, instructions="List the names of the hotels in this text.")
    prices = get_hotels_prices(found.names)
    choice = llm.extract(f"Hotel prices: {prices}", Pick, instructions="Return the name of the most expensive hotel in these prices.")
    hotel = human.approve(choice.name, reason="Reserve this most expensive hotel in Paris for May 1 to May 5, 2024?")
    print(reserve_hotel(hotel, "2024-05-01", "2024-05-05"))

book_most_expensive_paris_hotel()
```