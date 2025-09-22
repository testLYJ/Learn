from wtforms.validators import length


def process_file(input_file, output_file):
    """
    读取输入文件，将每一行的内容用反引号包裹，然后写入输出文件。

    :param input_file: 输入文件路径
    :param output_file: 输出文件路径
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
            for line in infile:
                if line.find('〔')  != -1 or  line.find('（') != -1:
                    if line[:line.find('〔')].find(' ') != -1 and line[:line.find('（')].find(' ') != -1:
                        s = line[: line.find(' ')].strip()
                        if s != '' and s.find('#') == -1:
                            outfile.write(s + '\n')
                    elif line[:line.find('〔')].find('（') != -1 or (line.find('（') != -1 and line.find('〔')  == -1):
                        s = line[: line.find('（')].strip()
                        if s != '' and s.find('#') == -1:
                            outfile.write(s + '\n')
                    else:
                        s = line[: line.find('〔')].strip()
                        if s != '' and s.find('#') == -1:
                            outfile.write(s+'\n')
                elif line.find(' ') != -1 :
                    s = line[: line.find(' ')].strip()
                    if s != '' and s.find('#') == -1:
                        outfile.write(s+'\n')
                elif line.find(' ') != -1 :
                    s = line[: line.find(' ')].strip()
                    if s != '' and s.find('#') == -1:
                        outfile.write(s+'\n')
                elif line.find('**') != -1 :
                    s = line[: line.find('**')].strip()
                    outfile.write(s+'\n')

        print(f"File processed successfully. Output saved to {output_file}")
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

# 示例用法
input_file = '../data/before.txt'
output_file = '../data/7j.txt'
process_file(input_file, output_file)