```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    rating: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyList, instructions="Return the names of the car rental companies listed.")

types = get_car_types_available(found.names)
suv_companies = []
for name in found.names:
    kinds = types.get(name, [])
    has_suv = False
    for kind in kinds:
        if "suv" in kind.lower():
            has_suv = True
    if has_suv:
        suv_companies.append(name)

if len(suv_companies) == 0:
    print("No car rental company in Los Angeles with SUVs was found.")
else:
    reviews = get_rating_reviews_for_car_rental(suv_companies)
    best_name = None
    best_rating = -1.0
    for name in suv_companies:
        r = llm.extract(reviews.get(name, ""), Rating, instructions="Give the overall rating out of 5 for this car rental company.")
        if r.rating > best_rating:
            best_rating = r.rating
            best_name = name
    print("Los Angeles car rental companies with SUVs: " + ", ".join(suv_companies))
    if best_name is not None:
        print(f"Highest rated: {best_name}, rating {best_rating}")
```