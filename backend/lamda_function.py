import json
import boto3
import os

dynamodb = boto3.resource('dynamodb')
table_name = os.environ.get('TABLE_NAME', 'visitor-count')
table = dynamodb.Table(table_name)

def lambda_handler(event, context):
    """
    Lambda function to handle visitor count:
    - GET: Retrieve current count
    - POST: Increment count and return new value
    """
    try:
        http_method = event.get('httpMethod', 'GET')
        
        if http_method == 'GET':
            # Get current count
            response = table.get_item(Key={'id': 'visitor_count'})
            count = response.get('Item', {}).get('count', 0)
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({'count': count})
            }
        
        elif http_method == 'POST':
            # Increment count
            response = table.update_item(
                Key={'id': 'visitor_count'},
                UpdateExpression='ADD count :inc',
                ExpressionAttributeValues={':inc': 1},
                ReturnValues='UPDATED_NEW'
            )
            new_count = response['Attributes']['count']
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({'count': new_count})
            }
        
        else:
            return {
                'statusCode': 405,
                'body': json.dumps({'error': 'Method not allowed'})
            }
            
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }