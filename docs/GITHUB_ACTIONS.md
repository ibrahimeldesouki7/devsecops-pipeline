# GitHub Actions configuration

Workflow: [devsecops.yml](../.github/workflows/devsecops.yml)

## Required configuration

Repository secrets:
- `AWS_ROLE_ARN`: IAM role assumed through GitHub OIDC for ECR and SSM.
- `DEFECTDOJO_API_TOKEN`: DefectDojo API token (optional; report import is skipped if absent).
- `TEST_INSTANCE_ID`: EC2 instance ID used by the optional SSM test deployment.

Repository variables:
- `AWS_REGION`: AWS region.
- `JUICE_SHOP_ECR_REPOSITORY`: optional ECR repository name; defaults to `juice-shop`.
- `DEFECTDOJO_API_URL`: optional DefectDojo import-scan endpoint.
- `DEFECTDOJO_ENGAGEMENT_ID`: optional DefectDojo engagement ID; defaults to `20`.
- `TEST_APP_URL`: optional full URL of the deployed test application, including scheme and port.

Create GitHub Environments named `test` and `production`; add approval protection as appropriate. Test deployment is manual. The original production job only printed a message, so the migrated production job remains an explicit placeholder and does not deploy anything.

**Security action required:** revoke the DefectDojo token previously embedded in `upload_reports.py` and create a new token. The script now reads it from `DEFECTDOJO_API_TOKEN`; the old value may remain in Git history and must be treated as compromised.
