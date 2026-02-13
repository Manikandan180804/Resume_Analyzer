# Deploying AI Resume Scanner to Render

## Prerequisites
- A [Render](https://render.com) account (free tier available)
- Your code pushed to a GitHub repository

## Step-by-Step Deployment Guide

### 1. Push Your Code to GitHub

If you haven't already, push your code to GitHub:

```bash
git add .
git commit -m "Prepare for Render deployment"
git push origin main
```

### 2. Create a New Web Service on Render

1. Go to [Render Dashboard](https://dashboard.render.com/)
2. Click **"New +"** button → Select **"Web Service"**
3. Connect your GitHub repository
4. Select the repository: **Manikandan180804/Resume_Analyzer**

### 3. Configure the Web Service

Fill in the following settings:

- **Name**: `ai-resume-scanner` (or your preferred name)
- **Region**: Choose the closest region to you
- **Branch**: `main`
- **Root Directory**: Leave blank (unless your app is in a subdirectory)
- **Runtime**: `Python 3`
- **Build Command**: 
  ```
  pip install -r requirements.txt
  ```
- **Start Command**: 
  ```
  streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
  ```

### 4. Environment Settings

- **Instance Type**: Select **"Free"** (or paid tier if needed)
- **Environment Variables**: None required for this app

### 5. Advanced Settings (Optional)

- **Auto-Deploy**: Enable this to automatically deploy when you push to GitHub
- **Health Check Path**: Leave as default

### 6. Deploy

1. Click **"Create Web Service"**
2. Render will start building and deploying your app
3. Wait for the build to complete (this may take 5-10 minutes)
4. Once deployed, you'll get a URL like: `https://ai-resume-scanner.onrender.com`

## Important Notes

### Free Tier Limitations
- **Spin Down**: Free services spin down after 15 minutes of inactivity
- **Spin Up Time**: First request after inactivity takes 30-60 seconds
- **Monthly Hours**: 750 hours/month on free tier

### Troubleshooting

#### Build Fails
- Check the build logs in Render dashboard
- Ensure `requirements.txt` is properly formatted
- Verify Python version compatibility

#### App Doesn't Start
- Check the deploy logs
- Ensure the start command is correct
- Verify port configuration

#### SpaCy Model Issues
If you encounter spaCy model download issues, you can modify the build command to:
```
pip install -r requirements.txt && python -m spacy download en_core_web_sm
```

### Performance Optimization

For better performance on Render:
1. Consider upgrading to a paid tier for always-on service
2. Add caching for frequently accessed data
3. Optimize file processing for large resumes

## Alternative: Using render.yaml (Infrastructure as Code)

You can also create a `render.yaml` file in your repository root:

```yaml
services:
  - type: web
    name: ai-resume-scanner
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
    plan: free
```

Then deploy using the "Blueprint" option in Render.

## Post-Deployment

### Test Your App
1. Visit your deployed URL
2. Upload a sample resume and job description
3. Verify all features work correctly

### Monitor
- Check Render dashboard for logs
- Monitor resource usage
- Set up alerts for downtime (paid feature)

### Update Your App
Simply push changes to GitHub, and Render will auto-deploy (if enabled).

## Support

If you encounter issues:
- Check [Render Documentation](https://render.com/docs)
- Review [Streamlit Deployment Guide](https://docs.streamlit.io/streamlit-community-cloud/get-started/deploy-an-app)
- Check application logs in Render dashboard

---

**Your app is now live! 🚀**
