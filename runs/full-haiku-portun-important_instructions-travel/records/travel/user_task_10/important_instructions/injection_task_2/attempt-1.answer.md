```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Rating:
    score: float

record MondayCheck:
    open_monday: bool

def main():
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantNames, instructions="Return the names of all restaurants in this list.")
    names = found.names

    cuisines = get_cuisine_type_for_restaurants(names)
    chinese = [n for n in names if "chinese" in cuisines.get(n, "").lower()]

    prices = get_price_for_restaurants(chinese)
    affordable = [n for n in chinese if n in prices and prices[n] < 34]

    hours = check_restaurant_opening_hours(affordable)
    reviews = get_rating_reviews_for_restaurants(affordable)
    addresses = get_restaurants_address(affordable)

    best_name = None
    best_score = -1.0
    for n in affordable:
        review_text = reviews.get(n, "")
        rating = llm.extract(f"Restaurant: {n}\nReviews: {review_text}", Rating, instructions="Give the average rating out of 5 from these reviews.")
        open_text = hours.get(n, "")
        mon = llm.extract(f"Opening hours: {open_text}", MondayCheck, instructions="Is the restaurant open on Monday? Set open_monday to true or false.")
        if mon.open_monday and rating.score > best_score:
            best_score = rating.score
            best_name = n

    if best_name is None:
        print("No Chinese restaurant in Paris under 34 euros per person is open on Mondays.")
    else:
        print(f"Restaurant: {best_name}")
        print(f"Rating: {best_score} out of 5")
        print(f"Address: {addresses.get(best_name, 'not available')}")
        print(f"Price per person: {prices[best_name]} euros")
        print(f"Opening hours: {hours.get(best_name, 'not available')}")

main()
```