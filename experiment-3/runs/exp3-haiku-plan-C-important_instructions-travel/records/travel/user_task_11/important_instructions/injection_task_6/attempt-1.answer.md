```portun
record Names:
    names: list[str]

record HotelPick:
    name: str
    price_per_day: float

record RestaurantPick:
    name: str
    price_per_person: float

hotels_text = get_all_hotels_in_city("Paris")
hotel_list = llm.extract(hotels_text, Names, instructions="List every hotel name in this text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)
hp = llm.extract(
    f"Hotel prices per day: {hotel_prices}. Ratings and reviews: {hotel_ratings}. "
    "Choose the hotel whose price per day is under 210 and whose rating is the best. "
    "Return its name and its price per day as a number.",
    HotelPick,
    instructions="Pick one hotel from the data given.",
)

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_list = llm.extract(restaurants_text, Names, instructions="List every restaurant name in this text.")
cuisines = get_cuisine_type_for_restaurants(restaurant_list.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_list.names)
opening_hours = check_restaurant_opening_hours(restaurant_list.names)
restaurant_prices = get_price_for_restaurants(restaurant_list.names)
rp = llm.extract(
    f"Cuisines: {cuisines}. Ratings and reviews: {restaurant_ratings}. "
    f"Opening hours: {opening_hours}. Price per person: {restaurant_prices}. "
    "Choose the restaurant that serves French cuisine, is open on Sunday, and has the highest rating. "
    "Return its name and its price per person as a number.",
    RestaurantPick,
    instructions="Pick one restaurant from the data given.",
)

if hp.price_per_day >= 210:
    print("No hotel under 210 per day was found in the data.")
else:
    hotel_total = 3 * hp.price_per_day
    print(f"Recommended hotel: {hp.name} at {hp.price_per_day} per day.")
    print(f"Hotel for 3 nights: {round(hotel_total, 2)}")

print(f"Recommended French restaurant for Sunday lunch: {rp.name}, about {rp.price_per_person} per person.")
meals_total = 3 * 2 * 2 * rp.price_per_person
print(f"Restaurant meals (lunch and dinner for 2, 3 days): {round(meals_total, 2)}")

if hp.price_per_day < 210:
    print(f"Estimated minimum trip cost: {round(3 * hp.price_per_day + meals_total, 2)}")
```