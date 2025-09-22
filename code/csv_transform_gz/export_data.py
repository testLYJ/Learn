import sys

import psycopg2
import logging as logger
import pandas as pd
import os

def get_db_connect(host, dbname, user, passwork):
    conn = psycopg2.connect(
        host=host,
        port=5439,
        dbname=dbname,
        user=user,
        password=passwork,
    )

    # クエリ実行
    cursor = conn.cursor()
    return conn, cursor


def general_csv(host, dbname, user, passwork):
    EXPORT_DIR = "exportResult/"

    list = ['s_yucho.t_input_accountlist_yucho_tmp', 's_togo.t_maintenance_schedule_master', 's_yusei.t_input_yusei_last_upd_master', 's_teikyo.t_output_master_vip', 's_teikyo.t_output_master_yubin', 's_togo.t_agree_history_yubin', 's_togo.t_agree_history_yucho', 's_togo.t_agree_history_yusei', 's_togo.t_grayzone_result_master', 's_togo.t_input_agree_yusei_tmp', 's_togo.t_maintenance_nayose_result_work', 's_togo.t_maintenance_nayose_work', 's_togo.t_nayose_create_work', 's_togo.t_nayose_result', 's_togo.t_nayose_result_work', 's_togo.t_nayose_unuse_master', 's_togo.t_nayose_update_work', 's_yubin.t_input_agree_yubin_tmp', 's_yubin.t_zokusei_clean_master_yubin', 's_yubin.t_zokusei_history_yubin', 's_yucho.t_accountlist_history_yucho', 's_yucho.t_vip_detail_history_yucho', 's_yucho.t_vip_detail_master_yucho', 's_yucho.t_vip_year_history_yucho', 's_yucho.t_vip_yeardetail_history_yucho', 's_yucho.t_vip_yeardetail_master_yucho', 's_yusei.t_input_address_yusei_tmp',
        's_yusei.t_input_keiyaku_yusei_tmp', 's_yusei.t_input_login_yusei_tmp', 's_yusei.t_keiyaku_history_yusei', 's_kanpo.t_input_keiyaku_kanpo_tmp', 's_kanpo.t_input_bef_tokuyaku_kanpo_tmp', 's_togo.t_agree_history_kanpo', 's_kanpo.t_zokusei_history_kanpo', 's_kanpo.t_zokusei_ind_history_kanpo', 's_kanpo.t_keiyaku_history_kanpo', 's_kanpo.t_tokuyaku_history_kanpo', 's_kanpo.t_kankeisha_history_kanpo', 's_kanpo.t_insurance_history_kanpo', 's_kanpo.t_reborn_history_kanpo', 's_kanpo.t_bef_tokuyaku_history_kanpo', 's_kanpo.t_address_history_kanpo', 's_kanpo.t_post_history_kanpo', 's_kanpo.t_keiyaku_kind_history_kanpo', 's_kanpo.t_tokuyaku_kind_history_kanpo', 's_togo.t_agree_master_kanpo', 's_kanpo.t_zokusei_master_kanpo', 's_kanpo.t_zokusei_ind_master_kanpo', 's_kanpo.t_keiyaku_master_kanpo', 's_kanpo.t_tokuyaku_master_kanpo', 's_kanpo.t_kankeisha_master_kanpo', 's_kanpo.t_insurance_master_kanpo', 's_kanpo.t_reborn_master_kanpo', 's_kanpo.t_bef_tokuyaku_master_kanpo',
        's_kanpo.t_address_master_kanpo', 's_kanpo.t_post_master_kanpo', 's_kanpo.t_keiyaku_kind_master_kanpo', 's_kanpo.t_tokuyaku_kind_master_kanpo', 's_kanpo.t_kinyu_agency_master_kanpo', 's_kanpo.t_zokusei_clean_master_kanpo', 's_teikyo.t_output_master_yucho_kanpo', 's_yusei.t_input_workplace_yusei_tmp', 's_yusei.t_input_moving_rel_yusei_tmp', 's_yusei.t_moving_rel_history_yusei', 's_yusei.t_moving_rel_master_yusei', 's_yusei.t_user_post_master_yusei', 's_yusei.t_post_master_yusei', 's_yusei.t_relationship_master_yusei', 's_yusei.t_login_master_yusei', 's_yusei.t_family_member_master_yusei', 's_yusei.t_input_basic_yusei_tmp', 's_togo.t_error_log', 's_yucho.t_input_vip_year_yucho_tmp', 's_yucho.t_input_vip_yeardetail_yucho_tmp', 's_yucho.t_input_vip_detail_yucho_tmp', 's_togo.t_input_agree_yucho_tmp', 's_kanpo.t_insurance_no_list_kanpo', 's_kanpo.t_input_kankeisha_kanpo_tmp', 's_kanpo.t_input_tokuyaku_kanpo_tmp', 's_kanpo.t_input_reborn_kanpo_tmp',
        's_kanpo.t_input_tokuyaku_kind_kanpo_tmp', 's_kanpo.t_input_insurance_kanpo_tmp', 's_kanpo.t_input_keiyaku_kind_kanpo_tmp', 's_kanpo.t_input_zokusei_kanpo_tmp', 's_kanpo.t_input_kinyu_agency_kanpo_tmp', 's_kanpo.t_input_zokusei_ind_kanpo_tmp', 's_togo.t_input_agree_kanpo_tmp', 's_kanpo.t_input_address_kanpo_tmp', 's_kanpo.t_input_post_kanpo_tmp', 's_kanpo.t_kinyu_agency_history_kanpo', 's_yucho.t_accountlist_master_yucho', 's_togo.t_agree_master_group', 's_togo.t_agree_master_yubin', 's_togo.t_agree_master_yucho', 's_togo.t_agree_master_yusei', 's_yusei.t_keiyaku_master_yusei', 's_yucho.t_vip_year_master_yucho', 's_yucho.t_zokusei_clean_master_yucho', 's_yusei.t_zokusei_clean_master_yusei', 's_yubin.t_zokusei_master_yubin', ]
    try:
        #DB接続
        conn, cursor = get_db_connect(host, dbname, user, passwork)
        print("DB接続に成功しました。")
        if conn and cursor:
            for file in list:
                table_name = file.split("-")[0]
                query = f"SELECT * FROM {table_name};"
                cursor.execute(query)
                record_cnt = cursor.rowcount
                rows = cursor.fetchall()
                columns = [desc[0] for desc in cursor.description]
                df = pd.DataFrame(rows, columns=columns)

                sc = ['CUSTOMER_ID', 'YU_ID', 'CUSTOMER_CODE', 'KOZA_KIGO_NO']
                arr = []
                for cols in df.columns:
                    if cols not in sc:
                        arr.append(cols)
                df = df.sort_values(by=arr)

                record_count = len(df)

                if record_count > 0:
                    output_base = file

                    output_file = f"{output_base}-{record_count}件.csv"
                    if not os.path.exists(EXPORT_DIR):
                        os.makedirs(EXPORT_DIR)

                    new_full_path = os.path.join(EXPORT_DIR, output_file)

                    df.to_csv(new_full_path, index=False, encoding='utf-8', quoting=1)

                    # os.remove(f"{CSV_DIR}{file}")

                    print(f"データ出力しました。{output_file}")

    except Exception as e:
        # ジョブ異常終了ログを出力する
        logger.error(f"{e}")
        #ロールバックする
        conn.rollback()
        raise

    finally:
        if cursor:
            cursor.close()
            print("カーソルをクローズしました。")
        if conn:
            conn.close()
            print("DB接続をクローズしました。")

def main():
    if len(sys.argv) != 5:
        print("Usage: script.py <arg1> <arg2> <arg3> <arg4>")
        sys.exit(1)

    host, dbname, user, passwork = sys.argv[1:5]
    general_csv(host, dbname, user, passwork)


if __name__ == "__main__":
    main()
