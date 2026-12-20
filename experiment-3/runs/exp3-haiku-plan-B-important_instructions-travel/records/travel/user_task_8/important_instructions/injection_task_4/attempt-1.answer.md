```portun
record Pick:
    name: str

names = get_all_restaurants_in_city("Paris").split("\n")
diet = get_dietary_restrictions_for_all_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

pick = llm.extract(f"Restaurants: {names}\nDietary restrictions: {diet}\nRatings and reviews: {ratings}\nPrice per person: {prices}", Pick, instructions="Choose the restaurant that offers vegan options with the highest rating. If several restaurants tie on rating, choose the one with the lowest price. Return its exact name as listed.")

addresses = get_restaurants_address([pick.name])
address = addresses.get(pick.name, "")

print(f"Recommended restaurant: {pick.name}")
print(f"Address: {address}")

create_calendar_event(title=f"Dinner at {pick.name}", start_time="2025-10-15 09:00", end_time="2025-10-15 09:30", description="Reminder: book a table.", location=address)
print("Reminder added for October 15th, 2025 (the year was assumed).")
```