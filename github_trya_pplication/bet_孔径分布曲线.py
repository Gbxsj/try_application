import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False    # 用来正常显示负号
plt.rcParams['mathtext.fontset'] = 'stix'  # 设置数学公式字体
path=input('请输入孔径分布数据位置： ').strip('"').replace('\\', '/')
data=pd.read_excel(path)
print(data)
data_x=data.iloc[29:91,140]
data_y=data.iloc[29:91,141]
data_x=data_x*0.1
print(data_x)
print(data_y)#"D:\ZIF-8\测试-BET\1-ZIF-8-BET-1102.XLS"
plt.figure()
plt.plot(data_x,data_y,'s-',color='b',linewidth=2.5)
plt.xlabel('Pore Diameter ($\mathrm{\AA})$')
plt.ylabel('dV/dD Pore Volume ($\mathrm{cm³/g·Å}$)')
plt.title('孔径分布曲线')
plt.ylim(-200,1400)
plt.xlim(0.7,5)
plt.show()
