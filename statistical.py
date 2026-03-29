def average(data: list) -> float:
    """
    Calculate average of a list of integers using a for-loop. Assumes data is clean.
    """
    total = 0  
    for value in data:
        total = total + value
    avg_of_data = total / len(data) # this did not stress me because we touched on it in class.
    return round(avg_of_data, 2)

def median(data: list) -> float:
    """
    arrange the list in order and find the midpoint.
    """
    sorted_data = sorted(data) #used external resource to figure out how to sort data first.
    mid = len(sorted_data) // 2
    if len(sorted_data) % 2 == 0: #checks if even length of numbers.
        median_of_data = (sorted_data[mid - 1] + sorted_data[mid]) / 2
    else:
        median_of_data = sorted_data[mid]
    return round(median_of_data, 2)

def range(data: list) -> float:
    """
    calculate the difference between the maximum and minimum values.
    """
    sorted_data = sorted(data) #used ai to figure out the command to sort data. orders in ascending order.
    range_of_data = sorted_data[-1] - sorted_data[0] #formula for range using index position.
    return round(range_of_data, 2)

def rolling_avg(data: list, k: int) -> float: 
    """
    CHALLENGE FUNCTION (Optional)
    """
    pass