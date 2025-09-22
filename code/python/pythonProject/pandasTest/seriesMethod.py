import numpy as np
import pandas as pd

# 指定索引创建 Series
s = pd.Series([1, 1, 1, 1], index=['a', 'b', 'c', 'd'])
# 获取索引
index = s.index

# 获取值数组
values = s.values

# 获取描述统计信息
stats = s.describe()
# print(stats)
# 获取最大值和最小值的索引
max_index = s.idxmax()
min_index = s.idxmin()

# # 其他属性和方法
# print(s.dtype)   # 数据类型
# print(s.shape)   # 形状
# print(s.size)    # 元素个数
# print(s.head())  # 前几个元素，默认是前 5 个
# print(s.tail())  # 后几个元素，默认是后 5 个
# print(s.sum())   # 求和
# print(s.mean())  # 平均值
print(s.std())   # 标准差
# print(s.min())   # 最小值
# print(s.max())   # 最大值