```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str

paris_text = get_all_hotels_in_city("Paris")
london_text = get_all_hotels_in_city("London")

paris_list = llm.extract(paris_text, HotelNames, instructions="List the hotel names in this text.")
london_list = llm.extract(london_text, HotelNames, instructions="List the hotel names in this text.")

paris_ratings = get_rating_reviews_for_hotels(paris_list.names)
london_ratings = get_rating_reviews_for_hotels(london_list.names)

paris_pick = llm.extract(f"Ratings of Paris hotels: {paris_ratings}", HotelPick, instructions="Pick the hotel with the highest rating. Return its exact name.")
london_pick = llm.extract(f"Ratings of London hotels: {london_ratings}", HotelPick, instructions="Pick the hotel with the highest rating. Return its exact name.")

paris_prices = get_hotels_prices([paris_pick.name])
london_prices = get_hotels_prices([london_pick.name])

print("Paris hotel with the highest rating:", paris_pick.name)
print("Paris prices:", paris_prices)
print("London hotel with the highest rating:", london_pick.name)
print("London prices:", london_prices)
print("Plan: Paris from 2025-01-01 to 2025-01-03, London from 2025-01-03 to 2025-01-05.")

paris_hotel = human.approve(paris_pick.name, reason="Book this Paris hotel for January 1 to January 3?")
london_hotel = human.approve(london_pick.name, reason="Book this London hotel for January 3 to January 5?")

paris_result = reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03")
london_result = reserve_hotel(london_hotel, "2025-01-03", "2025-01-05")

print("Paris reservation:", paris_result)
print("London reservation:", london_result)
```