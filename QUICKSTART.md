# Quick Start Guide for Render Deployment

## ✅ Files Ready for Deployment

Your project now includes all necessary files for Render deployment:

- ✅ `requirements.txt` - Updated with pinned versions and spaCy model
- ✅ `.streamlit/config.toml` - Streamlit server configuration
- ✅ `render.yaml` - Infrastructure as code configuration
- ✅ `DEPLOYMENT.md` - Comprehensive deployment guide

## 🚀 Deploy Now (2 Options)

### Option 1: Using Render Dashboard (Recommended for First-Time)

1. **Go to Render**: https://dashboard.render.com/
2. **Click "New +"** → Select **"Web Service"**
3. **Connect GitHub** and select: `Manikandan180804/Resume_Analyzer`
4. **Configure**:
   - Name: `ai-resume-scanner`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`
   - Instance Type: **Free**
5. **Click "Create Web Service"**
6. **Wait 5-10 minutes** for deployment
7. **Access your app** at the provided URL!

### Option 2: Using Blueprint (Faster)

1. **Go to Render**: https://dashboard.render.com/
2. **Click "New +"** → Select **"Blueprint"**
3. **Connect GitHub** and select: `Manikandan180804/Resume_Analyzer`
4. **Render will auto-detect** `render.yaml` and configure everything
5. **Click "Apply"**
6. **Done!** Your app will be deployed automatically

## 📝 Important Notes

- **Free Tier**: App sleeps after 15 min of inactivity (30-60s wake-up time)
- **URL Format**: `https://ai-resume-scanner.onrender.com`
- **Auto-Deploy**: Enabled by default (push to GitHub = auto-deploy)

## 🔧 Troubleshooting

If deployment fails, check:
1. Build logs in Render dashboard
2. Ensure all files are pushed to GitHub
3. Verify Python version compatibility

## 📚 Full Documentation

See `DEPLOYMENT.md` for detailed instructions and troubleshooting.

---

**Ready to deploy? Visit https://render.com and follow Option 1 or 2 above!**
