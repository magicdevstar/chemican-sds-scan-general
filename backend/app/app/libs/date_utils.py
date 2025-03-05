from datetime import datetime  

def format_date(value):  
    if value is None:  
        return ""  
    if isinstance(value, datetime):  
        return value.strftime("%Y-%m-%d")  
    return value  

def parse_date(value):  
    if value is None or value == "":
        return None
    if isinstance(value, str):  
        for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%m/%d/%Y"):  # Add more formats as needed  
            try:  
                parsed_date = datetime.strptime(value, fmt)  
                return parsed_date.date()  
            except ValueError:  
                continue  
        raise ValueError(f"Unable to parse date string: {value}")  
    else:  
        raise TypeError("The input must be a string") 