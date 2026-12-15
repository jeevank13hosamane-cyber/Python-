def process_numbers(numbers):
    # Write your code below
    
    filter_number=filter(lambda x:x>0,numbers)
    processed_numbers = map(lambda x:x*2 if x%2==0 else x*3,filter_number)
    return list(processed_numbers)