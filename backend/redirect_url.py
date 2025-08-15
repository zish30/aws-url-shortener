import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ShortUrls')  # ✅ Same table

def lambda_handler(event, context):
    try:
        code = event['pathParameters']['code']
        result = table.get_item(Key={'shortCode': code})  # ✅ Same key as used in shorten_url

        if 'Item' not in result:
            return {
                "statusCode": 404,
                "body": "Short URL not found"
            }

        return {
            "statusCode": 301,
            "headers": {
                "Location": result['Item']['longUrl']  # ✅ Field match
            }
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": f"Internal server error: {str(e)}"
        }
