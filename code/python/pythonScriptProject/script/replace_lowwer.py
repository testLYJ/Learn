# 定义一个函数，用于将匹配的单词转换为小写
import re


def convert_to_lower(match):
    # match.group(0) 是整个匹配的字符串
    # match.group(1) 是第一个捕获组的内容，即单引号包裹的部分
    # 我们只转换非单引号包裹的部分为小写
    return match.group(1).lower() + match.group(2).lower() + match.group(3).lower()



def process_file(input_file, output_file):
    """
    读取输入文件，将每一行的内容用反引号包裹，然后写入输出文件。

    :param input_file: 输入文件路径
    :param output_file: 输出文件路径
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
            # 读取文件内容
            # 读取文件内容
            content = infile.read()
            result = ""
            in_single_quote = False

            for char in content:
                if char == "'":
                    in_single_quote = not in_single_quote  # 切换状态
                    result += char  # 单引号保留
                elif not in_single_quote:
                    # 如果不在单引号包裹的单词中，则转换为小写
                    result += char.lower() if char.isalpha() else char
                else:
                    # 如果在单引号包裹的单词中，则保持原样
                    result += char
            outfile.write(result)
        print(f"File processed successfully. Output saved to {output_file}")
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

# 示例用法
input_file = '../data/fact_sales_revenue.sql'
output_file = '../test/fact_sales_revenue.sql'
process_file(input_file, output_file)