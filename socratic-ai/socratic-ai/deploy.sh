#!/bin/bash
# SocraticAI — Google Cloud Run Deployment Script
#
# PREREQUISITES (one-time setup):
# 1. Install gcloud CLI: https://cloud.google.com/sdk/docs/install
# 2. Create a GCP project: https://console.cloud.google.com
# 3. Enable billing on your project
# 4. Get a Gemini API key: https://aistudio.google.com/apikey
#
# USAGE:
#   export GCP_PROJECT_ID=your-project-id
#   export GOOGLE_API_KEY=your-gemini-api-key
#   chmod +x deploy.sh
#   ./deploy.sh

set -e

PROJECT_ID="${GCP_PROJECT_ID:?Set GCP_PROJECT_ID}"
REGION="us-central1"
SERVICE_NAME="socratic-ai"
GEMINI_API_KEY="${GOOGLE_API_KEY:?Set GOOGLE_API_KEY}"

echo "=============================================="
echo "  SocraticAI — Cloud Run Deployment"
echo "=============================================="
echo "Project:  $PROJECT_ID"
echo "Region:   $REGION"
echo ""

# Authenticate
gcloud config set project $PROJECT_ID

# Enable APIs
echo "Enabling required APIs..."
gcloud services enable \
    run.googleapis.com \
    cloudbuild.googleapis.com \
    aiplatform.googleapis.com

# Deploy
echo "Building and deploying (3-5 min)..."
gcloud run deploy $SERVICE_NAME \
    --source . \
    --region $REGION \
    --allow-unauthenticated \
    --port 8000 \
    --memory 2Gi \
    --cpu 2 \
    --timeout 3600 \
    --set-env-vars="GOOGLE_API_KEY=$GEMINI_API_KEY,GOOGLE_GENAI_USE_VERTEXAI=FALSE,RESEARCH_AGENT_URL=http://localhost:10001,QUIZ_AGENT_URL=http://localhost:10002,ANALOGY_AGENT_URL=http://localhost:10003"

SERVICE_URL=$(gcloud run services describe $SERVICE_NAME --region $REGION --format 'value(status.url)')
echo ""
echo "✅ Live at: $SERVICE_URL"
echo ""
echo "📹 Now record GCP console for hackathon proof!"
echo "   https://console.cloud.google.com/run"
