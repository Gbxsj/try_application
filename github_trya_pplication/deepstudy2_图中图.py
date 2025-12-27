import pandas as pd
import matplotlib.pyplot as plt
path=input('请输入吸附数据位置： ').strip('"').replace('\\', '/')
data=pd.read_excel(path)
x1=data['Wavelength']
y1=data['Absorbance']
fig=plt.figure()
left,bottom,width,height=0.1,0.1,0.8,0.8
ax1=fig.add_axes([left,bottom,width,height])
ax1.plot(data['Wavelength'],data['Absorbance'],color='b',linewidth=2.5)
ax1.set_xlabel('Wavelength')
ax1.set_ylabel('Absorbance')
ax1.set_title('US')
left,bottom,width,height=0.6,0.6,0.25,0.25
ax2=fig.add_axes([left,bottom,width,height])
zoom_x_min = 200  # 截取的起始波长
zoom_x_max = 230  # 截取的结束波长

# 找到对应的y轴范围
zoom_data = data[(data['Wavelength'] >= zoom_x_min) & (data['Wavelength'] <= zoom_x_max)]
zoom_y_min = zoom_data['Absorbance'].min() * 0.9  # 留一点边距
zoom_y_max = zoom_data['Absorbance'].max() * 1.1  # 留一点边距
ax2.plot(zoom_data['Wavelength'],zoom_data['Absorbance'],color='b',linewidth=1.5)
plt.sca(ax2)
ax2.set_xticks(())
ax2.set_yticks(())
plt.show()