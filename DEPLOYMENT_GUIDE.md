# Deployment Guide - MediMind

## Issues Fixed

Your app was crashing on Streamlit Cloud due to several issues:

### 1. **Secrets Configuration Error** (PRIMARY ISSUE)
- **Problem**: `st.secrets.get()` was failing during app startup because Streamlit secrets weren't initialized
- **Solution**: Added try-catch error handling with fallback to environment variables
- **File**: `src/config.py`

### 2. **Model File Path Issues**
- **Problem**: Model path hardcoded with relative paths that failed in deployed environment
- **Solution**: Added fallback paths to handle different deployment scenarios
- **File**: `src/models.py`

### 3. **CSS File Loading**
- **Problem**: CSS file failed to load, causing app crash
- **Solution**: Added path fallback with minimal inline CSS as fallback
- **File**: `src/ui.py`

### 4. **API Client Initialization**
- **Problem**: API clients crashed if keys weren't configured
- **Solution**: Wrapped in try-catch with graceful degradation
- **File**: `src/analysis.py`

## Deploying to Streamlit Cloud

### Step 1: Connect Your GitHub Repository
1. Go to [streamlit.io/cloud](https://streamlit.io/cloud)
2. Click "New app" and select your GitHub repository
3. Select branch: `main`
4. Set main file path: `app.py`

### Step 2: Add Secrets (IMPORTANT)
1. In Streamlit Cloud dashboard, go to your app's **Settings** (gear icon)
2. Click **Secrets** tab
3. Paste the following template and fill in your API keys:

```toml
Together_API = "your-together-api-key-here"
Google_API = "your-google-api-key-here"
Google_CX = "your-google-search-engine-id-here"
Open_API = "your-openai-api-key-here"
```

### Step 3: Verify Dependencies
All dependencies are in `requirements.txt`:
- ✅ Streamlit 1.54.0
- ✅ LLM libraries (Together, OpenAI)
- ✅ All audio/video processing libraries from packages.txt

### Step 4: Test Locally First (Recommended)
```bash
# Create .streamlit/secrets.toml locally
# Add your API keys

# Run locally to test
streamlit run app.py
```

## If It Still Fails

### Check Streamlit Cloud Logs
1. Go to app settings
2. Look for "View logs" option
3. Check for specific error messages

### Common Issues & Fixes

**"Model file not found"**
- Ensure `model/text_emotion.pkl` exists in your repo
- Run: `git check-ignore -v model/` to ensure it's not ignored

**"API keys not recognized"**
- Check spelling in Secrets: `Together_API` (not `TOGETHER_API`)
- Restart the app after updating secrets

**"Connection refused"**
- Usually indicates app crashed on startup
- Check logs for complete error message

## Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# For audio features (optional, requires system packages)
# Ubuntu/Debian: sudo apt install ffmpeg portaudio19-dev
# macOS: brew install ffmpeg portaudio

# Run app
streamlit run app.py
```

## File Structure
```
medimind/
├── app.py                 # Main Streamlit app
├── requirements.txt       # Python dependencies
├── packages.txt          # System dependencies
├── .streamlit/
│   ├── config.toml       # Streamlit configuration
│   └── secrets.toml      # Local secrets (not committed)
├── src/
│   ├── config.py         # Configuration (FIXED)
│   ├── models.py         # ML model (FIXED)
│   ├── ui.py             # UI components (FIXED)
│   ├── analysis.py       # AI analysis (FIXED)
│   └── utils.py          # Utilities
├── assets/
│   └── style.css         # Custom CSS
└── model/
    └── text_emotion.pkl  # Emotion detection model
```

## Next Steps

1. **Commit changes** to GitHub
2. **Redeploy** on Streamlit Cloud
3. **Add secrets** in Streamlit Cloud dashboard  
4. **Test the app**

Let me know if you need further assistance!
