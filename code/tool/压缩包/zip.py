import zipfile
import os

def extract_all_zip_files_from_directory(source_directory, output_directory):
    """
    解压缩指定目录中的所有 ZIP 文件到目标目录

    :param source_directory: 包含 ZIP 文件的源目录
    :param output_directory: 解压缩的目标目录
    """
    if not os.path.exists(source_directory):
        print(f"源目录 {source_directory} 不存在。")
        return

    if not os.path.exists(output_directory):
        os.makedirs(output_directory)  # 如果目标目录不存在，创建它

    zip_files = [f for f in os.listdir(source_directory) if f.endswith('.zip')]
    if not zip_files:
        print(f"源目录 {source_directory} 中没有找到任何 .zip 文件。")
        return

    for zip_file in zip_files:
        zip_file_path = os.path.join(source_directory, zip_file)
        with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
            zip_ref.extractall(output_directory)
            print(f"文件 {zip_file} 已解压缩到 {output_directory}")

# 示例用法
source_directory = '../../3_Inputデータ-selected/yucho/不具合/yucho_cycle_0'  # 包含 ZIP 文件的源目录
output_directory = '../../3_Inputデータ-selected/csv/ゆうちょ/cycle0'  # 解压缩的目标目录

extract_all_zip_files_from_directory(source_directory, output_directory)
