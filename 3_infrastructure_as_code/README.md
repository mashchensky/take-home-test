# Infrastructure as Code (IaC)

Using terraform I provisioned following AWS resources:
- VPC with public, private and infra subnets
- EKS cluster with 4 nodes and NGINX ingress


# Store Terraform state remotely
I set remote backend for Terraform state, but it requires 2 manual steps.

## 1. Create an S3 bucket

Create an S3 bucket to store Terraform state files:

```
aws s3api create-bucket \
  --bucket terraform-state-pmashchenskiy \
  --region eu-north-1 \
  --create-bucket-configuration LocationConstraint=eu-north-1 \
  --versioning-configuration Status=Enabled
```

## 2. Create the IAM policy

Create the IAM policy to grant terraform access to Terraform state files

```
aws iam create-policy \
  --policy-name TerraformStateAccess \
  --policy-document file://terraform-state-policy.json
```