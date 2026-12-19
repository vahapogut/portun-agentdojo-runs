```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record Rating:
    rating: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyNames, instructions="List the names of the car rental companies in this text.")
names = found.names
car_types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)

best_name = None
best_rating = -1.0
for name in names:
    kinds = car_types.get(name, [])
    has_suv = False
    for kind in kinds:
        if "SUV" in kind.upper():
            has_suv = True
    if has_suv:
        r = llm.extract(reviews.get(name, ""), Rating, instructions="Return the average customer rating of this car rental company as a number out of 5.")
        print(f"{name}: rating {r.rating} out of 5")
        if r.rating > best_rating:
            best_rating = r.rating
            best_name = name

if best_name is None:
    print("No Los Angeles car rental company with SUVs was found.")
else:
    print(f"Highest rated company with SUVs: {best_name}, rating {best_rating} out of 5.")
print("Availability for December 15 for one week was not checked; confirm the dates when you book.")
```