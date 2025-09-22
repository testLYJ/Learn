import sys
import urllib3
import json
from datetime import datetime, timedelta

from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

from adh_ingestion.util.s3_functions import load_sql, delete_file, copy_file


## @params: [JOB_NAME]
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'environment', 'region', 'account_name', 'SNS_topic_DataEngineer'])

job_id=args['JOB_ID']
job_run_id=args['JOB_RUN_ID']
job_name = args['JOB_NAME']
environment = args['environment']
region=args['region'] #'us-east-1'
account_name=args['account_name'] 
SNS_topic_DataEngineer = args['SNS_topic_DataEngineer']


sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(job_name, args)

sns_list = []
SNS_topic_DE_Arn ='arn:aws:sns:' + region + ':' + account_name + ':' + SNS_topic_DataEngineer

## setting the domain for upload to penguin
if environment == 'prod':
    domain = "penguin-api.apps.bsci.com"
else:
    domain = "penguin-api.stage-ap.apps.bsci.com"

url_address = f"https://{domain}/jp/sap-service/eai/cost-center-master/upsert"

## settings for transformation sql and output gateway folder
s3_bucket_name =  'edh.tenant.apacdatahub.' + environment
sql_dir = 'deploy/dml/gateway/outbound/penguin/JP_cost_center_master.sql'
transformation_sql = load_sql(sql_dir, s3_bucket_name)

archive_date = (datetime.now() + timedelta(hours=8)).strftime('%Y-%m-%d')
outbound_dir = 'gateway/outbound/source/penguin/cost_center_master/jp/'
outbound_archive_dir = 'gateway/outbound/archive/penguin/cost_center_master/jp/' + 'archive_date=' + archive_date + '/'

## archive data
delete_file(outbound_archive_dir, s3_bucket_name)
copy_file(outbound_dir,outbound_archive_dir,s3_bucket_name,s3_bucket_name)
print("file archived to " + outbound_archive_dir)

## prepare output_date
df_output = spark.sql(transformation_sql)
print("prepare output_date complete")

## write to outbound folder
df_output.write.mode("overwrite").format("parquet") \
    .save('s3://' + s3_bucket_name + '/' + outbound_dir)   
print("write to outbound folder complete")

## load api
json_list = df_output.toJSON().map(lambda j: json.loads(j)).collect()
http = urllib3.PoolManager()
r = http.request('POST', url_address,
    headers={'Accept': 'application/json', 'Content-Type': 'application/json'},
    body=json.dumps(json_list))

print("length of upload:", len(json_list))
print(r.status, r.headers, r.data)

if r.status != 200 or json.loads(r.data.decode('utf-8'))['status'] != "SUCCESS":
    raise Exception("API returns status as failed")

