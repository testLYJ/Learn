import os

import pandas as pd
import psycopg2
import csv



# CSV 文件路径
csv_file_path = "./new/"


# 连接到 Redshift 数据库
conn = psycopg2.connect(
    host="jpd-cluster.cwiqeiljjewz.ap-northeast-1.redshift.amazonaws.com",
    port=5439,
    dbname="jpd-wangshuo",
    user="awsuser",
    password="=11Y|2+3?$oGCofO"
)
try:
    cur = conn.cursor()
    # file_list = os.listdir(csv_file_path)
    #
    # for file in file_list:
    #     unload_sql = f"""
    #     copy s_teikyo.t_output_master_yubin
    #     FROM 's3://jpd-xenerasys2-lm-bucket/file/s_togo.t_agree_master_group-cycle1-231件.csv'
    #     IAM_ROLE 'arn:aws:iam::607801245131:role/RedshiftForTestS3'
    #     FORMAT AS CSV;
    #     """
    #     # copy {file.split('-')[0]}
    #     # FROM 's3://jpd-xenerasys2-lm-bucket/{file}'
    #     # IAM_ROLE 'arn:aws:iam::607801245131:role/RedshiftForTestS3'
    #     # FORMAT AS CSV;
    #     print(unload_sql)
    #     cur.execute(unload_sql)

