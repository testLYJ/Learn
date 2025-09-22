from wtforms.validators import length


def process_file(input_file, output_file,middle):
    """
    读取输入文件，将每一行的内容用反引号包裹，然后写入输出文件。

    :param input_file: 输入文件路径
    :param output_file: 输出文件路径
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
            for line in infile:
                if line.find(middle) != -1 :
                    s = line[line.find(middle)+len(middle): line.find(middle,line.find(middle)+len(middle))].strip()
                    if s != '' and s.find('#') == -1 and (s.find('第') == -1 or s.find('课') == -1):
                        outfile.write(s+'\n')
        print(f"File processed successfully. Output saved to {output_file}")
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

# 示例用法
input_file = '../data/before.txt'
output_file = '../data/7c.txt'
process_file(input_file, output_file,'**')
