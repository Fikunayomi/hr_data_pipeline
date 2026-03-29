from data_cleaning import clean_heartrate_data
from statistical import average, median, range
import statistics as stats
        

def run(file: str):
    """
    Process heart rate data from the a file by cleaning and
    calculating summary statistics. Print out final values.

    Args:
        filename (str): The path to the data file (e.g., 'data/phase0.txt').

    Returns:
        float, float, float: You will return the average, median, and range.
    """
    data = []

    # open file using file I/O and read it into the `data` list
    file_data = open(file)
    for line in file_data:
        data.append(line)

    # Use `clean_heartrate_data` to clean the data and remove invalid entries
    cleaned_list, removed_values = clean_heartrate_data(data)

    # calculate the average, median, and range of this file using the functions you've wrote
    avg_of_data = average(cleaned_list)
    median_of_data = median(cleaned_list)
    range_of_data = range(cleaned_list)
    variance_of_data = round(stats.variance(cleaned_list), 2)

    # print out your data quality measure to the console
    print (f"file: {file}")
    print(f"Cleaned data: {cleaned_list}\nRemoved values: {removed_values}")

    # print out your descriptive statistics to the console
    print(f"Average heart rate: {avg_of_data:.2f}")
    print(f"Median heart rate: {median_of_data:.2f}")
    print(f"Range of heart rate: {range_of_data:.2f}")
    print(f"Variance of heart rate: {variance_of_data:.2f}\n")


if __name__ == "__main__":
    run("data/phase0.txt")
    run("data/phase1.txt")
    run("data/phase2.txt")
    run("data/phase3.txt")