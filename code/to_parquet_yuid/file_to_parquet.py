import pandas as pd
import os
import uuid
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

# 显示所有行
pd.set_option('display.max_rows', None)
# 显示所有列
pd.set_option('display.max_columns', None)
# 设置每个单元格内容显示的最大宽度（None 表示不限制）
pd.set_option('display.max_colwidth', None)
# 设置控制台总宽度（None 表示自动，不会强制换行）
pd.set_option('display.width', None)

# jpapp_post_offices_dtype_mapping = {}
# jpid_user_address_dtype_mapping = {}
# jpid_user_base_v4_dtype_mapping = {}
# jpid_user_cross_sell_agreement_v2_dtype_mapping = {}
# jpid_user_login_v3_dtype_mapping = {}
# jpid_user_office_dtype_mapping = {}
# jpid_user_relationship_dtype_mapping = {}
# jpid_user_workplace_dtype_mapping = {}
# jppoint_family_members_dtype_mapping = {}

# dtype_mappings = {
#     "jpapp_post_offices": jpapp_post_offices_dtype_mapping,
#     "jpid_user_address": jpid_user_address_dtype_mapping,
#     "jpid_user_base_v4": jpid_user_base_v4_dtype_mapping,
#     "jpid_user_cross_sell_agreement_v2": jpid_user_cross_sell_agreement_v2_dtype_mapping,
#     "jpid_user_login_v3": jpid_user_login_v3_dtype_mapping,
#     "jpid_user_office": jpid_user_office_dtype_mapping,
#     "jpid_user_relationship": jpid_user_relationship_dtype_mapping,
#     "jpid_user_workplace": jpid_user_workplace_dtype_mapping,
#     "jppoint_family_members": jppoint_family_members_dtype_mapping
# }

# 生成文件名
def generate_aws_style_parquet_name():
    # 生成随机的 UUID
    random_uuid = uuid.uuid4()
    # 格式化为 16 位的十六进制字符串
    random_part = random_uuid.hex[:16]
    # 构造文件名
    file_name = f"run-{random_part}-port-block-0-r-00000-snappy.parquet"
    return file_name
