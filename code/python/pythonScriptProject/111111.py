def process_file(input_file, output_file):
    """
    读取输入文件，将每一行的内容用反引号包裹，然后写入输出文件。

    :param input_file: 输入文件路径
    :param output_file: 输出文件路径
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
            for line in infile:
                if line.strip():
                    outfile.write(str(line))
                # outfile.write("SELECT '" + str(line).replace("\n", "").replace(" ", "") + "_vw' as table_name,count(*) as total FROM AP_JP.DM_MAIN_ED."+str(line).replace("\n", "").replace(" ", "")+"_vw \n union all\n")
                # outfile.write("SELECT '" + str(line).replace("\n", "").replace(" ", "") + "_vw' as table_name,count(*) as total FROM edh_apacdatahub_jp_datamart."+str(line).replace("\n", "").replace(" ", "")+" \n union all\n")


                # outfile.write("SELECT '" + str(line).replace("\n", "").replace("tgt_", "fact_") + "' as table_name,count(*) as total FROM AP_JP.DM_MAIN_ED."+str(line).replace("\n", "").replace("tgt_", "fact_")+" \n union all\n")
                # outfile.write("SELECT '" + str(line).replace("\n", "").replace("tgt_", "fact_") + "' as table_name,count(*) as total FROM edh_apacdatahub_jp_target." + str(line).replace("\n", "").replace(" ", "") + " \n union all\n")

        print(f"File processed successfully. Output saved to {output_file}")
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

# 示例用法
input_file = './data2/a.txt'
output_file = './data2/b.txt'
# process_file(input_file, output_file)
import os

# 指定目录路径
directory_path = './data2/'

# 获取目录下的所有文件和文件夹名称
all_items = os.listdir(directory_path)

# 筛选出文件名
file_names = [item for item in all_items if os.path.isfile(os.path.join(directory_path, item))].sort()
file_names2 = [item.split('.')[0].split('_')[-1] for item in all_items]
for file_name in file_names2:
    print(file_name)

