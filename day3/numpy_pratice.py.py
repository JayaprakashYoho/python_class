import numpy as np
marks = np.array([[70,80,90],
                   [60,75,85],
                   [88,92,79],
                   [55,65,70]])
print("shape:",marks.shape)

print("student averages:",marks.mean(axis=1).round(2))
print("subject averages:",marks.mean(axis=0))


weights = np.array([0.3,0.3,0.4])
print("weighted scores:", np.dot(marks,weights))


