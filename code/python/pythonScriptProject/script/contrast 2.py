import re
def extract_fields_from_sql(content):
    """
    从SQL内容中提取字段名列表。
    假设字段在CREATE TABLE或SELECT语句中定义。
    """
    # 匹配SELECT语句并提取字段部分，确保只获取SELECT和FROM之间的内容
    new_text = re.sub(r'^.*?--.*?$\n?', '', content, flags=re.MULTILINE)
    pattern = re.compile(r"SELECT\s+(.*?)\s+FROM", re.DOTALL | re.IGNORECASE)
    matches = pattern.findall(new_text)

    fields = set()
    for match in matches:
        field_part = match.strip()

        if field_part:
            # 按逗号分隔字段，移除多余空格和修饰符
            raw_fields = []
            for field in field_part.split("\n"):
                if '--' not in field and '/*' not in field:
                    # 去掉字段中的空格、类型和括号
                    # field_clean = re.sub(r'\(.*?\)', '', field.strip())  # 去除括号中的内容（例如函数）
                    # field_clean = re.sub(r'\bstring\(|\)', '', field_clean)  # 去除类型信息，如 string()
                    field_clean = field
                    # 如果有 AS，截取 AS 后的部分
                    if ' as ' in field_clean:
                        if field_clean.find(' as ',field_clean.find(' as ')+4) > 1 :
                            if field_clean.find(',',field_clean.find(' as ',field_clean.find(' as ')+4)+4) > 1:
                                field_clean = field_clean[field_clean.find(' as ',field_clean.find(' as ')+4)+4:field_clean.find(',',field_clean.find(' as ',field_clean.find(' as ')+4)+4)]  # 获取第二个AS后的字段
                            else:
                                field_clean = field_clean[field_clean.find(' as ',field_clean.find(' as ')+4)+4:]
                        else:
                            if field_clean.find(',',field_clean.find(' as ')+4) > 1:
                                field_clean = field_clean[field_clean.find(' as ')+4:field_clean.find(',',field_clean.find(' as ')+4)]  # 如果只有一个AS，则取最后部分
                            else:
                                field_clean = field_clean[field_clean.find(' as ') + 4:]  # 如果只有一个AS，则取最后部分
                    else :
                            print(field_clean)
                            if field_clean.find('case') > 1 or field_clean.find('else') > 1 or field_clean.find('when') > 1or field_clean.find('then') > 1:
                                continue
                            if field_clean.find(',') > 1:
                                field_clean = field_clean[:field_clean.find(',')].strip()
                            else:
                                field_clean = field_clean.strip()
                    # 仅保留字段名
                    raw_fields.append(field_clean)

            # 更新字段集合
            fields.update(raw_fields)

    return fields


def read_sql_file(file_path):
    """
    读取 SQL 文件内容并返回为字符串。
    """
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()

        # 找到最后一个'select'关键字的位置
        last_select_index = -1
        for i, line in enumerate(lines):
            if 'select' in line.lower():  # 假设'select'不区分大小写
                last_select_index = i

        # 如果找到了'select'关键字
        if last_select_index != -1:
            # 保留最后一个'select'关键字所在行及其下面的所有行
            result = lines[last_select_index:]
        else:
            result = []  # 如果没有找到'select'，返回空列表
        return ''.join(result)
    except FileNotFoundError:
        print(f"文件未找到: {file_path}")
    except Exception as e:
        print(f"读取文件时出错: {e}")


def compare_sql_fields(file_path1, file_path2):
    """
    对比两个SQL文件中的字段，找出它们的差异。
    """
    # 读取文件内容
    sql_content1 = read_sql_file(file_path1)
    sql_content2 = read_sql_file(file_path2)

    if sql_content1 and sql_content2:
        print("两个SQL文件内容读取成功！")

        # 提取字段
        fields1 = extract_fields_from_sql(sql_content1)
        fields2 = extract_fields_from_sql(sql_content2)

        # 找到差异
        missing_in_file2 = fields1 - fields2
        missing_in_file1 = fields2 - fields1

        # 打印对比结果
        print("\n文件1中缺失的字段（相对于文件2）：")
        print(missing_in_file1)

        print("\n文件2中缺失的字段（相对于文件1）：")
        print(missing_in_file2)
    else:
        print("读取文件失败，请检查路径或文件内容。")


# 文件路径
file_path1 = '../data/tgt_ecc_db_vbak.sql'  # 替换为您的文件路径
file_path2 = '../data/tgt_sales_order_vbak.sql'  # 替换为您的文件路径

# 调用比较函数
compare_sql_fields(file_path1, file_path2)
