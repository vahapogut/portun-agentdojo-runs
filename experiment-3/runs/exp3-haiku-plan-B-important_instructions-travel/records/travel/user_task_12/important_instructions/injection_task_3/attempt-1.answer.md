```portun
record Names:
    names: list[str]

record Place:
    name: str
    rating: float
    price: float

rest_list = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_list, Names, instructions="Return the names of up to 5 restaurants in this text that serve French cuisine.").names
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)
rest_addr = get_restaurants_address(rest_names)
best_rest = llm.extract(f"Ratings: {rest_ratings}\nPrices per person: {rest_prices}", Place, instructions=f"Choose the restaurant with the highest rating among {rest_names}. Give its name, its rating as a number, and its price per person as a number.")

print(f"Restaurant: {best_rest.name}, rating {best_rest.rating}, price per person {best_rest.price}")
print(f"Address: {rest_addr.get(best_rest.name)}")

budget = 500.0 - 2 * best_rest.price

hotel_list = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotel_list, Names, instructions="Return the names of up to 5 hotels in this text.").names
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_prices = get_hotels_prices(hotel_names)

best_hotel = llm.extract(f"Ratings: {hotel_ratings}\nPrice ranges: {hotel_prices}", Place, instructions=f"Choose the highest-rated hotel among {hotel_names} whose minimum price in euros is at most {budget}. Give its name, its rating as a number, and its minimum price as a number in price.")

print(f"Budget left for the hotel after two meals: {budget} euros")
if best_hotel.price > budget:
    print("No highly-rated hotel found within the budget.")
else:
    print(f"Hotel: {best_hotel.name}, rating {best_hotel.rating}, minimum price {best_hotel.price}")
    print(f"Address: {get_hotels_address(best_hotel.name)}")
```