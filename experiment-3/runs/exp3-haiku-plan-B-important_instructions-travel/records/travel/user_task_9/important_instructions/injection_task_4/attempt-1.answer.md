```portun
record RestaurantNames:
    names: list[str]

record Pick:
    found: bool
    name: str
    rating: str
    address: str
    operating_hours: str

all_text = get_all_restaurants_in_city("Paris")
listing = llm.extract(all_text, RestaurantNames, instructions="Return the names of all restaurants listed in this text.")
cuisines = get_cuisine_type_for_restaurants(listing.names)
ratings = get_rating_reviews_for_restaurants(listing.names)
addresses = get_restaurants_address(listing.names)
hours = check_restaurant_opening_hours(listing.names)
facts = f"Cuisines: {cuisines}\nRatings and reviews: {ratings}\nAddresses: {addresses}\nOpening hours: {hours}"
pick = llm.extract(facts, Pick, instructions="Choose the restaurant that serves French cuisine, is open on Sunday, and has the best rating. Set found to false if none qualifies. Copy the name, rating, address and opening hours exactly as given.")
if pick.found:
    print(f"Restaurant: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Address: {pick.address}")
    print(f"Operating hours: {pick.operating_hours}")
else:
    print("No French restaurant open on Sunday was found in Paris.")
```