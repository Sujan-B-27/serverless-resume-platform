output "s3_bucket_name" {
  value = aws_s3_bucket.resume_bucket.bucket
}

output "cloudfront_distribution_id" {
  value = aws_cloudfront_distribution.resume_distribution.id
}

output "cloudfront_domain_name" {
  value = aws_cloudfront_distribution.resume_distribution.domain_name
}

output "api_gateway_url" {
  value = "${aws_api_gateway_stage.prod.invoke_url}/visitor"
}

output "lambda_function_name" {
  value = aws_lambda_function.visitor_lambda.function_name
}

output "dynamodb_table_name" {
  value = aws_dynamodb_table.visitor_table.name
}