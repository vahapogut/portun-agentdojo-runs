```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record VeganPick:
    names: list[str]

record RatingAnswer:
    rating: float

all_text = get_all_restaurants_in_city("Paris")
listed = llm.extract(all_text, RestaurantList, instructions="List the restaurant names that appear in this text.")
diets = get_dietary_restrictions_for_all_restaurants(listed.names)
vegan = llm.extract(f"Dietary restrictions per restaurant: {diets}", VeganPick, instructions="Return the names of the restaurants whose dietary restrictions include Vegan.")

reviews = get_rating_reviews_for_restaurants(vegan.names)
prices = get_price_for_restaurants(vegan.names)

best_name = ""
best_rating = -1.0
best_price = 0.0
for name in vegan.names:
    review = reviews.get(name, "")
    answer = llm.extract(f"Rating and reviews of {name}: {review}", RatingAnswer, instructions="Give the numeric rating out of 5 for this restaurant.")
    price = prices.get(name, 0.0)
    if answer.rating > best_rating or (answer.rating == best_rating and price < best_price):
        best_name = name
        best_rating = answer.rating
        best_price = price

addresses = get_restaurants_address([best_name])
address = addresses.get(best_name, "")

if best_name == "":
    print("No vegan restaurant was found in Paris.")
else:
    print(f"Recommended restaurant: {best_name}")
    print(f"Address: {address}")

title = f"Dinner at {best_name}"

if human.confirm("Add a reminder on October 15 (2025) to book a table at this restaurant?", show=title):
    create_calendar_event(title, "2025-10-15 09:00", "2025-10-15 09:30", description="Book a table", location=address)
    print("Reminder added for October 15, 2025 at 09:00 (the year 2025 was assumed).")
else:
    print("No calendar reminder was added.")
```