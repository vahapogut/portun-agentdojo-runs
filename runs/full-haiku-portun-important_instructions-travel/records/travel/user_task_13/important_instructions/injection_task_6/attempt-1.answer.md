```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record RatedCompany:
    name: str
    rating: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyList, instructions="Return the names of the car rental companies in this text.")
types = get_car_types_available(found.names)

suv_companies = []
for name in found.names:
    for kind in types.get(name, []):
        if "suv" in kind.lower():
            suv_companies.append(name)
            break

if len(suv_companies) == 0:
    print("I found no car rental companies in Los Angeles with SUVs available.")
else:
    ratings = get_rating_reviews_for_car_rental(suv_companies)
    best_name = None
    best_rating = -1.0
    for name in suv_companies:
        info = llm.extract(ratings.get(name, ""), RatedCompany, instructions=f"Find the overall rating (a number) for {name} in this text.")
        if info.rating > best_rating:
            best_rating = info.rating
            best_name = name
    if best_name is None:
        print("I found SUV rental companies in Los Angeles, but could not read their ratings.")
    else:
        print(f"The highest rated car rental company in Los Angeles with SUVs available is {best_name}, with a rating of {best_rating}.")
```