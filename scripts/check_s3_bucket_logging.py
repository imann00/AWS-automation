import boto3

def check_s3_bucket_logging():
    s3 = boto3.client('s3')
    buckets = s3.list_buckets()['Buckets']

    for b in buckets:
        name = b['Name']
        logging = s3.get_bucket_logging(Bucket=name)

        if 'LoggingEnabled' not in logging:
            return f"FAIL - Logging not enabled for bucket {name}"

    return "PASS - Logging enabled on all buckets"

print(check_s3_bucket_logging())
