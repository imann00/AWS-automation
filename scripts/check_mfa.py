import boto3

def check_root_mfa():
    client = boto3.client("iam")
    response = client.get_account_summary()
    mfa_enabled = response["SummaryMap"]["AccountMFAEnabled"]

    if mfa_enabled == 1:
        return "OK - Root MFA is enabled"
    else:
        return "NOT OK - Root MFA is NOT enabled"

print(check_root_mfa())
