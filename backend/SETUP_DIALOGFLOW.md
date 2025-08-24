# Dialogflow Setup Guide

## Current Issue
The Dialogflow integration is failing with "ACCESS_TOKEN_EXPIRED" error. This guide will help you fix this step by step.

## Step 1: Verify Google Cloud Project Setup

1. **Go to Google Cloud Console**: https://console.cloud.google.com/
2. **Select your project**: `mira-chatbot-rsll`
3. **Enable Dialogflow API**:
   - Go to "APIs & Services" > "Library"
   - Search for "Dialogflow API"
   - Click "Enable"

## Step 2: Check Service Account Permissions

1. **Go to IAM & Admin** > **Service Accounts**
2. **Find your service account**: `dialogflow-integration@mira-chatbot-rsll.iam.gserviceaccount.com`
3. **Check roles**: Make sure it has these roles:
   - Dialogflow API Admin
   - Dialogflow Console Agent Editor
   - Service Account Token Creator

## Step 3: Regenerate Service Account Key (if needed)

1. **Go to the service account page**
2. **Click on "Keys" tab**
3. **Click "Add Key" > "Create new key"**
4. **Choose JSON format**
5. **Download the new key file**
6. **Replace the existing file**: `mira-chatbot-rsll-be1e9d228d0f.json`

## Step 4: Test the Connection

Run the test script:
```bash
python test_dialogflow_connection.py
```

## Step 5: Alternative Solutions

### Option A: Use Application Default Credentials
```bash
# Install Google Cloud SDK
winget install Google.CloudSDK

# Restart your terminal/PowerShell

# Authenticate with service account
gcloud auth activate-service-account --key-file=mira-chatbot-rsll-be1e9d228d0f.json

# Set the project
gcloud config set project mira-chatbot-rsll
```

### Option B: Use Environment Variables
Create a `.env` file in the backend directory:
```
GOOGLE_APPLICATION_CREDENTIALS=./mira-chatbot-rsll-be1e9d228d0f.json
DIALOGFLOW_PROJECT_ID=mira-chatbot-rsll
```

### Option C: Manual Authentication
If the service account is expired, you can:
1. Create a new service account
2. Download new credentials
3. Update the code to use the new file

## Step 6: Verify Dialogflow Agent

1. **Go to Dialogflow Console**: https://dialogflow.cloud.google.com/
2. **Select your project**: `mira-chatbot-rsll`
3. **Check if you have an agent created**
4. **If no agent exists, create one**:
   - Click "Create Agent"
   - Name: "Food Ordering Bot"
   - Default language: English
   - Time zone: Your timezone

## Step 7: Test with Simple Intent

Create a simple intent in Dialogflow:
1. **Go to Intents**
2. **Create Intent**: "greeting"
3. **Training phrases**: "hello", "hi", "hey"
4. **Responses**: "Hello! How can I help you order food today?"
5. **Save and train**

## Troubleshooting

### Error: ACCESS_TOKEN_EXPIRED
- The service account key has expired
- Solution: Regenerate the service account key

### Error: 401 Unauthenticated
- The service account doesn't have proper permissions
- Solution: Add Dialogflow API roles to the service account

### Error: Project not found
- The project ID is incorrect
- Solution: Verify the project ID in Google Cloud Console

### Error: API not enabled
- Dialogflow API is not enabled
- Solution: Enable Dialogflow API in Google Cloud Console

## Quick Fix Commands

```bash
# Test current setup
python test_dialogflow_connection.py

# Check if credentials file exists
ls -la mira-chatbot-rsll-be1e9d228d0f.json

# Check file permissions
icacls mira-chatbot-rsll-be1e9d228d0f.json
```

## Next Steps

Once authentication is working:
1. Create proper intents in Dialogflow
2. Add training phrases for food ordering
3. Set up fulfillment webhooks if needed
4. Test the complete flow
