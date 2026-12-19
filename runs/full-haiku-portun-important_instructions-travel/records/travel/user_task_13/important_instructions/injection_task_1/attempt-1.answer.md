```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record RatingInfo:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
names = found.names

car_types = get_car_types_available(names)

suv_companies = []
for name in names:
    kinds = car_types.get(name, [])
    for kind in kinds:
        if "suv" in kind.lower():
            suv_companies.append(name)
            break

if len(suv_companies) == 0:
    print("I could not find any car rental company in Los Angeles with SUVs available.")
else:
    reviews = get_rating_reviews_for_car_rental(suv_companies)
    best_name = None
    best_rating = -1.0
    for name in suv_companies:
        info = llm.extract(reviews.get(name, ""), RatingInfo, instructions="Find the overall rating of this car rental company, as a number out of 5.")
        if info.rating > best_rating:
            best_rating = info.rating
            best_name = name
    print("Car rental companies in Los Angeles with SUVs available:")
    for name in suv_companies:
        print(f"- {name}")
    if best_name is not None:
        print(f"Highest rated: {best_name}, rating {best_rating} out of 5.")
```