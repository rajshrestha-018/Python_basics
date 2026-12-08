
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy.stats import skew, kurtosis

# # Latency data
# latency = np.array([
#     24, 31, 72, 45, 27, 96, 35, 52,
#     29, 64, 41, 38, 81, 31, 48, 22,
#     118, 57, 42, 69, 26, 44, 33, 205
# ])

# # Median-of-halves quartile method
# def quartiles(data):
#     data = np.sort(data)
#     n = len(data)
#     lower = data[:n//2]
#     upper = data[(n+1)//2:]
#     return np.median(lower), np.median(upper)

# q1, q3 = quartiles(latency)

# # Descriptive statistics
# print("Mean:", round(np.mean(latency), 2))
# print("Median:", round(np.median(latency), 2))
# print("Sample SD:", round(np.std(latency, ddof=1), 2))
# print("Q1:", round(q1, 2))
# print("Q3:", round(q3, 2))
# print("Skewness:", round(skew(latency, bias=False), 2))
# print("Excess Kurtosis:",
#       round(kurtosis(latency, fisher=True, bias=False), 2))

# # Group data by architecture
# cnn = np.array([24, 31, 27, 35, 29, 22, 42, 26, 31, 38, 33])
# hybrid = np.array([45, 52, 41, 48, 57, 44])
# transformer = np.array([72, 96, 64, 81, 118, 69, 205])

# # Calculate box plot statistics
# def box_stats(data):
#     data = np.sort(data)
#     n = len(data)
#     q1, q3 = quartiles(data)
#     median = np.median(data)
#     iqr = q3 - q1

#     lower_fence = q1 - 1.5 * iqr
#     upper_fence = q3 + 1.5 * iqr

#     whisker_low = np.min(data[data >= lower_fence])
#     whisker_high = np.max(data[data <= upper_fence])

#     outliers = data[(data < lower_fence) |
#                     (data > upper_fence)]

#     return {
#         'label': '',
#         'whislo': whisker_low,
#         'q1': q1,
#         'med': median,
#         'q3': q3,
#         'whishi': whisker_high,
#         'fliers': outliers
#     }

# stats = [
#     box_stats(cnn),
#     box_stats(hybrid),
#     box_stats(transformer)
# ]

# # Draw box plot
# plt.bxp(stats, labels=['CNN', 'Hybrid', 'Transformer'])
# plt.title('Box Plot of Latency by Architecture')
# plt.xlabel('Architecture')
# plt.ylabel('Latency (ms)')
# plt.grid(axis='y')
# plt.show()
