import boto3

def check_cloudtrail_encryption():
    client = boto3.client('cloudtrail')
    trails = client.describe_trails()['trailList']

    if not trails:
        return "FAIL - No trails found"

    for t in trails:
        # Vérifie si KmsKeyId est présent (chiffrement activé)
        if 'KmsKeyId' not in t or not t['KmsKeyId']:
            return "FAIL - Trail not encrypted"
    
    return "PASS - All trails encrypted"

print(check_cloudtrail_encryption())
