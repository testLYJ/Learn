import os

import numpy as np
import pandas as pd

def compare(df1,df2,common_columns):
    # 找出 df1 中的行在 df2 中没有对应的行，插入空行
    sorted_df2 = pd.DataFrame(columns=df2.columns)  # 创建一个空的 DataFrame，用于存放最终结果
    df2_set = set(df2[common_columns].itertuples(index=False, name=None))  # 将 df2 的行转换为元组集合
    df1_set = set(df1[common_columns].itertuples(index=False, name=None))  # 将 df1 的行转换为元组集合
    df2_extra = df2_set - df1_set  # 找出 df2 中不在 df1 中的行

    # 创建一个映射，用于快速查找 df2 中的行
    df2_map = {tuple(row[common_columns]): row for _, row in df2.iterrows()}

    for index, row in df1.iterrows():
        row_tuple = tuple(row[common_columns])  # 只比较指定的列
        if row_tuple in df2_set:
            # 如果 df1 的行在 df2 中存在，则将该行加入到 sorted_df2 中
            sorted_df2 = pd.concat([sorted_df2, df2_map[row_tuple].to_frame().T], ignore_index=True)
        else:
            # 如果 df1 的行在 df2 中不存在，则插入一个空行
            sorted_df2 = pd.concat([sorted_df2, pd.DataFrame([np.nan] * len(df2.columns)).T.reindex(columns=df2.columns)], ignore_index=True)

    # 将 df2 中不在 df1 中的行追加到 sorted_df2 的末尾
    df2_extra_df = pd.DataFrame(list(df2_extra), columns=common_columns)
    df2_extra_df = df2_extra_df.merge(df2, on=common_columns, how='left')  # 保留 df2 的所有列
    sorted_df2 = pd.concat([sorted_df2, df2_extra_df], ignore_index=True)

    # 打印结果
    sorted_df2.to_excel('sa.xlsx',index=False)


def main():
    # 获取所有工作表的名称
    xls = pd.ExcelFile(exp_file)
    sheet_names = xls.sheet_names
    file_list = os.listdir(act_path)
    file_list = [os.path.join(act_path, f) for f in file_list if os.path.isfile(os.path.join(act_path, f))]

    for sheet_name in sheet_names:
        for f in file_list:
            if '名寄' in sheet_name and 's_togo.t_nayose_result' in f:
                df_exp = pd.read_excel(exp_file, sheet_name=sheet_name,dtype=str).dropna(how='all').dropna(axis=1, how='all')
                df_act = pd.read_csv(f,dtype=str).dropna(how='all').dropna(axis=1, how='all').fillna('')
                new_header = df_exp.iloc[0]  # 第二行作为表头
                df_exp = df_exp[3:]  # 剩余部分作为数据
                df_exp.columns = new_header  # 设置新表头
                print(df_exp.columns)
                # 将 df_exp 的列名转换为小写
                df_exp.columns = df_exp.columns.str.lower()
                df_exp = df_exp.fillna('').reset_index(drop=True)
                # 定义排序的字段
                # ,"yu_id","incoming_date"
                common_columns = ["customer_id","customer_code","koza_kigo_no","nayose_kind","process_kind"]
                compare(df_exp,df_act,common_columns)




            elif '同意' in sheet_name and 's_togo.t_agree_master_group' in f:
                pass
            elif 'グレーゾーン' in sheet_name and 's_togo.t_grayzone_result_master' in f:
                pass


if __name__ == '__main__':
    # 期待结果文件名
    exp_file = '10月内部結合テスト期待結果_メンテナンス.xlsx'
    # 实际结果文件目录
    act_path = 'メンテナンス-selected/'
    main()