# file_list = os.listdir(csv_file_path)
# for file in file_list:
#     print(file)
#     # 打开 CSV 文件并插入数据
#     with open(csv_file_path + file, 'r',encoding='utf-8') as f:
#         reader = csv.reader(f)
#         next(reader)  # 跳过表头（如果有）
#         for row in reader:
#             # 处理每一行数据
#             processed_row = []
#             for value in row:
#                 # 如果值是空字符串，转换为 None（表示 SQL 中的 NULL）
#                 if value == "":
#                     processed_row.append(None)
#                 else:
#                     processed_row.append(value)
#
#             # 构建 SQL 插入语句
#             insert_sql = f"INSERT INTO {file.split('-')[0]} VALUES ({','.join(['%s'] * len(processed_row))})"
#             cur.execute(insert_sql, processed_row)
#         print("=================")
#
    # cur.execute("""
    # truncate table s_kanpo.t_input_keiyaku_kanpo_tmp;
    #     truncate table s_kanpo.t_input_bef_tokuyaku_kanpo_tmp;
    #     truncate table s_togo.t_agree_history_kanpo;
    #     truncate table s_kanpo.t_zokusei_history_kanpo;
    #     truncate table s_kanpo.t_zokusei_ind_history_kanpo;
    #     truncate table s_kanpo.t_keiyaku_history_kanpo;
    #     truncate table s_kanpo.t_tokuyaku_history_kanpo;
    #     truncate table s_kanpo.t_kankeisha_history_kanpo;
    #     truncate table s_kanpo.t_insurance_history_kanpo;
    #     truncate table s_kanpo.t_reborn_history_kanpo;
    #     truncate table s_kanpo.t_bef_tokuyaku_history_kanpo;
    #     truncate table s_kanpo.t_address_history_kanpo;
    #     truncate table s_kanpo.t_post_history_kanpo;
    #     truncate table s_kanpo.t_keiyaku_kind_history_kanpo;
    #     truncate table s_kanpo.t_tokuyaku_kind_history_kanpo;
    #     truncate table s_togo.t_agree_master_kanpo;
    #     truncate table s_kanpo.t_zokusei_master_kanpo;
    #     truncate table s_kanpo.t_zokusei_ind_master_kanpo;
    #     truncate table s_kanpo.t_keiyaku_master_kanpo;
    #     truncate table s_kanpo.t_tokuyaku_master_kanpo;
    #     truncate table s_kanpo.t_kankeisha_master_kanpo;
    #     truncate table s_kanpo.t_insurance_master_kanpo;
    #     truncate table s_kanpo.t_reborn_master_kanpo;
    #     truncate table s_kanpo.t_bef_tokuyaku_master_kanpo;
    #     truncate table s_kanpo.t_address_master_kanpo;
    #     truncate table s_kanpo.t_post_master_kanpo;
    #     truncate table s_kanpo.t_keiyaku_kind_master_kanpo;
    #     truncate table s_kanpo.t_tokuyaku_kind_master_kanpo;
    #     truncate table s_kanpo.t_kinyu_agency_master_kanpo;
    #     truncate table s_kanpo.t_zokusei_clean_master_kanpo;
    #     truncate table s_teikyo.t_output_master_yucho_kanpo;
    #     truncate table s_kanpo.t_input_kankeisha_kanpo_tmp;
    #     truncate table s_kanpo.t_input_tokuyaku_kanpo_tmp;
    #     truncate table s_kanpo.t_input_reborn_kanpo_tmp;
    #     truncate table s_kanpo.t_input_tokuyaku_kind_kanpo_tmp;
    #     truncate table s_kanpo.t_input_insurance_kanpo_tmp;
    #     truncate table s_kanpo.t_input_keiyaku_kind_kanpo_tmp;
    #     truncate table s_kanpo.t_input_zokusei_kanpo_tmp;
    #     truncate table s_kanpo.t_input_kinyu_agency_kanpo_tmp;
    #     truncate table s_kanpo.t_input_zokusei_ind_kanpo_tmp;
    #     truncate table s_togo.t_input_agree_kanpo_tmp;
    #     truncate table s_kanpo.t_input_address_kanpo_tmp;
    #     truncate table s_kanpo.t_input_post_kanpo_tmp;
    #     truncate table s_kanpo.t_kinyu_agency_history_kanpo;
    # """)


    # # 查询数据库中的所有表
    # cur.execute("""
    #     truncate table s_yucho.t_input_accountlist_yucho_tmp;
    #     truncate table s_togo.t_maintenance_schedule_master;
    #     truncate table s_yusei.t_input_yusei_last_upd_master;
    #     truncate table s_teikyo.t_output_master_vip;
    #     truncate table s_teikyo.t_output_master_yubin;
    #     truncate table s_togo.t_agree_history_yubin;
    #     truncate table s_togo.t_agree_history_yucho;
    #     truncate table s_togo.t_agree_history_yusei;
    #     truncate table s_togo.t_grayzone_result_master;
    #     truncate table s_togo.t_input_agree_yusei_tmp;
    #     truncate table s_togo.t_maintenance_nayose_result_work;
    #     truncate table s_togo.t_maintenance_nayose_work;
    #     truncate table s_togo.t_nayose_create_work;
    #     truncate table s_togo.t_nayose_result;
    #     truncate table s_togo.t_nayose_result_work;
    #     truncate table s_togo.t_nayose_unuse_master;
    #     truncate table s_togo.t_nayose_update_work;
    #     truncate table s_yubin.t_input_agree_yubin_tmp;
    #     truncate table s_yubin.t_zokusei_clean_master_yubin;
    #     truncate table s_yubin.t_zokusei_history_yubin;
    #     truncate table s_yucho.t_accountlist_history_yucho;
    #     truncate table s_yucho.t_vip_detail_history_yucho;
    #     truncate table s_yucho.t_vip_detail_master_yucho;
    #     truncate table s_yucho.t_vip_year_history_yucho;
    #     truncate table s_yucho.t_vip_yeardetail_history_yucho;
    #     truncate table s_yucho.t_vip_yeardetail_master_yucho;
    #     truncate table s_yusei.t_input_address_yusei_tmp;
    #     truncate table s_yusei.t_input_keiyaku_yusei_tmp;
    #     truncate table s_yusei.t_input_login_yusei_tmp;
    #     truncate table s_yusei.t_keiyaku_history_yusei;
    #     truncate table s_kanpo.t_input_keiyaku_kanpo_tmp;
    #     truncate table s_kanpo.t_input_bef_tokuyaku_kanpo_tmp;
    #     truncate table s_togo.t_agree_history_kanpo;
    #     truncate table s_kanpo.t_zokusei_history_kanpo;
    #     truncate table s_kanpo.t_zokusei_ind_history_kanpo;
    #     truncate table s_kanpo.t_keiyaku_history_kanpo;
    #     truncate table s_kanpo.t_tokuyaku_history_kanpo;
    #     truncate table s_kanpo.t_kankeisha_history_kanpo;
    #     truncate table s_kanpo.t_insurance_history_kanpo;
    #     truncate table s_kanpo.t_reborn_history_kanpo;
    #     truncate table s_kanpo.t_bef_tokuyaku_history_kanpo;
    #     truncate table s_kanpo.t_address_history_kanpo;
    #     truncate table s_kanpo.t_post_history_kanpo;
    #     truncate table s_kanpo.t_keiyaku_kind_history_kanpo;
    #     truncate table s_kanpo.t_tokuyaku_kind_history_kanpo;
    #     truncate table s_togo.t_agree_master_kanpo;
    #     truncate table s_kanpo.t_zokusei_master_kanpo;
    #     truncate table s_kanpo.t_zokusei_ind_master_kanpo;
    #     truncate table s_kanpo.t_keiyaku_master_kanpo;
    #     truncate table s_kanpo.t_tokuyaku_master_kanpo;
    #     truncate table s_kanpo.t_kankeisha_master_kanpo;
    #     truncate table s_kanpo.t_insurance_master_kanpo;
    #     truncate table s_kanpo.t_reborn_master_kanpo;
    #     truncate table s_kanpo.t_bef_tokuyaku_master_kanpo;
    #     truncate table s_kanpo.t_address_master_kanpo;
    #     truncate table s_kanpo.t_post_master_kanpo;
    #     truncate table s_kanpo.t_keiyaku_kind_master_kanpo;
    #     truncate table s_kanpo.t_tokuyaku_kind_master_kanpo;
    #     truncate table s_kanpo.t_kinyu_agency_master_kanpo;
    #     truncate table s_kanpo.t_zokusei_clean_master_kanpo;
    #     truncate table s_teikyo.t_output_master_yucho_kanpo;
    #     truncate table s_yusei.t_input_workplace_yusei_tmp;
    #     truncate table s_yusei.t_input_moving_rel_yusei_tmp;
    #     truncate table s_yusei.t_moving_rel_history_yusei;
    #     truncate table s_yusei.t_moving_rel_master_yusei;
    #     truncate table s_yusei.t_user_post_master_yusei;
    #     truncate table s_yusei.t_post_master_yusei;
    #     truncate table s_yusei.t_relationship_master_yusei;
    #     truncate table s_yusei.t_login_master_yusei;
    #     truncate table s_yusei.t_family_member_master_yusei;
    #     truncate table s_yusei.t_input_basic_yusei_tmp;
    #     truncate table s_togo.t_error_log;
    #     truncate table s_yucho.t_input_vip_year_yucho_tmp;
    #     truncate table s_yucho.t_input_vip_yeardetail_yucho_tmp;
    #     truncate table s_yucho.t_input_vip_detail_yucho_tmp;
    #     truncate table s_togo.t_input_agree_yucho_tmp;
    #     truncate table s_kanpo.t_insurance_no_list_kanpo;
    #     truncate table s_kanpo.t_input_kankeisha_kanpo_tmp;
    #     truncate table s_kanpo.t_input_tokuyaku_kanpo_tmp;
    #     truncate table s_kanpo.t_input_reborn_kanpo_tmp;
    #     truncate table s_kanpo.t_input_tokuyaku_kind_kanpo_tmp;
    #     truncate table s_kanpo.t_input_insurance_kanpo_tmp;
    #     truncate table s_kanpo.t_input_keiyaku_kind_kanpo_tmp;
    #     truncate table s_kanpo.t_input_zokusei_kanpo_tmp;
    #     truncate table s_kanpo.t_input_kinyu_agency_kanpo_tmp;
    #     truncate table s_kanpo.t_input_zokusei_ind_kanpo_tmp;
    #     truncate table s_togo.t_input_agree_kanpo_tmp;
    #     truncate table s_kanpo.t_input_address_kanpo_tmp;
    #     truncate table s_kanpo.t_input_post_kanpo_tmp;
    #     truncate table s_kanpo.t_kinyu_agency_history_kanpo;
    #     truncate table s_yucho.t_accountlist_master_yucho;
    #     truncate table s_togo.t_agree_master_group;
    #     truncate table s_togo.t_agree_master_yubin;
    #     truncate table s_togo.t_agree_master_yucho;
    #     truncate table s_togo.t_agree_master_yusei;
    #     truncate table s_yusei.t_keiyaku_master_yusei;
    #     truncate table s_yucho.t_vip_year_master_yucho;
    #     truncate table s_yucho.t_zokusei_clean_master_yucho;
    #     truncate table s_yusei.t_zokusei_clean_master_yusei;
    #     truncate table s_yubin.t_zokusei_master_yubin;
    # """)
    # cur.execute("""
    # truncate table s_yusei.t_input_address_yusei_tmp;
    # truncate table s_yusei.t_input_keiyaku_yusei_tmp;
    # truncate table s_yusei.t_input_login_yusei_tmp;
    # truncate table s_yusei.t_keiyaku_history_yusei;
    #
    # truncate table s_yusei.t_keiyaku_master_yusei;
    # truncate table s_yusei.t_zokusei_clean_master_yusei;
    #
    # truncate table s_yusei.t_input_workplace_yusei_tmp;
    # truncate table s_yusei.t_input_moving_rel_yusei_tmp;
    # truncate table s_yusei.t_moving_rel_history_yusei;
    # truncate table s_yusei.t_moving_rel_master_yusei;
    # truncate table s_yusei.t_user_post_master_yusei;
    # truncate table s_yusei.t_post_master_yusei;
    # truncate table s_yusei.t_relationship_master_yusei;
    # truncate table s_yusei.t_login_master_yusei;
    # truncate table s_yusei.t_family_member_master_yusei;
    # truncate table s_yusei.t_input_basic_yusei_tmp;
    # """)

    def get_schema(table_name,schema):
        df = pd.read_excel("./get_schema_config_file/schema_tableName.xlsx", dtype=str)
        for index, row in df.iterrows():
            if row['tableName'] == table_name and row['schema'] == schema:
                return True
        return False

    # 查询数据库中的所有表
    cur.execute("""
        SELECT schemaname, tablename
        FROM pg_tables
        WHERE schemaname NOT IN ('pg_catalog', 'information_schema');
    """)
    arr = []
    arr2 = []

    # 获取查询结果
    tables = cur.fetchall()

    # 打印表信息
    for schema, table in tables:
        if table != 't_migration_management':
            if schema != 'public' and schema.startswith('s_') and get_schema(table,schema) :
                if table in arr2:
                    print(f"**************************{table}*****************************")
                arr2.append(table)
                print(f"""select count(*) as data_volumn,'{table}' as table_name from {schema}.{table} 
union all""")
            else:
                arr.append(schema+ '.' + table)
            # print(f"UNLOAD ('SELECT * FROM {schema}.{table}') TO 's3://jpd-xenerasys2-lm-bucket/redshift-export/{schema}.{table}_' IAM_ROLE 'arn:aws:iam::607801245131:role/RedshiftForTestS3' FORMAT AS CSV allowoverwrite PARALLEL OFF;")
    print("=================================================================================")
    for a in arr:
        print(a)
    # 提交事务
    conn.commit()

    # 关闭连接
    cur.close()
    conn.close()
except Exception as e:
    if conn:
        conn.rollback()
    raise e


