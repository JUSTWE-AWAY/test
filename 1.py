import  numpy  as  np
def  calculate_statistics(data):    
    mean = np.mean(data)
    median = np.median(data)
    std_dev = np.std(data)
    return mean, median, std_dev
data = [1, 2, 3, 4, 5]
mean, median, std_dev = calculate_statistics(data)
print(f"Mean: {mean}, Median: {median}, Standard Deviation: {std_dev}")     
#22

# This code calculates and prints the mean, median, and standard deviation of a list of numbers using numpy.