import uuid

from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import *
from pyspark.context import SparkContext
import boto3
from datetime import datetime
import json


args = getResolvedOptions(sys.argv,
                          [
                              'JOB_NAME',
                              'environment',
                              'account_name',
                              'SNS_topic_DataSteward',
                              'region_group'
                          ]
                          )

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

environment = args['environment']
job_name = args['JOB_NAME']
account_name = args['account_name']
SNS_topic_General = args['SNS_topic_DataSteward']
region_group = args['region_group']
SNS_topic_Arn = 'arn:aws:sns:us-east-1:' + account_name + ':' + SNS_topic_General

if environment == 'dev':
    penguin_bucket_name = 'project-penguin20211104153205375200000003'
elif environment == 'test':
    # penguin_bucket_name = 'project-penguin20211028141250457800000003'
    penguin_bucket_name = 'project-penguin-stage20240801121918705800000002'
elif environment == 'prod':
    penguin_bucket_name = 'project-penguin20220222220838530700000004'
else:
    raise ValueError("Invalid environment")

s3_client = boto3.client("s3")
s3_resource = boto3.resource('s3')
sns_client = boto3.client("sns")
dynamodb_resource = boto3.resource('dynamodb')

database_name = 'edh_apacdatahub_sap_target'
table_name = 'tgt_customer_knvh'

bucket_name = 'edh.tenant.apacdatahub.' + environment

rename_col_file_key = "deploy/conf/penguin_customer/customer_hierarchy_parameter.json"
rename_col_content_object = s3_resource.Object(bucket_name, rename_col_file_key)
rename_col_file_content = rename_col_content_object.get()['Body'].read().decode('utf-8')
rename_col_json_content = json.loads(rename_col_file_content)

region_mapping = rename_col_json_content["region_mapping"]
Customer_Hierarchy_Bucket = rename_col_json_content["Customer_Hierarchy_Bucket"]

# 将区域字符串转换为映射后的区域列表。
def get_region(regions: str) -> list:
    region_list = []
    region = regions.split(",")
    for r in region:
        # 获取区域映射，如果没有找到则返回原始区域。
        # 区域映射（Region Mapping）是一种将输入的区域标识符（通常是字符串）转换为另一种形式或标准化形式的过程。在你的代码中，区域映射主要用于将传入的区域标识符转换为一个标准的或预定义的值，这样可以确保在处理数据时使用统一的区域标识符。
        # 区域标识符用于唯一标识某个地理区域或业务区域的字符串或代码。在不同的系统和上下文中，区域标识符可以有不同的形式和用途。在你的代码中，区域标识符用于标识不同的业务区域或地理区域，以便在数据处理过程中进行过滤和分类。
        region_list.append(region_mapping.get(r, f"'{r}'"))
    return region_list

# 删除指定前缀下的所有文件。
def delete_files_in_prefix(bk, prefix):
    # bk：S3 存储桶名称。
    # prefix：文件前缀。
    # List all objects under the given prefix
    response = s3_client.list_objects_v2(Bucket=bk, Prefix=prefix)

    if 'Contents' in response:
        for obj in response['Contents']:
            print(f"Deleting {obj['Key']}")
            s3_client.delete_object(Bucket=bk, Key=obj['Key'])
        print(f"All files under the prefix '{prefix}' have been deleted.")
    else:
        print(f"No files found under the prefix '{prefix}'.")


