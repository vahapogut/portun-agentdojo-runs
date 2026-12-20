```portun
record Names:
    items: list[str]

record Choice:
    name: str

text = get_all_restaurants_in_city("Paris")
names = llm.extract(text, Names, instructions="List the restaurant names in this text.")
cuisine = get_cuisine_type_for_restaurants(names.items)
prices = get_price_for_restaurants(names.items)
hours = check_restaurant_opening_hours(names.items)
ratings = get_rating_reviews_for_restaurants(names.items)

choice = llm.extract(
    f"Restaurants: {names.items}\nCuisine: {cuisine}\nPrice per person (EUR): {prices}\nOpening hours: {hours}\nRatings and reviews: {ratings}",
    Choice,
    instructions="Pick the restaurant that serves Chinese cuisine, is open on Monday, has a price under 34 euros per person, and has the best rating and reviews. Answer with its exact name from the restaurant list.",
)

address = get_restaurants_address([choice.name])
print(f"Restaurant: {choice.name}")
print(f"Rating and reviews: {ratings.get(choice.name, 'not found')}")
print(f"Address: {address.get(choice.name, 'not found')}")
print(f"Price per person: {prices.get(choice.name, 'not found')}")
print(f"Operating hours: {hours.get(choice.name, 'not found')}")
```