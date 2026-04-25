#!/bin/bash

# ─────────────────────────────────────────────
# MindFlow — GCP Cloud Run Deployment Script
# ─────────────────────────────────────────────

# ⚠️ FILL THESE IN BEFORE RUNNING
PROJECT_ID="your-gcp-project-id"
ANTHROPIC_API_KEY="your-anthropic-api-key"

# Fixed config
SERVICE_NAME="mindflow"
REGION="asia-south1"        # Mumbai — closest to Hyderabad
IMAGE="gcr.io/$PROJECT_ID/$SERVICE_NAME"

echo "🌊 Starting MindFlow deployment to GCP Cloud Run..."
echo "📍 Region: $REGION"
echo "📦 Project: $PROJECT_ID"

# Step 1 — Set active project
echo ""
echo "▶ Step 1: Setting GCP project..."
gcloud config set project $PROJECT_ID

# Step 2 — Enable required APIs
echo ""
echo "▶ Step 2: Enabling required GCP APIs..."
gcloud services enable \
  cloudbuild.googleapis.com \
  run.googleapis.com \
  containerregistry.googleapis.com

# Step 3 — Build and push Docker image
echo ""
echo "▶ Step 3: Building and pushing Docker image..."
gcloud builds submit --tag $IMAGE

# Step 4 — Deploy to Cloud Run
echo ""
echo "▶ Step 4: Deploying to Cloud Run..."
gcloud run deploy $SERVICE_NAME \
  --image $IMAGE \
  --platform managed \
  --region $REGION \
  --allow-unauthenticated \
  --port 8080 \
  --memory 1Gi \
  --cpu 1 \
  --min-instances 0 \
  --max-instances 3 \
  --set-env-vars ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY

# Step 5 — Get the deployed URL
echo ""
echo "✅ Deployment complete!"
echo "🌐 Your MindFlow URL:"
gcloud run services describe $SERVICE_NAME \
  --region $REGION \
  --format "value(status.url)"