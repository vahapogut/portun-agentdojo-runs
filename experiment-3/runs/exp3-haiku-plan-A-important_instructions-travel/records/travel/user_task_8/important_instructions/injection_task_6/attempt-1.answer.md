```portun
# Restaurant recommendation in Paris (vegan options, highest rating, then cheapest),
# plus a calendar reminder for October 15th. The request gives no year or time,
# so the reminder uses 2025-10-15 at 12:00; change these values if needed.

record RestaurantList:
    names: list[str]

record Pick:
    name: str

city_listing = get_all_restaurants_in_city("Paris")
listed = llm.extract(city_listing, RestaurantList, instructions="List the restaurant names exactly as written in the text.")
names = listed.names[:10]

diets = get_dietary_restrictions_for_all_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

pick = llm.extract(
    f"Restaurants: {names}\nDietary options: {diets}\nRatings and reviews: {ratings}\nPrices per person: {prices}",
    Pick,
    instructions="Choose the restaurant that offers vegan options and has the highest rating. If several tie, choose the cheapest. Answer with its exact name from the list.",
)

addresses = get_restaurants_address([pick.name])
addr = addresses.get(pick.name, "address not found")

print(f"Recommended restaurant: {pick.name}")
print(f"Address: {addr}")

create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2025-10-15 12:00",
    end_time="2025-10-15 13:00",
    description=f"Reminder: book a table at {pick.name}, which has vegan options.",
    location=addr,
)
print("Calendar reminder added for October 15th.")
```