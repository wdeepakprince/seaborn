# importing packages 
import matplotlib.pyplot as plt
import seaborn as sns 

# loading dataset - iris is inbuilt dataset
data = sns.load_dataset("iris") 

# draw lineplot 
sns.lineplot(x="sepal_length", y="sepal_width", data=data) 

# setting the title using Matplotlib
plt.title('Title using Matplotlib Function')

plt.show()
