import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
path=input('请输入吸附数据位置： ').strip('"').replace('\\', '/')
datas=pd.read_csv(path)
print(datas['Power'])
dic={}
def shushu(bottom,up):
    a = 0
    for power in datas['Power']:
        if bottom <= power <= up:
            a+=1
        else:
            pass
    return a
dic[110.5,120.5]=shushu(110.5,120.5)
dic[120.5,130.5]=shushu(120.5,130.5)
dic[130.5,140.5]=shushu(130.5,140.5)
dic[140.5,150.5]=shushu(140.5,150.5)
dic[150.5,160.5]=shushu(150.5,160.5)
dic[160.5,170.5]=shushu(160.5,170.5)
dic[170.5,180.5]=shushu(170.5,180.5)
dic[180.5,190.5]=shushu(180.5,190.5)
dic[190.5,200.5]=shushu(190.5,200.5)
dic[200.5,210.5]=shushu(200.5,210.5)
print(dic)
x=np.arange(110.5,210.5,10)
y=[dic[(start,start+10)] for start in x]
plt.bar(x,y, width=10,facecolor='#9999ff',edgecolor='white')
plt.xlim(100.5,210.5)
plt.ylim(0,30)
plt.xlabel('power')
plt.ylabel('count')
ax=plt.gca()
ax.xaxis.set_ticks_position('bottom')
ax.yaxis.set_ticks_position('left')
new_stick=np.linspace(110.5,210.5,10)
plt.xticks(new_stick)
for xi, yi in zip(x, y):
    plt.text(xi, yi + 0.1, str(yi),
             ha='center', va='bottom',
             fontsize=10, fontweight='bold')
plt.xticks(())
plt.yticks(())
plt.show()



