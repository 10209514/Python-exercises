# Assign data
T_f = 46

# Convert Fahrenheit to Celsius
T_c = 5 * (T_f - 32) / 9

# Print result
print(T_c)

# Test
import math
assert math.isclose(T_c, 7.777777777777778)
#output
7.777777777777778