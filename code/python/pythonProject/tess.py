import pandas as pd


def extract_data():
    source_file = r'D:\test\source_data.csv'
    tmp_file = r'D:\test\tmp_data.csv'
    df = pd.read_csv(source_file)
    df.to_csv(tmp_file, index=False)

    # 2.Transform（转换数据）


def transform_data():
    tmp_file = r'D:\test\source_data.csv'
    df = pd.read_csv(tmp_file)

    # 删除userId

    if 'is_last' in df.columns:
        df = df.drop(columns=['is_last'])

    # 将 title 列转换为大写
    df['jira_key'] = df['jira_key'].str.upper()

    # 截断body列的前4个
    # df['week_id'] = ['week_id'].str[:4]

    # 3. Load: 保存转换后的数据到新的 CSV 文件


def load_data():
    tmp_file = r'D:\test\tmp_data.csv'
    result_file = r'D:\test\result_data.csv'
    df = pd.read_csv(tmp_file)
    df.to_csv(result_file, index=False)


extract_data()
transform_data()
load_data()