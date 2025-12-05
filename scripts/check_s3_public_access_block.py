import boto3

def check_s3_public_access_block():
    s3 = boto3.client('s3')
    buckets = s3.list_buckets()['Buckets']

    for b in buckets:
        name = b['Name']
        config = s3.get_public_access_block(Bucket=name)
        rules = config['PublicAccessBlockConfiguration']

        if not all(rules.values()):
            return f"FAIL - Public access not fully blocked on bucket {name}"

    return "PASS - All buckets block public access"

print(check_s3_public_access_block())
