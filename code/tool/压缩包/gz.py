import os
import gzip
import pandas as pd

from tool.压缩包.zip import output_directory


def gz_to_csv(input_directory, output_directory='./output/'):
    # 确保输出目录存在
    os.makedirs(output_directory, exist_ok=True)

    # 遍历输入目录中的所有 .gz 文件
    for filename in os.listdir(input_directory):
        if filename.endswith('.gz'):
            # 构建完整的文件路径
            gz_file_path = os.path.join(input_directory, filename)

            # 检查文件大小是否为 0
            if os.path.getsize(gz_file_path) == 0:
                print(f"Skipping empty file: {gz_file_path}")
                continue  # 跳过当前文件，继续处理下一个文件

            # 构建输出的 .csv 文件路径
            csv_file_path = os.path.join(output_directory, filename[:-3])  # 替换 .gz 为 .csv

            # 打开 .gz 文件
            with gzip.open(gz_file_path, 'rt', encoding='UTF-8') as gz_file:  # 'rt' 表示以文本模式读取
                # 使用 pandas 读取文件内容
                try:
                    df = pd.read_csv(gz_file,dtype=str,header=None)
                except pd.errors.EmptyDataError:
                    print(f"Skipping empty file: {gz_file_path}")
                    continue  # 如果文件内容为空，跳过当前文件

                # 保存为 .csv 文件
                df.to_csv(csv_file_path, index=False, header=False)

            print(f"Converted {gz_file_path} to {csv_file_path}")

if __name__ == '__main__':
    # 指定包含 .gz 文件的目录
    input_directory = 'C:/Users/Administrator/Box/外部共有/50_DB構築チーム/02_成果物/04_テスト/03_内部結合テスト仕様書兼結果報告書/10_10月向け/2_1_新シナリオ/9_郵政カラム値なしの不具合対応/内部結合テスト/03_出力ファイル/temp'
    output_directory = 'C:/Users/Administrator/Box/外部共有/50_DB構築チーム/02_成果物/04_テスト/03_内部結合テスト仕様書兼結果報告書/10_10月向け/2_1_新シナリオ/9_郵政カラム値なしの不具合対応/内部結合テスト/03_出力ファイル/temp/csv/'
    gz_to_csv(input_directory,output_directory)