def generate_parquet_file(floder,incoming_date):
    lista = {
        "jpid_user_login_v3": "Login",
        "jpid_user_base_v4": "会員属性",
        "jpid_user_relationship": "会員続柄",
        "jpid_user_office": "気に入れ郵便局",
        "jpid_user_workplace": "勤め先",
        "jpid_user_address": "住所",
        "jpid_user_cross_sell_agreement_v2": "同意情報",
    }
    file_list = os.listdir(floder)
    for file in file_list:
        csv_file = file

        # if dtype_mappings[csv_file] == {}:
        #     continue
        # 读取现有的 Parquet 文件

        print("csv_file --->>> ", csv_file)
        f = './output/yusei/' + file + '/' + incoming_date + '/'
        if not os.path.exists(f):
            os.makedirs(f)
        file = floder + file
        print("file --->>> ", file)
        # 读取 CSV 文件
        # df = pd.read_csv(file, header=None, dtype=pd.StringDtype())  # 如果没有表头，使用 header=None
        df = pd.read_csv(file, header=None, dtype=str)  # 如果没有表头，使用 header=None
        # df = pd.read_csv(file, header=None, dtype=dtype_mappings[csv_file])  # 如果没有表头，使用 header=None

        if csv_file == "jpid_user_base_v4":
            df.iloc[:, 8] = pd.to_datetime(df.iloc[:, 8])
            df.iloc[:, 9] = df.iloc[:, 9].astype(int)
            df.iloc[:, 10] = df.iloc[:, 10].astype(int)
            df.iloc[:, 13] = df.iloc[:, 13].astype(int)
            df.iloc[:, 14] = pd.to_datetime(df.iloc[:, 14], errors='coerce')
            df.iloc[:, 15] = pd.to_datetime(df.iloc[:, 15], errors='coerce')
            df.iloc[:, 16] = pd.to_datetime(df.iloc[:, 16], errors='coerce')
            df.iloc[:, 17] = pd.to_datetime(df.iloc[:, 17], errors='coerce')
            df.iloc[:, 19] = pd.to_datetime(df.iloc[:, 19], errors='coerce')
        elif csv_file == "jpid_user_address":
            df.iloc[:, 7] = pd.to_datetime(df.iloc[:, 7], errors='coerce')
            df.iloc[:, 8] = pd.to_datetime(df.iloc[:, 8], errors='coerce')
        elif csv_file == "jpid_user_workplace":
            df.iloc[:, 12] = pd.to_datetime(df.iloc[:, 12], errors='coerce')
            df.iloc[:, 13] = pd.to_datetime(df.iloc[:, 13], errors='coerce')
        elif csv_file == "jpid_user_office":
            df.iloc[:, 0] = df.iloc[:, 0].astype(int)
            df.iloc[:, 2] = pd.to_datetime(df.iloc[:, 2], errors='coerce')
            df.iloc[:, 3] = pd.to_datetime(df.iloc[:, 3], errors='coerce')
        elif csv_file == "jpid_user_relationship":
            df.iloc[:, 4] = pd.to_datetime(df.iloc[:, 4], errors='coerce')
            df.iloc[:, 5] = pd.to_datetime(df.iloc[:, 5], errors='coerce')
        elif csv_file == "jpid_user_login_v3":
            # df.iloc[:, 2] = df.iloc[:, 2].astype(int)
            df.iloc[:, 2] = df.iloc[:, 2].replace("", np.nan)
            df.iloc[:, 2] = df.iloc[:, 2].astype('Int64')
            df.iloc[:, 4] = pd.to_datetime(df.iloc[:, 4], errors='coerce')
            df.iloc[:, 6] = df.iloc[:, 6].astype(int)
            df.iloc[:, 7] = pd.to_datetime(df.iloc[:, 7], errors='coerce')
            df.iloc[:, 8] = pd.to_datetime(df.iloc[:, 8], errors='coerce')

        # ===>>>
        # 遍历每一列
        # for col in df.columns:
        #     # 检查列是否不为空（即存在至少一个非空值）
        #     if not df[col].isna().all():
        #         # 尝试将列转换为datetime64类型
        #         try:
        #             # 使用to_datetime转换，errors='coerce'会将无法转换的值设为NaT
        #             converted = pd.to_datetime(df[col], errors='coerce')
        #             # 检查是否有至少一个值成功转换（不是NaT）
        #             if not converted.isna().all():
        #                 # 如果有可转换的值，则更新该列
        #                 df[col] = converted
        #                 print(f"列 {col} 已转换为datetime64类型")
        #         except Exception as e:
        #             # 转换失败时不做处理，保持原字符串类型
        #             print(f"列 {col} 转换为datetime64类型失败: {e}")

        # ===>>>

        if file.split('/')[-1] in ['jppoint_family_members','jpapp_post_offices']:
            df.to_csv(f + ('family_members.csv-export.part_00000' if file.split('/')[-1] in 'jppoint_family_members' else 'ALL.post_offices.csv.part_00000'), index=False,header=False)
            continue
        parquet_file_path = f'./parquet/{lista[csv_file]}.parquet'
        parquet_file = pq.ParquetFile(parquet_file_path)
        # 将 ParquetSchema 转换为 pyarrow.lib.Schema
        schema = parquet_file.schema.to_arrow_schema()
        # 确保 CSV 数据的列名与 Parquet 文件的列名一致
        df = df.rename(columns={csv_column: parquet_column for csv_column, parquet_column in zip(df.columns, schema.names)})
        table = pa.Table.from_pandas(df, schema=schema)

        # 写入 Parquet 文件
        pq.write_table(table, f + generate_aws_style_parquet_name())

        # # 保存为 Parquet 文件
        # print("df.dtypes --->>> ", df.dtypes)
        # df.to_parquet(f + generate_aws_style_parquet_name(), index=False)

if __name__ == '__main__':
    # 转换为parquet的csv路径
    floder = './csv/'
    incoming_date = '2025-07-15'
    generate_parquet_file(floder,incoming_date)
