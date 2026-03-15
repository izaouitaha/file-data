import numpy as np

file = open("/Users/apple/Downloads/Loan_prediction_dataset.csv", "r")

data = np.genfromtxt(file, delimiter=",", skip_header=1)

loan_amount = data[:, 8]

mean_value = np.nanmean(loan_amount)
median_value = np.nanmedian(loan_amount)
std_value = np.nanstd(loan_amount)

print("Mean:", mean_value)
print("Median:", median_value)
print("Standard Deviation:", std_value)

file.close()