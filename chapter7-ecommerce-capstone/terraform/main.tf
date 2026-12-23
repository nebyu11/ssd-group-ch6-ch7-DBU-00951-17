# Chapter 7 Reference Architecture — Hardened E-Commerce Infrastructure (Terraform)
resource "aws_s3_bucket" "immutable_logs" {
  bucket = "ecommerce-ssd-immutable-audit-logs"
}

resource "aws_s3_bucket_public_access_block" "immutable_logs" {
  bucket                  = aws_s3_bucket.immutable_logs.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_versioning" "immutable_logs" {
  bucket = aws_s3_bucket.immutable_logs.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "immutable_logs" {
  bucket = aws_s3_bucket.immutable_logs.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_iam_policy" "app_secrets_read" {
  name = "ecommerce-app-secrets-read-only"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["secretsmanager:GetSecretValue"]
      Resource = "arn:aws:secretsmanager:us-east-1:123456789012:secret:ecommerce/prod/*"
    }]
  })
}

resource "aws_security_group" "db_private" {
  name        = "ecommerce-db-private-sg"
  description = "Allow PostgreSQL strictly from private app subnet"
  ingress {
    description = "Postgres from app tier only"
    from_port   = 5432
    to_port     = 5432
    protocol    = "tcp"
    cidr_blocks = ["10.0.20.0/24"]
  }
}
