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
                    str = line[0:line.find('edh_apacdatahub_sap_target.')+27] + txt +  ' ' + line[line.find(' ',line.find('edh_apacdatahub_sap_target.')+27)+1:]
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
    if line=='tgt_material_mara':
        print(1)
        return 'MARA'
    elif line == 'tgt_finance_bseg':
        return 'BSEG'
    elif line == 'tgt_finance_bkpf':
        return 'BKPF'
    elif line == 'tgt_invoice_vbrp':
        return 'VBRP'
    elif line == 'tgt_sales_order_vbap':
        return 'VBAP'
    elif line == 'tgt_sales_order_vbak':
        return 'VBAK'
    elif line == 'tgt_invoice_vbrk':
        return 'VBRK'
    elif line == 'tgt_material_makt':
        return 'MAKT'
    elif line == 'tgt_sales_order_vbpa':
        return 'VBPA'
    elif line == 'tgt_customer_kna1':
        return 'KNA1'
    elif line == 'tgt_customer_knvp':
        return 'KNVP'
    elif line == 'tgt_reference_pa0002':
        return 'PA0002'
    elif line == 'tgt_reference_pa0001':
        return 'PA0001'
    elif line == 'tgt_finance_skat':
        return 'SKAT'
    elif line == 'tgt_reference_tvakt':
        return 'TVAKT'
    elif line == 'tgt_reference_tvaut':
        return 'TVAUT'
    elif line == 'tgt_finance_cepct':
        return 'CEPCT'
    elif line == 'tgt_material_mch1':
        return 'MCH1'
    elif line == 'tgt_material_mvke':
        return 'MVKE'
    elif line == 'tgt_reference_z179':
        return 'Z179'
    elif line == 'tgt_reference_zv002':
        return 'ZV002'
    elif line == 'tgt_reference_pa0900':
        return 'PA0900'
    elif line == 'tgt_reference_tvkot':
        return 'TVKOT'
    elif line == 'tgt_reference_tvgrt':
        return 'TVGRT'
    elif line == 'tgt_reference_tvbvk':
        return 'TVBVK'
    elif line == 'tgt_reference_tvkbt':
        return 'TVKBT'
# 示例用法
input_file = '../data/tablename.txt'
output_file = '../data/tablename2.txt'
process_file(input_file, output_file)