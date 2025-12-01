INVENTORY = {
    "super widget": 10,
    "mega gadget": 50,
    "premium widget": 100
}

def match_product(user_query: str):
    q = user_query.lower()

    # match based on keyword
    for name, price in INVENTORY.items():
        if name in q:
            return [{"name": name.title(), "price": price}], "Product found."

    # match based on budget
    import re
    budget = re.findall(r'\$([0-9]+)', q)
    if budget:
        budget = int(budget[0])
        affordable = [{"name": n.title(), "price": p} for n, p in INVENTORY.items() if p <= budget]
        if affordable:
            return affordable, f"You can afford {len(affordable)} item(s)."

    return [], "Sorry, we don't have that product."
