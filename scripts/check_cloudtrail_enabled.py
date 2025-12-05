import boto3

def check_cloudtrail_enabled():
    client = boto3.client('cloudtrail')
    trails = client.describe_trails()['trailList']

    if len(trails) > 0:
        return "PASS"
    else:
        return "FAIL"

print(check_cloudtrail_enabled())
