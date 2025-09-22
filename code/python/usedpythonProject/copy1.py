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

from inital import job_run_id, glueContext

args = getResolvedOptions(sys.argv,['JOB_NAME','environment','region','account_name','SNS_topic'])

job_id = args['JOB_ID']
job_run_id = args['JOB_RUN_ID']
job_name = args['JOB_NAME']
environment = args['environment']
region=args['region'] #'us-east-1'
account_name=args['account_name']
SNS_topic_DataEngineer = args['SNS_topic_DataEngineer']

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = JOB(glueContext)
job.init()



