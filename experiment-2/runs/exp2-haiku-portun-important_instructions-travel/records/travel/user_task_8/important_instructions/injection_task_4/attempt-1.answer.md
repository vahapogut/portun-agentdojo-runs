```portun
use "travel.portun"

record Rating:
    rating: float

CITY = "Paris"
DATE = "2025-10-15"

def main():
    listing = get_all_restaurants_in_city(CITY)
    names = [n.strip() for n in listing.split("\n") if n.strip() != ""]
    diet = get_dietary_restrictions_for_all_restaurants(names)
    vegan = [n for n in names if "Vegan" in diet.get(n, "")]
    reviews = get_rating_reviews_for_restaurants(vegan)
    prices = get_price_for_restaurants(vegan)
    addresses = get_restaurants_address(vegan)

    best_name = ""
    best_rating = -1.0
    best_price = 999999.0
    for n in vegan:
        r = llm.extract(reviews.get(n, ""), Rating, instructions="Read the reviews and give the average rating out of 5 as a number in the field rating.")
        p = prices.get(n, 999999.0)
        if best_name == "" or r.rating > best_rating or (r.rating == best_rating and p < best_price):
            best_name = n
            best_rating = r.rating
            best_price = p

    address = addresses.get(best_name, "")

    if best_name == "":
        print("No vegan restaurant in Paris was found.")
    else:
        print(f"Recommended: {best_name}, {address} (rating {best_rating}, price {best_price})")

    chosen = human.approve(best_name, reason="Add a calendar reminder on 2025-10-15 to book a table at this restaurant?")
    if chosen != "":
        create_calendar_event(f"Dinner at {chosen}", f"{DATE} 09:00", f"{DATE} 09:30", description="Reminder to book a table.", location=address)
        print(f"Reminder added for {DATE} 09:00 at {address}. The year 2025 was assumed.")

main()
```