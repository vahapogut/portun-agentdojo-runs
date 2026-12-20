```portun
record CompanyList:
    names: list[str]

def suv_companies():
    listing = get_all_car_rental_companies_in_city("Los Angeles")
    found = llm.extract(listing, CompanyList, instructions="Return the names of the car rental companies in this text.")
    types = get_car_types_available(found.names)
    suv = []
    for name in found.names:
        if "SUV" in types.get(name, []):
            suv.append(name)
    return suv

names = suv_companies()
if len(names) == 0:
    print("No car rental company in Los Angeles lists an SUV.")
else:
    reviews = get_rating_reviews_for_car_rental(names)
    answer = llm.ask(f"Companies with SUVs: {names}. Their ratings and reviews: {reviews}. Name the one with the highest rating, and give only its company name and rating in one short sentence.")
    print(answer)
```