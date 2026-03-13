import math

# Assign data to variables
principal = 172000
boe_rate = 2.25
rate_above = 1.49

# Total annual rate
total_rate = (boe_rate + rate_above) / 100

# Monthly interest
interest = principal * total_rate / 12

# test
assert math.isclose(interest, 536.0666666666667)

print(interest)
#output
536.0666666666667