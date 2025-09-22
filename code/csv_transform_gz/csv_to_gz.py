import gzip
import os
import shutil
import argparse

def to_gz(input_path):
    if not os.path.exists('./output/gz/'):
        os.makedirs('./output/gz/', exist_ok=True)
    if os.path.isfile(input_path):
        file_list = [input_path]
    elif isinstance(input_path, list):
        file_list = input_path
    else:
        file_list = os.listdir(input_path)
    for input_file in file_list:
        outout_file = './output/gz/' + input_file.split('/')[-1].split('.')[0]+'.gz'
        # 打开 CSV 文件并压缩为 GZ 文件
        with open(input_file, 'rb') as f_in:
            with gzip.open(outout_file, 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)

        print(f"CSV 文件已成功压缩为 {outout_file}")

def main():
    # 创建 ArgumentParser 对象
    parser = argparse.ArgumentParser(description="处理文件")
    # 添加文件路径参数
    parser.add_argument("file_path", type=str, help="文件路径")

    # 解析命令行参数
    args = parser.parse_args()
    # 调用处理数据的函数
    to_gz(args.file_path)


if __name__ == "__main__":
    main()
