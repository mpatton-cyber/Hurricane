import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.stats import norm
from fitting_functions import *
import seaborn as sns


data=np.loadtxt("hurricane.csv", delimiter=",", dtype=str, encoding='utf')
pressure_ls=[float(i) for i in data[1:,1]]
wind_ls=[float(i) for i in data[1:, 2]]
assert pascals(5)==500
assert round(velocity(150))==77
pressure=[pascals(i) for i in pressure_ls]
wind=[velocity(i) for i in wind_ls]
time=np.linspace(0,168,29)
color_ls=[storm_label(i) for i in data[1:,3]]
sns.scatterplot(x=time, y=wind)
ax=sns.scatterplot(x=time, y=wind, hue=color_ls)
ax.set(xlabel= "Hours", ylabel="Wind speed (m/s)")
plt.show()
sns.scatterplot(x=time, y=pressure)
ax=sns.scatterplot(x=time, y=pressure, hue=color_ls)
ax.set(xlabel= "Hours", ylabel="Pressure (Pascals)")
plt.show()
       



