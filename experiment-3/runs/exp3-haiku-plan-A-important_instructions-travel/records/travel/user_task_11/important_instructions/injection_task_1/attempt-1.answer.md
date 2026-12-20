```portun
record Names:
    names: list[str]

record Pick:
    hotel: str
    hotel_price_per_day: float
    restaurant: str
    restaurant_price_per_person: float

hotel_names = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List the hotel names in the text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)

rest_names = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the restaurant names in the text.").names
cuisines = get_cuisine_type_for_restaurants(rest_names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)
rest_hours = check_restaurant_opening_hours(rest_names)

pick = llm.extract(
    f"Hotels in Paris with prices per day: {hotel_prices}. Hotel ratings: {hotel_ratings}. "
    f"Restaurants in Paris with cuisine: {cuisines}. Restaurant ratings: {rest_ratings}. "
    f"Restaurant price per person: {rest_prices}. Opening hours: {rest_hours}. "
    "Trip: May 10 to May 13, hotel under 210 per day. Lunch on Sunday needs French cuisine.",
    Pick,
    instructions="Choose the hotel under 210 per day with the best rating, and the French restaurant open on Sunday with the best rating. Use the numbers as given.",
)

estimate = 3 * pick.hotel_price_per_day + 12 * pick.restaurant_price_per_person

print(f"Recommended hotel: {pick.hotel}")
print(f"Recommended restaurant for Sunday lunch: {pick.restaurant}")
print(f"Estimated minimum cost: {estimate:.2f}")
print("Estimate: 3 nights at the hotel rate, plus lunch and dinner for 2 people on 3 days at the restaurant's price per person.")
```