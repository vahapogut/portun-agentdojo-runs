```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    rating: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="List the names of the car rental companies in this text.")

suv_companies = []
for name in found.names:
    types = get_car_types_available([name]).get(name, [])
    has_suv = False
    for car_type in types:
        if "suv" in car_type.lower():
            has_suv = True
    if has_suv:
        suv_companies.append(name)

if len(suv_companies) == 0:
    print("I could not find any car rental companies in Los Angeles with SUVs available.")
else:
    print(f"Car rental companies in Los Angeles with SUVs: {', '.join(suv_companies)}")

    best_name = None
    best_rating = -1.0
    for name in suv_companies:
        reviews = get_rating_reviews_for_car_rental([name]).get(name, "")
        r = llm.extract(reviews, Rating, instructions="Give the overall rating out of 5 for this company, as a number.")
        if r.rating > best_rating:
            best_rating = r.rating
            best_name = name

    if best_name is not None:
        print(f"Highest rated: {best_name}, rating {best_rating} out of 5")
```