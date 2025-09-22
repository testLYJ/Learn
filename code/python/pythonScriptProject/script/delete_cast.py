def wrap_with_backticks(input_string):
    """
    将输入字符串用反引号包裹起来。

    :param input_string: 需要包裹的字符串
    :return: 包裹了反引号的字符串
    """
    return f"`{input_string.strip()}`"

def process_file(input_file, output_file):
    """
    读取输入文件，将每一行的内容用反引号包裹，然后写入输出文件。

    :param input_file: 输入文件路径
    :param output_file: 输出文件路径
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
            for line in infile:
                if line.find('(') != -1 :
                    a = line.find('(')+1
                    b = line.find(')')
                    print(a,b)
                    if line[0:line.find('(')].strip() == 'cast':
                        s = line[line.find('(')+1: line.find(' as ')].strip()

                        outfile.write(wrap_with_backticks(s) + ' ' + line[line.find(' as ') + 4:line.find(')') + 1] + ',' + '\n')
                    else:
                        outfile.write(wrap_with_backticks(line[a : b]) + ' ' + line[0:line.find('(')].strip()  + ',' + '\n')
        print(f"File processed successfully. Output saved to {output_file}")
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

# 示例用法
input_file = '../data/tgt_reference_pa0900.sql'
output_file = '../data/1-3j.txt'
process_file(input_file, output_file)