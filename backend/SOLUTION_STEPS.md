# 🔧 Dialogflow Authentication Fix - Step by Step

## 🚨 Current Issue
You're getting `ACCESS_TOKEN_EXPIRED` error when trying to connect to Dialogflow, even though your credentials file is valid.

## 🎯 Root Cause
The issue is NOT with your code or credentials file. The problem is with your Google Cloud project configuration.

## 📋 Step-by-Step Solution

### 1. 🔑 REGENERATE SERVICE ACCOUNT KEY
**This is the most important step!**

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Select project: `mira-chatbot-rsll`
3. Navigate to **IAM & Admin** > **Service Accounts**
4. Find: `dialogflow-bot@mira-chatbot-rsll.iam.gserviceaccount.com`
5. Click on the service account name
6. Go to **Keys** tab
7. **DELETE ALL EXISTING KEYS** (they may be expired)
8. Click **Add Key** > **Create new key**
9. Choose **JSON** format
10. Click **Create**
11. Download the file and replace: `backend/mira-chatbot-rsll-be1e9d228d0f.json`

### 2. 🚀 ENABLE DIALOGFLOW API
1. Go to **APIs & Services** > **Library**
2. Search for **"Dialogflow API"**
3. Click on **Dialogflow API**
4. Make sure it shows **"API enabled"**
5. If not enabled, click **Enable**

### 3. 👤 SET SERVICE ACCOUNT PERMISSIONS
1. Go to **IAM & Admin** > **IAM**
2. Find: `dialogflow-bot@mira-chatbot-rsll.iam.gserviceaccount.com`
3. Click the **edit (pencil) icon**
4. Add these roles:
   - ✅ **Dialogflow API Admin**
   - ✅ **Dialogflow Console Agent Editor**
   - ✅ **Service Account Token Creator**
   - ✅ **Service Account User**
   - ✅ **Dialogflow API Client**

### 4. 💳 CHECK BILLING
1. Go to **Billing**
2. Make sure billing is enabled for your project
3. Dialogflow requires a billing account to be set up

### 5. 🤖 CREATE DIALOGFLOW AGENT
1. Go to [Dialogflow Console](https://dialogflow.cloud.google.com/)
2. Select project: `mira-chatbot-rsll`
3. If no agent exists, create one:
   - Click **Create Agent**
   - Name: `Food Ordering Bot`
   - Default language: `English`
   - Time zone: Your timezone
   - Click **Create**
4. Add a simple greeting intent:
   - Go to **Intents**
   - Click **Create Intent**
   - Name: `greeting`
   - Training phrases: `hello`, `hi`, `hey`, `salem`
   - Response: `Hello! How can I help you today?`
   - Click **Save**

### 6. 🔄 RESTART AND TEST
1. Stop your current server (Ctrl+C)
2. Run the test: `python test_dialogflow_auth.py`
3. If successful, start your server: `python main.py`

## 🧪 Testing Commands

```bash
# Test authentication
python test_dialogflow_auth.py

# Test simple connection
python simple_test.py

# Test with your main app
python main.py
```

## 🚨 Common Issues & Solutions

### Issue: "API not enabled"
- **Solution**: Enable Dialogflow API in Google Cloud Console

### Issue: "Service account has no permission"
- **Solution**: Add the required roles in IAM

### Issue: "Billing not enabled"
- **Solution**: Set up billing for your project

### Issue: "Agent not found"
- **Solution**: Create a Dialogflow agent

### Issue: "Credentials expired"
- **Solution**: Regenerate the service account key

## 📞 Still Having Issues?

If you're still getting errors after following all steps:

1. Check the Google Cloud Console for any error messages
2. Verify your project ID matches exactly: `mira-chatbot-rsll`
3. Make sure you're using the correct service account email
4. Try creating a completely new service account with fresh permissions

## 🎯 Quick Test

After completing the steps, run this command to test:

```bash
python -c "from dialogflow_integration import detect_intent_text; print(detect_intent_text('mira-chatbot-rsll', 'test', 'hello'))"
```

You should see a proper Dialogflow response instead of the authentication error.
