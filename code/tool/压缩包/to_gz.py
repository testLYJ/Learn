import os
import gzip

def compress_csv_to_gz(directory, output='../../output/kanpo'):
    # 遍历指定目录
    for filename in os.listdir(directory):
        # 检查文件扩展名是否为.csv
        if filename.endswith('.csv'):
            # 构造完整的文件路径
            file_path = os.path.join(directory, filename)
            # 创建一个与文件名同名的gz文件（去掉csv扩展名，加上gz扩展名）
            gz_filename = filename + '.gz'
            gz_path = os.path.join(directory, gz_filename)
            if output:
                os.makedirs(os.path.dirname(output), exist_ok=True)
                gz_path = os.path.join(output, gz_filename)

            # 创建gz文件并写入csv文件
            with open(file_path, 'rb') as f_in:
                with gzip.open(gz_path, 'wb') as f_out:
                    f_out.writelines(f_in)

            print(f"文件 {filename} 已压缩为 {gz_filename}")


# 指定目录路径
directory_path = '../../01_Inputファイル-selected/かんぽ'  # 替换为你的目录路径
out_path = '../../output/kanpo/'
compress_csv_to_gz(directory_path, out_path)
