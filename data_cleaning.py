def clean_heartrate_data(data: list) -> tuple:
    """
    Clean raw heart-rate data by removing malformed or impossible values.
    """

    cleaned_data = []
    removed_values = [] 

    for value in data:
        value = value.strip() #removes extra spaces and newline characters.
        if value.isdigit(): #checks if value is an integer.
            cleaned_data.append(int(value))
        else:
            removed_values.append(value) 
    return cleaned_data, removed_values