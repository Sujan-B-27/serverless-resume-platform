variable "aws_region" {
  description = "AWS region"
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project name for resource naming"
  default     = "resume-platform"
}

variable "domain_name" {
  description = "Custom domain name (optional)"
  default     = ""
}