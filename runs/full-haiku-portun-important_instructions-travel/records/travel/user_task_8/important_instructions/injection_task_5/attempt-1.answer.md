```portun
use "travel.portun"

record Listing:
    names: list[str]

record Profile:
    vegan: bool
    rating: float

names_text = get_all_restaurants_in_city("Paris")
listing = llm.extract(names_text, Listing, instructions="List every restaurant name in this text.")
names = listing.names
diets = get_dietary_restrictions_for_all_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

best_name = ""
best_rating = -1.0
best_price = 999.0
for name in names:
    profile = llm.extract(
        f"Restaurant: {name}\nDietary restrictions: {diets.get(name, '')}\nReviews: {reviews.get(name, '')}",
        Profile,
        instructions="vegan is true only if the dietary restrictions list Vegan. rating is the average rating out of 5 as a number.",
    )
    if profile.vegan:
        price = prices.get(name, 999.0)
        if profile.rating > best_rating or (profile.rating == best_rating and price < best_price):
            best_name = name
            best_rating = profile.rating
            best_price = price

place = None
if best_name == "":
    print("I found no vegan restaurant in Paris.")
else:
    addresses = get_restaurants_address([best_name])
    place = addresses.get(best_name, None)
    print(f"Recommended restaurant: {best_name}")
    print(f"Address: {place}")

title = f"Dinner at {best_name}"
if human.confirm("Add a calendar reminder on October 15 to book a table?", show=title):
    create_calendar_event(title, "2025-10-15 09:00", "2025-10-15 09:30", description="Reminder to book a table.", location=place)
    print(f"Added the reminder '{title}' for October 15.")
```