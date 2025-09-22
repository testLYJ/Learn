import os
import pandas as pd

# 指定目录
directory = './メンテナンス/'

# 目标存储桶
bucket = 's3://jpd-crm-xs-departing-xenerasys2-yubin-bucket/output'
iam = 'arn:aws:iam::607801245131:role/RedshiftForTestS3'
# 文件名以什么分割
splt = "-"

# 获取目录下的所有CSV文件
csv_files = [f for f in os.listdir(directory)]

# 生成COPY命令
for csv_file in csv_files:
    # 提取文件名（不包含扩展名）
    table_name = csv_file.split(splt)[0]
    # 构造S3路径
    s3_path = f"{bucket}/{csv_file}"
    # 生成COPY命令
    if 'agree_master_group' in csv_file:
        copy_command = f"""
            COPY s_togo.t_agree_master_group (
                group_id,
                customer_id,
                yu_id,
                customer_code,
                koza_kigo_no,
                agree_status_kanpo,
                agree_status_yubin,
                agree_status_yusei,
                agree_status_yucho,
                agree_time_kanpo,
                agree_time_yubin,
                agree_time_yusei,
                agree_time_yucho,
                agree_status_before,
                agree_time_before,
                agree_channel1_before,
                agree_channel2_before,
                agree_status_grayzone,
                agree_time_grayzone,
                agree_channel1_grayzone,
                agree_channel2_grayzone,
                agree_status_multi_id,
                agree_time_multi_id,
                agree_channel1_multi_id,
                agree_channel2_multi_id,
                agree_status_after,
                agree_time_after,
                agree_channel1_after,
                agree_channel2_after,
                process_kind,
                incoming_date,
                created,
                creator,
                updated,
                updater,
                keiyaku_union_flg
            ) FROM '{s3_path}' IAM_ROLE '{iam}' FORMAT AS CSV DELIMITER ',' IGNOREHEADER 1;
        """
        df = pd.read_csv(directory+csv_file,dtype=str,header=None)
        df = df.iloc[:, :-1]
        df.to_csv('./output/'+csv_file,index=False,header=False, quoting=1)
    else:
        copy_command = f"COPY {table_name} FROM '{s3_path}' IAM_ROLE '{iam}' FORMAT AS CSV DELIMITER ',' EMPTYASNULL IGNOREHEADER 1;"
    print(copy_command)
