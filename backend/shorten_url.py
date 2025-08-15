import json
import boto3
import string
import random

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ShortUrls')  # ✅ Correct table name

def generate_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))

def lambda_handler(event, context):
    headers = {
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "OPTIONS,POST",
        "Access-Control-Allow-Headers": "Content-Type"
    }

    # Handle CORS preflight request
    if event.get("httpMethod") == "OPTIONS":
        return {"statusCode": 200, "headers": headers}

    try:
        body = json.loads(event['body'])
        long_url = body.get('long_url')
        if not long_url:
            return {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps({"error": "Missing long_url"})
            }

        # Generate short code and store in DynamoDB
        code = generate_code()
        table.put_item(Item={'shortCode': code, 'longUrl': long_url})  # ✅ Correct keys

        # Construct short URL using API Gateway host + stage
        domain = event["headers"].get("Host")
        stage = event["requestContext"].get("stage")
        short_url = f"https://{domain}/{stage}/{code}"

        return {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps({"short_url": short_url})
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": headers,
            "body": json.dumps({"error": str(e)})
        }
