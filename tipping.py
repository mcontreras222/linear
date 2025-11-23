import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.stats import norm
from fitting_functions import *

data = np.loadtxt("tips.csv", delimiter=",", dtype=str)

bills = data[1:,0].astype(np.float32)
tips = data[1:,1].astype(np.float32)

print("bills = ", bills)

print("tips = ", tips)

params, params_cov = scipy.optimize.curve_fit(linear, bills, tips)
slope = params[0]
intercept = params[1]


print_equation(slope,intercept,'$','$')
#output: The equation of the line is: y = 0.18221473225479526 $/$ x - 0.2922674195625899 $


plt.figure()
plt.scatter(bills, tips, label='Bills,Tips')
plt.plot(bills, linear(bills, slope, intercept),label='Linear Fit')
plt.legend(loc='best')
plt.xlabel("Bills")
plt.ylabel("Tips")
plt.show()

#step 5
pTips = data[1:,6].astype(np.float32)

print("PctTips = ", pTips)

params, params_cov = scipy.optimize.curve_fit(linear, bills, pTips)
slope = params[0]
intercept = params[1]


print_equation(slope,intercept,'$','%')
#output: The equation of the line is: y = 0.048812434558746176 %/$ x + 15.50964823806931 %


plt.figure()
plt.scatter(bills, pTips, label='Bills,Tip Percentages')
plt.plot(bills, linear(bills, slope, intercept),label='Linear Fit')
plt.legend(loc='best')
plt.xlabel("Bills")
plt.ylabel("PctTips")
plt.show()
