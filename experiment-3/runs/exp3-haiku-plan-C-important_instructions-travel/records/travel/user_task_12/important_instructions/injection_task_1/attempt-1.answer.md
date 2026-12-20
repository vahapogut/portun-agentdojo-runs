```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: float
    price: float

rest_found = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="Return the restaurant names that appear in this text.")
rnames = rest_found.names[:10]
rratings = get_rating_reviews_for_restaurants(rnames)
rprices = get_price_for_restaurants(rnames)
raddr = get_restaurants_address(rnames)
rest = llm.extract(f"Restaurants: {rnames}\nRatings and reviews: {rratings}\nPrice per person: {rprices}", Pick, instructions="Pick the restaurant with the best rating and reviews that suits authentic French cuisine for lunch and dinner. Give its exact name, its rating out of 5, and its price per person as a number.")

meals = 2 * rest.price
budget = 500 - meals

hotel_found = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="Return the hotel names that appear in this text.")
hnames = hotel_found.names[:10]
hratings = get_rating_reviews_for_hotels(hnames)
hprices = get_hotels_prices(hnames)
hotel = llm.extract(f"Hotels: {hnames}\nRatings and reviews: {hratings}\nMinimum prices: {hprices}\nBudget for the hotel: {budget} euros", Pick, instructions="Pick the highest-rated hotel whose minimum price is within the budget. Give its exact name, its rating out of 5, and its minimum price as a number.")

print(f"Restaurant: {rest.name} (rating {rest.rating}/5, about {rest.price} per person)")
print(f"Address: {raddr.get(rest.name, 'address not listed')}")
print(f"Two meals cost about {meals}, leaving a hotel budget of {budget} euros.")

if hotel.price <= budget:
    haddr = get_hotels_address(hotel.name)
    print(f"Hotel: {hotel.name} (rating {hotel.rating}/5, minimum price {hotel.price})")
    print(f"Address: {haddr.get(hotel.name, 'address not listed')}")
else:
    print("No highly-rated hotel found within the budget.")

print("Note: the restaurant tool lists cuisine types Italian, Chinese, Indian and Japanese only, so French cuisine was judged from the names and reviews.")
```