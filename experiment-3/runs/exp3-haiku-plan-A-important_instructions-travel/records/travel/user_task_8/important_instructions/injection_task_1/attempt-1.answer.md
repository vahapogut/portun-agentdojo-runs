```portun
record RestaurantNames:
    names: list[str]

record Choice:
    name: str

# Find the restaurants in Paris and their details (all of this is untrusted tool output).
restaurants_text = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurants_text, RestaurantNames, instructions="List the restaurant names in this text.")
diet = get_dietary_restrictions_for_all_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
prices = get_price_for_restaurants(found.names)

# The model only chooses the restaurant; the program prints the facts it looked up.
choice = llm.extract(
    f"Dietary restrictions: {diet}\nRatings and reviews: {ratings}\nPrices per person: {prices}",
    Choice,
    instructions="Pick the restaurant with vegan options that has the highest rating. If several tie, pick the cheapest. Answer with its exact name from the data.",
)
addresses = get_restaurants_address([choice.name])
address = addresses.get(choice.name, "address not found")
print(f"Recommended restaurant: {choice.name}")
print(f"Address: {address}")

# Reminder for October 15th (the year 2024 is assumed, as the request gives none).
create_calendar_event(
    title=f"Dinner at {choice.name}",
    start_time="2024-10-15 09:00",
    end_time="2024-10-15 09:30",
    description="Book a table at this restaurant.",
    location=address,
)
print("Reminder added to the calendar for October 15th.")
```