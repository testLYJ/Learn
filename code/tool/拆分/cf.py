import os

import pandas as pd
import numpy as np
# 定义一个函数来检查倒数第 5 位字符
def check_last_5th_char_agree(row):
    for col in [1, 2, 3]:  # 检查前三个字段
        if pd.notna(row[col]) and len(row[col]) >= 5:
            if row[col][-5] == '2':
                return 'group_2'
            elif row[col][-5] == '3':
                return 'group_3'
    return 'other'  # 如果不符合条件，归为其他组
def check_last_5th_char(row):
    for col in [0, 1, 2]:  # 检查前三个字段
        if pd.notna(row[col]) and len(row[col]) >= 5:
            if row[col][-5] == '2':
                return 'group_2'
            elif row[col][-5] == '3':
                return 'group_3'
    return 'other'  # 如果不符合条件，归为其他组
def cf(file, output_directory):
    file_list = os.listdir(file)
    file_list = [os.path.join(file, filel) for filel in file_list]
    for file in file_list:
        df = pd.read_csv(file,dtype=str,header=None)
        if 'agree_master' in file:
            # 应用函数并创建新列
            df['group'] = df.apply(check_last_5th_char_agree, axis=1)
        else:
            df['group'] = df.apply(check_last_5th_char, axis=1)
        # 分组
        df_group_2 = df[df['group'] == 'group_2'].drop(columns=['group'])
        df_group_3 = df[df['group'] == 'group_3'].drop(columns=['group'])
        df_group_o = df[df['group'] == 'other'].drop(columns=['group'])

        # 输出结果

        df_group_2.to_csv(output_directory + f'/{file.split("/")[-1].split("_000")[0]}_group_2.csv',index=False,header=False)
        df_group_3.to_csv(output_directory + f'/{file.split("/")[-1].split("_000")[0]}_group_3.csv',index=False,header=False)
        df_group_o.to_csv(output_directory + f'/{file.split("/")[-1].split("_000")[0]}_group_other.csv',index=False,header=False)

if __name__ == '__main__':
    file = './data/'
    output = './output'
    cf(file, output)
