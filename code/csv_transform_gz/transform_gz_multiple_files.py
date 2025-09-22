import csv
import gzip
import os
import shutil
import pandas as pd
import argparse

file = {
"属性情報（お客さま情報）": "zokusei_yyyymmdd_nn.gz",
"属性情報（お客さまINDEX）": "zokusei_index_yyyymmdd_nn.gz",
"契約情報（基本契約内容）": "keiyaku_yyyymmdd_nn.gz",
"契約情報（明細_特約契約内容）": "tokuyaku_yyyymmdd_nn.gz",
"契約情報（明細_その他受取人）": "kankeisha_yyyymmdd_nn.gz",
"契約情報（明細_生存保険金）": "insurance_yyyymmdd_nn.gz",
"契約情報（明細_復活内容）": "reborn_yyyymmdd_nn.gz",
"契約情報（明細_転換前・更新前特約内容）": "before_tokuyaku_yyyymmdd_nn.gz",
"契約情報（住所マスタ）": "address_yyyymmdd_nn.gz",
"契約情報（郵便局内容）": "post_yyyymmdd_nn.gz",
"契約情報(契約種類マスタ)": "keiyaku_kind_yyyymmdd_nn.gz",
"契約情報(特約種類マスタ）": "tokuyaku_kind_yyyymmdd_nn.gz",
"契約情報(金融機関マスタ)": "kinyu_agency_yyyymmdd_nn.gz",

"かんぽ・一時取込用お客さま情報": "zokusei_yyyymmdd_nn.gz",
"かんぽ・一時取込用お客さまINDEX情報": "zokusei_index_yyyymmdd_nn.gz",
"かんぽ・一時取込用基本契約内容情報": "keiyaku_yyyymmdd_nn.gz",
"かんぽ・一時取込用明細_特約契約内容情報": "tokuyaku_yyyymmdd_nn.gz",
"かんぽ・一時取込用明細_その他受取人情報": "kankeisha_yyyymmdd_nn.gz",
"かんぽ・一時取込用明細_生存保険金情報": "insurance_yyyymmdd_nn.gz",
"かんぽ・一時取込用明細_復活内容情報": "reborn_yyyymmdd_nn.gz",
"かんぽ・一時取込用明細_転換前・更新前特約内容情報": "before_tokuyaku_yyyymmdd_nn.gz",
"かんぽ・一時取込用住所マスタ情報": "address_yyyymmdd_nn.gz",
"かんぽ・一時取込用郵便局内容情報": "post_yyyymmdd_nn.gz",
"かんぽ・一時取込用契約種類マスタ情報": "keiyaku_kind_yyyymmdd_nn.gz",
"かんぽ・一時取込用特約種類マスタ情報": "tokuyaku_kind_yyyymmdd_nn.gz",
"かんぽ・一時取込用金融機関マスタ情報": "kinyu_agency_yyyymmdd_nn.gz",
"かんぽ・一時取込用同意情報": "agree_yyyymmdd_nn.gz",


"お客さま情報": "zokusei_yyyymmdd_nn.gz",
"お客さまINDEX": "zokusei_index_yyyymmdd_nn.gz",
"基本契約内容": "keiyaku_yyyymmdd_nn.gz",
"明細_特約契約内容": "tokuyaku_yyyymmdd_nn.gz",
"明細_その他受取人": "kankeisha_yyyymmdd_nn.gz",
"明細_生存保険金": "insurance_yyyymmdd_nn.gz",
"明細_復活内容": "reborn_yyyymmdd_nn.gz",
"明細_転換前・更新前特約内容": "before_tokuyaku_yyyymmdd_nn.gz",
"住所マスタ": "address_yyyymmdd_nn.gz",
"郵便局内容": "post_yyyymmdd_nn.gz",
"契約種類マスタ": "keiyaku_kind_yyyymmdd_nn.gz",
"特約種類マスタ": "tokuyaku_kind_yyyymmdd_nn.gz",
"金融機関マスタ": "kinyu_agency_yyyymmdd_nn.gz",
"同意情報": "agree_yyyymmdd_nn.gz",
}
count = {}
i = 0

def gz_file_name(name,incoming_date):
    for key in file.keys():
        if key in name and '.gz' in file[key]:
            if key in count:
                count[key] = count[key] + 1
            else:
                count[key] = i
            return file[key].replace('yyyymmdd',incoming_date).replace('nn',"{:02d}".format(count.get(key))).split('.gz')[0]

def multiple_files(file_path, incoming_date):
    if os.path.isfile(file_path):
        file_list = [file_path]
    elif isinstance(file_path, list):
        file_list = file_path
    else:
        file_list = os.listdir(file_path)
        file_list = [os.path.join(file_path, file) for file in file_list]
    all_csv_file = []
    if not os.path.exists('./output/csv/'):
        os.makedirs('./output/csv/', exist_ok=True)
    for input_file in file_list:
        file_name = os.path.basename(input_file).split('.')[0]
        print(file_name)
        df = pd.read_excel(input_file,dtype=str)
        output_file = f'./output/csv/{gz_file_name(file_name,incoming_date)}.csv'

        for col in df.columns:
            df[col] = df[col].apply(lambda x: f'"{str(x).replace('"','""')}"' if pd.notna(x) and 'Unnamed' not in str(col) else x)
            df[col] = df[col].apply(lambda x: f'"{""}"' if (pd.isna(x) or x == 'nan') and 'Unnamed' not in str(col) else x)

        df.to_csv(output_file, index=False, quoting=csv.QUOTE_NONE, escapechar='\\',header=False)
        all_csv_file.append(output_file)
    to_gz(all_csv_file)


def to_gz(input_path):
    if not os.path.exists('./output/gz/'):
        os.makedirs('./output/gz/', exist_ok=True)
    for input_file in input_path:
        outout_file = './output/gz/' + input_file.split('/')[-1].split('.')[0]+'.gz'
        # 打开 CSV 文件并压缩为 GZ 文件
        with open(input_file, 'rb') as f_in:
            with gzip.open(outout_file, 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

        print(f"CSV 文件已成功压缩为 {outout_file}")


def main():
    # 创建 ArgumentParser 对象
    parser = argparse.ArgumentParser(description="处理文件和日期的程序")
    # 添加文件路径参数
    parser.add_argument("file_path", type=str, help="文件路径")
    # 添加日期参数
    parser.add_argument("date", type=str, help="日期，格式为 YYYYMMDD")

    # 解析命令行参数
    args = parser.parse_args()
    # 调用处理数据的函数
    multiple_files(args.file_path, args.date)


if __name__ == "__main__":
    main()
