# DynamoDB table for visitor count
resource "aws_dynamodb_table" "visitor_table" {
  name           = "visitor-count"
  billing_mode   = "PAY_PER_REQUEST"
  hash_key       = "id"

  attribute {
    name = "id"
    type = "S"
  }

  tags = {
    Name = "${var.project_name}-visitor-table"
  }
}

# Initialize with a default visitor count
resource "aws_dynamodb_table_item" "visitor_count" {
  table_name = aws_dynamodb_table.visitor_table.name
  hash_key   = aws_dynamodb_table.visitor_table.hash_key

  item = jsonencode({
    "id" : { "S" : "visitor_count" },
    "count" : { "N" : "0" }
  })

  depends_on = [aws_dynamodb_table.visitor_table]
}