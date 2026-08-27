#!/usr/bin/env bash
# One-time GCP project setup for the model migration POC.
# Run against a project where you have Owner/Editor, or ask an admin to run
# the IAM-granting lines. Safe to re-run (idempotent gcloud calls).
set -euo pipefail

PROJECT_ID="${GCP_PROJECT_ID:?set GCP_PROJECT_ID}"
REGION="${GCP_REGION:-us-central1}"
BUCKET="${GCS_BUCKET:?set GCS_BUCKET}"
DATASET="${BQ_DATASET:-model_migration}"
SERVICE_ACCOUNT="${SERVICE_ACCOUNT:-model-migration-sa}"

gcloud config set project "$PROJECT_ID"

echo "Enabling required APIs..."
gcloud services enable \
  run.googleapis.com \
  aiplatform.googleapis.com \
  bigquery.googleapis.com \
  storage.googleapis.com \
  cloudbuild.googleapis.com \
  artifactregistry.googleapis.com

echo "Creating GCS bucket gs://$BUCKET (if not exists)..."
gsutil mb -l "$REGION" "gs://$BUCKET" || echo "bucket may already exist"

echo "Creating BigQuery dataset $DATASET (if not exists)..."
bq mk --dataset --location="$REGION" "$PROJECT_ID:$DATASET" || echo "dataset may already exist"

echo "Creating service account $SERVICE_ACCOUNT..."
gcloud iam service-accounts create "$SERVICE_ACCOUNT" \
  --display-name="Model Migration Pipeline SA" || echo "service account may already exist"

SA_EMAIL="$SERVICE_ACCOUNT@$PROJECT_ID.iam.gserviceaccount.com"

echo "Granting IAM roles to $SA_EMAIL..."
for ROLE in \
  roles/storage.objectAdmin \
  roles/bigquery.dataEditor \
  roles/bigquery.jobUser \
  roles/aiplatform.user \
  roles/run.invoker \
  roles/logging.logWriter; do
  gcloud projects add-iam-policy-binding "$PROJECT_ID" \
    --member="serviceAccount:$SA_EMAIL" \
    --role="$ROLE" \
    --quiet
done

echo "Done. Deploy the backend to Cloud Run with:"
echo "  gcloud run deploy model-migration-api \\"
echo "    --source backend \\"
echo "    --region $REGION \\"
echo "    --service-account $SA_EMAIL \\"
echo "    --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,GCP_REGION=$REGION,GCS_BUCKET=$BUCKET,BQ_DATASET=$DATASET,USE_LOCAL_EMULATION=false \\"
echo "    --allow-unauthenticated"