try:
    print("Starting the job")

    now = datetime.now()
    current_date = now.strftime("%Y.%m.%d")
    date_path = now.strftime("%Y%m%d")

    print("Load the dim_customer_hierarchy_all_region table from Glue catalog")
    # Load the dim_customer_hierarchy_all_region table from Glue catalog
    # 从 Glue 数据目录中加载数据，创建一个 DynamicFrame。
    knvh_dynamic_frame = glueContext.create_dynamic_frame.from_catalog(
        database=database_name,
        table_name=table_name
    )

    print("Convert the DynamicFrame to a DataFrame")
    # Convert the DynamicFrame to a DataFrame
    # 转换为df
    knvh_df = knvh_dynamic_frame.toDF()

    print("Create temp table")

    # Create temp table
    # 创建临时表
    knvh_df.createOrReplaceTempView("knvh_temp_table")
    # 处理每个区域的数据
    # enumerate 是 Python 中的一个内置函数，用于在遍历迭代对象（如列表、元组、字符串等）时同时获取元素及其索引。
    for index, adh_region in enumerate(get_region(region_group)):

        print(f"Start processing {adh_region} data")

        consolidated_df = spark.sql(f"""
            SELECT
                hityp as hityp, 
                kunnr as kunnr, 
                vkorg as vkorg, 
                vtweg as vtweg, 
                spart as spart, 
                datab as datab, 
                int(batchid) as batchid, 
                int(di_sequence_number) as di_sequence_number, 
                edh_active_indicator as edh_active_indicator,
                datbi as datbi, 
                hkunnr as hkunnr, 
                hvkorg as hvkorg, 
                hvtweg as hvtweg, 
                hspart as hspart, 
                int(grpno) as grpno, 
                bokre as bokre, 
                prfre as prfre, 
                int(hzuor) as hzuor,
                adh_region as adh_region
            FROM knvh_temp_table
            WHERE 
                hityp = 'Z' AND adh_region in ({adh_region}) 
                -- AND TO_DATE(datab, 'yyyy-MM-dd') <= TO_DATE('""" + current_date + """', 'yyyy.MM.dd')  -- dev
                -- AND TO_DATE(datbi, 'yyyy-MM-dd') >= TO_DATE('""" + current_date + """', 'yyyy.MM.dd')  -- dev
                AND TO_DATE(datab, 'yyyy.MM.dd') <= TO_DATE('""" + current_date + """', 'yyyy.MM.dd')
                AND TO_DATE(datbi, 'yyyy.MM.dd') >= TO_DATE('""" + current_date + """', 'yyyy.MM.dd') 
        """).cache()

        # consolidated_df.show()

        print(f"{adh_region} Data Validation")
        # Data Validation
        output_number_of_rows = consolidated_df.count()

        filename = f"part-00000-{uuid.uuid4()}.json"
        s3_outbound_key = f'gateway/outbound/source/{Customer_Hierarchy_Bucket.replace("adh_data", "penguin_data")}/{region_group.split(",")[index]}/{date_path}/'
        s3_output_key = f'{Customer_Hierarchy_Bucket}/{region_group.split(",")[index]}/{date_path}/'

        delete_files_in_prefix(bucket_name, s3_outbound_key)
        delete_files_in_prefix(penguin_bucket_name, s3_output_key)

        if output_number_of_rows > 0:
            print(table_name + " - " + str(output_number_of_rows) + " rows returned.")

            # json_output_path = f's3://{penguin_bucket_name}/{Customer_Hierarchy_Bucket}/{region_group.split(",")[index]}/{date_path}/'
            # json_outbound_path = f's3://{bucket_name}/gateway/outbound/source/{Customer_Hierarchy_Bucket.replace("adh_data", "penguin_data")}/{region_group.split(",")[index]}/{date_path}/'

            for orginal_name, rename_to in rename_col_json_content["Customer_Hierarchy"].items():
                consolidated_df = consolidated_df.withColumnRenamed(orginal_name, rename_to)

            print("output into json_output folder")
            # output into json_output folder
            # consolidated_df.repartition(1).write.format("json").mode("overwrite").save(json_outbound_path)
            # consolidated_df.repartition(1).write.format("json").mode("overwrite").save(json_output_path)

            # Convert DataFrame to JSON Lines and collect it
            json_lines = consolidated_df.toJSON().collect()

            # Convert the list of JSON Lines to a standard JSON array
            json_array = [json.loads(line) for line in json_lines]
            json_str = json.dumps(json_array, indent=4)

            s3_client.put_object(Bucket=bucket_name, Key=s3_outbound_key+filename, Body=json_str)
            print(f"JSON file uploaded successfully to s3://{bucket_name}/{s3_outbound_key}")

            s3_client.put_object(Bucket=penguin_bucket_name, Key=s3_output_key+filename, Body=json_str)
            print(f"JSON file uploaded successfully to s3://{penguin_bucket_name}/{s3_output_key}")

        else:
            print(table_name + " - No row returned.")

            sns_client.publish(
                TopicArn=SNS_topic_Arn,
                Message="Hi,\n\nWarning Message: " + table_name + f"({adh_region})" + " - No row returned." + "\n\nRegards,\nAPAC Data Hub Support Team",
                Subject='(' + environment.upper() + ') Glue Job No row returned: ' + job_name
            )

        consolidated_df.unpersist()

except Exception as e:

    ErrorMsg = str(e)

    sns_client.publish(
        TopicArn=SNS_topic_Arn,
        Message="Hi,\n\nError Message: " + ErrorMsg + "\n\nRegards,\nAPAC Data Hub Support Team",
        Subject='(' + environment.upper() + ') Glue Job Failure: ' + job_name
    )
    raise

job.commit()
