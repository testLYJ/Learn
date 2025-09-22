def wrap_with_backticks(input_string):
    """
    将输入字符串用反引号包裹起来。

    :param input_string: 需要包裹的字符串
    :return: 包裹了反引号的字符串
    """
    return f"`{input_string.strip()}`"

def line_trans(line):
    return line[0:line.find('string(')] + "cast(" + line[line.find('string(') + 7:line.find(')', line.find(
        'string(') + 7)] + " as varchar" + line[line.find(')', line.find('string(') + 7):]

def process_file(input_file, output_file):
    """
    读取输入文件，将每一行的内容用反引号包裹，然后写入输出文件。

    :param input_file: 输入文件路径
    :param output_file: 输出文件路径
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
            for line in infile:
                line = line.replace('`', '"')
                while line.find('string(') != -1 :
                    line = line_trans(line)
                outfile.write(line)


        print(f"File processed successfully. Output saved to {output_file}")
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

# 示例用法
input_file = './data/1.txt'
output_file = './data/2.txt'
process_file(input_file, output_file)
