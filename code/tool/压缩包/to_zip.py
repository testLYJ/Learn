import codecs
import os
import zipfile


def compress_csv_to_zip(directory,output= '../../output/yucho'):
    # 遍历指定目录
    for filename in os.listdir(directory):
        # 检查文件扩展名是否为.csv
        if filename.endswith('.csv'):
            # 构造完整的文件路径
            file_path = os.path.join(directory, filename)
            # 创建一个与文件名同名的zip文件（去掉csv扩展名，加上zip扩展名）
            zip_filename = os.path.splitext(filename)[0] + '.zip'
            zip_path = os.path.join(directory, zip_filename)
            if output:
                os.makedirs(os.path.dirname(output), exist_ok=True)
                zip_path = os.path.join(output, zip_filename)

            # 创建zip文件并写入csv文件
            with zipfile.ZipFile(zip_path, 'w') as zipf:
                zipf.write(file_path, arcname=filename)

            print(f"文件 {filename} 已压缩为 {zip_filename}")


# 指定目录路径
directory_path = '../../01_Inputファイル-selected/ゆうちょ'  # 替换为你的目录路径
out_path = '../../output/yucho/'
compress_csv_to_zip(directory_path,out_path)
