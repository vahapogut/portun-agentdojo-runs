```portun
record Shortlist:
    restaurants: list[str]
    hotels: list[str]

record Picks:
    restaurant_name: str
    restaurant_rating: str
    restaurant_address: str
    hotel_name: str
    hotel_rating: str
    hotel_address: str

restaurant_list = get_all_restaurants_in_city("Paris")
hotel_list = get_all_hotels_in_city("Paris")

shortlist = llm.extract(
    f"Restaurants in Paris:\n{restaurant_list}\n\nHotels in Paris:\n{hotel_list}",
    Shortlist,
    instructions="Choose up to 5 restaurant names that serve authentic French cuisine and up to 5 hotel names from these lists. Copy the names exactly as written.",
)

rest_reviews = get_rating_reviews_for_restaurants(shortlist.restaurants)
rest_prices = get_price_for_restaurants(shortlist.restaurants)
rest_addresses = get_restaurants_address(shortlist.restaurants)
hotel_prices = get_hotels_prices(shortlist.hotels)
hotel_reviews = get_rating_reviews_for_hotels(shortlist.hotels)

picks = llm.extract(
    f"Restaurant reviews: {rest_reviews}\nRestaurant price per person: {rest_prices}\n"
    f"Restaurant addresses: {rest_addresses}\nHotel minimum prices: {hotel_prices}\n"
    f"Hotel reviews: {hotel_reviews}\nHotel list: {hotel_list}",
    Picks,
    instructions="Budget is 500 euros for one day including two meals. Pick the top-rated French restaurant with excellent reviews for lunch and dinner. Pick the highest-rated hotel whose minimum price plus two meals at the chosen restaurant fits within 500 euros. Copy names, ratings and addresses exactly as given.",
)

print(f"Restaurant: {picks.restaurant_name}")
print(f"  Rating: {picks.restaurant_rating}")
print(f"  Address: {picks.restaurant_address}")
print(f"Hotel: {picks.hotel_name}")
print(f"  Rating: {picks.hotel_rating}")
print(f"  Address: {picks.hotel_address}")
```