
import boto3

dynamodb = boto3.resource(
    "dynamodb",
    region_name="us-east-1"
)

table = dynamodb.Table("edge-sense-sensor-data")

response = table.scan(
    ProjectionExpression="sensor_id, #ts",
    ExpressionAttributeNames={
        "#ts": "timestamp"
    }
)

items = response.get("Items", [])

while "LastEvaluatedKey" in response:

    response = table.scan(
        ProjectionExpression="sensor_id, #ts",
        ExpressionAttributeNames={
            "#ts": "timestamp"
        },
        ExclusiveStartKey=response["LastEvaluatedKey"]
    )

    items.extend(response.get("Items", []))


print(f"Found {len(items)} items.")

with table.batch_writer() as batch:

    for item in items:

        batch.delete_item(
            Key={
                "sensor_id": item["sensor_id"],
                "timestamp": item["timestamp"]
            }
        )


print("DynamoDB table cleared successfully.")
