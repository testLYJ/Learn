import boto3

# Let's use Amazon S3
s3 = boto3.resource('s3')

with open('../pandasTest/nba.csv','rb') as data:
    s3.Bucket('my-bucket').put_object(Key='nba.csv', Body=data)