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
                if line.find('edh_apacdatahub_sap_target') != -1 :
                    ss = line[line.find('edh_apacdatahub_sap_target.')+27:line.find(' ',line.find('edh_apacdatahub_sap_target.')+27)]
                    txt = search(ss)
                    str = line[0:line.find('edh_apacdatahub_sap_target.')+27] + txt + ' AS ' + ss +  ' ' + line[line.find(' ',line.find('edh_apacdatahub_sap_target.')+27)+1:]
                    print(txt)
                    outfile.write(str)
                else :
                    outfile.write(line)

        print(f"File processed successfully. Output saved to {output_file}")
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")
def search(line):
    print(line)
    if line=='MARA':
        print(1)
        return 'tgt_material_mara'
    elif line=='BSEG':
        return 'tgt_finance_bseg'
    elif line=='BKPF':
        return 'tgt_finance_bkpf'
    elif line=='VBRP':
        return 'tgt_invoice_vbrp'
    elif line=='VBAP':
        return 'tgt_sales_order_vbap'
    elif line=='VBAK':
        return 'tgt_sales_order_vbak'
    elif line=='VBRK':
        return 'tgt_invoice_vbrk'
    elif line=='MAKT':
        return 'tgt_material_makt'
    elif line == 'VBPA':
        return 'tgt_sales_order_vbpa'
    elif line == 'KNA1':
        return 'tgt_customer_kna1'
    elif line == 'KNVP':
        return 'tgt_customer_knvp'
    elif line == 'PA0002':
        return 'tgt_reference_pa0002'
    elif line == 'PA0001':
        return 'tgt_reference_pa0001'
    elif line == 'SKAT':
        return 'tgt_finance_skat'
    elif line == 'TVAKT':
        return 'tgt_reference_tvakt'
    elif line == 'TVAUT':
        return 'tgt_reference_tvaut'
    elif line == 'CEPCT':
        return 'tgt_finance_cepct'
    elif line == 'MCH1':
        return 'tgt_material_mch1'
    elif line == 'MVKE':
        return 'tgt_material_mvke'
    elif line == 'Z179':
        return 'tgt_reference_z179'
    elif line == 'ZV002':
        return 'tgt_reference_zv002'
    elif line == 'PA0900':
        return 'tgt_reference_pa0900'
    elif line == 'TVKOT':
        return 'tgt_reference_tvkot'
    elif line == 'TVGRT':
        return 'tgt_reference_tvgrt'
    elif line == 'TVBVK':
        return 'tgt_reference_tvbvk'
    elif line == 'TVKBT':
        return 'tgt_reference_tvkbt'
    return line
# 示例用法
input_file = '../data/tablename.txt'
output_file = '../data/tablename2.txt'
process_file(input_file, output_file)