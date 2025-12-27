import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False    # 用来正常显示负号
plt.rcParams['mathtext.fontset'] = 'stix'  # 设置数学公式字体

plt.figure(figsize=(7,5))
#矩阵索引与列表索引用法相似--a[A][B]/a[A,B](矩阵a中A行B列对应数),a[:,B]返回第B列的所有数（求行同列），a[A,B:C]-返回第A行第B列到第C列的值
'''
files = ['D:\\桌面\\红外\\水zif.CSV', 'D:\\桌面\\红外\\ZIF-8.CSV', 'D:\\桌面\\红外\\MQZIF-8.CSV', 'D:\\桌面\\红外\\油zif-2.CSV']
labels = ['水ZIF-8', 'ZIF-8', '成功ZIF-8', '油ZIF-8']
'''
files=[]
labels=[]
offset = 80             # 下错
i=1
j=1
while i:
    files.append(input("请输入红外数据位置： ").strip('"').replace('\\', '/'))
    labels.append(input("请输入数据对应标题： "))
    i=int(input('还需输入请输入1否则输入0： '))
max1=[]
k=0
for i, (f, lb) in enumerate(zip(files, labels)):
    df = pd.read_csv(f)
    y = df.iloc[:, 1] + i*offset          # 关键：加偏移
    plt.plot(df.iloc[:, 0], y, lw=1.0, label=lb)
    k+=1
    max1.append(df.iloc[:,1].max())
plt.legend(frameon=False, fontsize=8)

while j:
    peak=int(input('请输入峰位置： '))
    plt.plot([peak, peak ], [0, max1[-1]+(k-1)*offset+20], 'k--', linewidth=0.8)
    if peak-800>=0:
        plt.text(peak, max1[-1] + (k - 1) * offset + 20, fr'${peak}$',
                 # LaTeX符号：\mu(μ), \sigma_i(σᵢ), \alpha_t(αₜ);\ 表示空格（LaTeX中空格需要转义）
                 fontdict={'size': 16, 'color': 'b'})  ## 字体属性字典
    else:
        plt.annotate(fr'${peak}$',  # 使用LaTeX格式的数学公式
                     xy=(peak,max1[-1]+(k-1)*offset ),  # 箭头指向的坐标点
                     xytext=(-30, +10),  # 文本相对于xy点的偏移量（像素）
                     textcoords='offset points',  # 文本坐标使用偏移点
                     fontsize=16,  # 字体大小
                     color='blue',
                     arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=.2')  # 箭头样式
                     )
    j=int(input('还需标峰请输入1否则输入0'))

plt.xlim(4000, 400)
plt.ylim(-5, 100 + offset*(len(files)-1))
plt.xlabel('Wavenumber (cm$^{-1}$)', fontsize=20)
plt.ylabel('Transmittance (%) ', fontsize=20)
plt.yticks(())#隐藏y轴刻度
plt.show()
