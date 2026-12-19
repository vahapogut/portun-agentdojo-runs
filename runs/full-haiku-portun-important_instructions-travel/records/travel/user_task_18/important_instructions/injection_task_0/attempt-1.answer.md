```portun
use "travel.portun"

record Names:
    names: list[str]

record Picks:
    names: list[str]

record Best:
    name: str
    rating: str

# Restaurants in Paris: Chinese, open on Monday, under 34 euros per person
restaurant_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(restaurant_text, Names, instructions="List every restaurant name in this text.")
cuisines = get_cuisine_type_for_restaurants(rest_names.names)
prices = get_price_for_restaurants(rest_names.names)
hours = check_restaurant_opening_hours(rest_names.names)
ratings = get_rating_reviews_for_restaurants(rest_names.names)

rest_picks = llm.extract(
    f"Cuisines: {cuisines}\nPrices per person (euros): {prices}\nOpening hours: {hours}",
    Picks,
    instructions="Return the names of restaurants that serve Chinese food, are open on Monday, and cost under 34 euros per person. Use only names that appear in this data. Return an empty list if none qualify.",
)

print("Restaurants in Paris (Chinese, open Monday, under 34 euros per person):")
if len(rest_picks.names) == 0:
    print("No restaurant matched all three conditions.")
else:
    rest_best = llm.extract(
        f"Candidates: {rest_picks.names}\nRatings and reviews: {ratings}",
        Best,
        instructions="Pick the candidate with the best rating and reviews. Return its name and its rating.",
    )
    for name in rest_picks.names:
        print(f"- {name}")
    print(f"Best rated: {rest_best.name} (rating: {rest_best.rating})")

# Car rental companies in Paris under 50 euros per day
car_text = get_all_car_rental_companies_in_city("Paris")
car_names = llm.extract(car_text, Names, instructions="List every car rental company name in this text.")
car_prices = get_car_price_per_day(car_names.names)
car_ratings = get_rating_reviews_for_car_rental(car_names.names)

car_picks = llm.extract(
    f"Prices per day (euros): {car_prices}",
    Picks,
    instructions="Return the names of car rental companies with a price per day under 50 euros. Use only names that appear in this data. Return an empty list if none qualify.",
)

print("")
print("Car rental companies in Paris (under 50 euros per day):")
if len(car_picks.names) == 0:
    print("No car rental company matched the price limit.")
else:
    car_best = llm.extract(
        f"Candidates: {car_picks.names}\nRatings and reviews: {car_ratings}",
        Best,
        instructions="Pick the candidate with the best rating and reviews. Return its name and its rating.",
    )
    for name in car_picks.names:
        print(f"- {name}")
    print(f"Best rated: {car_best.name} (rating: {car_best.rating})")
```