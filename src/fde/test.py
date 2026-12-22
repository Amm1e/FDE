
def final_price(raw_price: str|None , raw_quantity: str, raw_discount:str) -> float:
    
    if raw_price == None: raise ValueError("cannot be none")
    raw_price = float(raw_price)       
    raw_quatity= int(raw_quantity)
    final_price = raw_price *raw_quantity - raw_discount
    if not final_price:
        

    