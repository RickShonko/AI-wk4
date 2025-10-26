# Python function to sort a list of dictionaries by a specific key
def sort_dicts_by_key(data, key, reverse=False):
    """
    Sorts a list of dictionaries by a specified key.

    Parameters:
    dicts (list): A list of dictionaries to be sorted.
    key (str): The key in the dictionaries to sort by.

    Returns:
    list: A new list of dictionaries sorted by the specified key.
    """
    return sorted(data, key=lambda x: x[key])

# Example usage:
if __name__ == "__main__":
    data = [
        {'name': 'Alice', 'age': 30},
        {'name': 'Bob', 'age': 25},
        {'name': 'Charlie', 'age': 35}
    ]
    sorted_data = sort_dicts_by_key(data, 'age')
    print(sorted_data)
    # Output: [{'name': 'Bob', 'age': 25}, {'name': 'Alice', 'age': 30}, {'name': 'Charlie', 'age': 35}] 

# manual implementation without using sorted()
def manual_sort_dicts_by_key(data, key, reverse=False):
    """
    Manually sorts a list of dictionaries by a specific key using bubble sort.
    """
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            try:
                if (data[j][key] > data[j + 1][key]) ^ reverse:
                    data[j], data[j + 1] = data[j + 1], data[j]
            except KeyError:
                print(f"Error: Key '{key}' not found.")
                return data
    return data
