import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False    # 用来正常显示负号
plt.rcParams['mathtext.fontset'] = 'stix'  # 设置数学公式字体
path=input('请输入吸附数据位置： ').strip('"').replace('\\', '/')
data=pd.read_excel(path)
print(data)
plt.figure()
max_index=np.argmax(data.iloc[28:91,6])#df.iloc[:, 0]
print(data.iloc[28:91,6])
data1_X=data.iloc[28:91,6]
data1_y=data.iloc[28:91,8]
#矩阵索引与列表索引用法相似--a[A][B]/a[A,B](矩阵a中A行B列对应数),a[:,B]返回第B列的所有数（求行同列），a[A,B:C]-返回第A行第B列到第C列的值
absorbance_data_x=data1_X[:max_index+1]
desorption_data_x=data1_X[max_index:]
absorbance_data_y=data1_y[:max_index+1]
desorption_data_y=data1_y[max_index:]
print(absorbance_data_x)
print(desorption_data_x)
print(absorbance_data_y)
print(desorption_data_y)
surface=data.iloc[32,1]
print(np.argmax(data.iloc[29:91,141]))

everage_pore=data.iloc[29+np.argmax(data.iloc[29:91,141]),140]

print("该材料比表面积为："+surface)
print("该材料平均孔径为："+str(everage_pore)+'Å')
plt.plot(absorbance_data_x,absorbance_data_y,'s-'#图中点为方块形状，‘o-’为圆点
         ,label='Absorbance',color='b',linewidth=1.0)
plt.plot(desorption_data_x,desorption_data_y,'o-',label='Desorption',color='pink',linewidth='1.0')
plt.legend()
plt.xlabel('Relative Pressure (P/Po)')
plt.ylabel('Quantity Adsorbed ($\mathrm{cm³/g }$STP)')
plt.title('吸脱附曲线')

plt.show()
