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
                if line.find(' AS ') != -1 :
                    outfile.write("col('" + line[0:line.find(' ')] + "').alias('" + line[line.find(' AS ')+ 4:line.find(' ,')] + "')," + '\n')
                else :
                    outfile.write("col('" + line[0:line.find(' ')] + "').alias('" + line[0:line.find('.')] + "_" + line[line.find('.') + 1:line.find(' ,')] + "')," + '\n')

        print(f"File processed successfully. Output saved to {output_file}")
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

# 示例用法
input_file = '../data/field.txt'
output_file = '../data/result.txt'
process_file(input_file, output_file)