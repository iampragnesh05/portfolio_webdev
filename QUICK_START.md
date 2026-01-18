# ⚡ Quick Start - Deployment Checklist

This is a condensed checklist version of the full deployment guide. For detailed instructions, see [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md).

---

## 🎯 Platforms

- **Frontend:** Netlify → `https://your-site.netlify.app`
- **Backend:** Render → `https://your-backend.onrender.com`

---

## ✅ Pre-Deployment Checklist

- [ ] Project pushed to GitHub
- [ ] Gemini API key obtained from [Google AI Studio](https://makersuite.google.com/app/apikey)
- [ ] GitHub account created

---

## 🐍 Backend (Render) - 5 Steps

1. **Sign up:** [render.com](https://render.com) → Sign up with GitHub
2. **Create Web Service:**
   - New + → Web Service
   - Select your repository
   - **Root Directory:** `backend`
   - **Runtime:** Docker
   - **Plan:** Free
3. **Set Environment Variables:**
   ```
   GEMINI_API_KEY = your_actual_api_key
   FRONTEND_ORIGIN = https://your-site.netlify.app  (update after frontend deploy)
   GEMINI_MODEL = gemini-3-flash-preview
   REQUEST_TIMEOUT_S = 30
   ```
4. **Deploy:** Click "Create Web Service"
5. **Copy Backend URL:** `https://your-service-name.onrender.com`

---

## 🎨 Frontend (Netlify) - 4 Steps

1. **Sign up:** [netlify.com](https://netlify.com) → Sign up with GitHub
2. **Deploy Site:**
   - Add new site → Import from GitHub
   - Select repository
   - **Base directory:** `frontend`
   - **Publish directory:** `frontend`
3. **Deploy:** Click "Deploy site"
4. **Copy Frontend URL:** `https://your-site-name.netlify.app`

---

## 🔗 Connect Frontend to Backend - 3 Steps

1. **Update `frontend/config.js`:**
   ```javascript
   window.APP_CONFIG = {
     API_BASE_URL: "https://your-service-name.onrender.com"
   };
   ```
2. **Commit and push:**
   ```bash
   git add frontend/config.js
   git commit -m "Update API URL"
   git push
   ```
3. **Update Render CORS:**
   - Render dashboard → Environment
   - Update `FRONTEND_ORIGIN` to: `https://your-site-name.netlify.app`
   - Wait 5 minutes for redeployment

---

## 🧪 Test

1. **Backend:** Open `https://your-backend.onrender.com/health`
   - Should see: `{"ok": true, "has_key": true}`
2. **Frontend:** Open `https://your-site.netlify.app`
   - Send test message: "Who are you?"
   - Should receive reply
3. **Check Console:** F12 → Console tab → No CORS errors

---

## 🚨 Common Issues

| Issue | Quick Fix |
|-------|-----------|
| CORS Error | Check `FRONTEND_ORIGIN` in Render matches Netlify URL exactly |
| 502 Error | Wait 30-60 seconds (cold start on Render free tier) |
| API Key Not Working | Verify `GEMINI_API_KEY` set in Render environment variables |
| 404 Error | Remove trailing slash from API URL in `config.js` |

---

## 📝 After Deployment

- [ ] Backend health check works
- [ ] Frontend loads correctly
- [ ] Chat messages work
- [ ] No console errors
- [ ] Test with multiple messages

---

## 🎉 Done!

Your portfolio is live:
- Frontend: `https://your-site.netlify.app`
- Backend: `https://your-backend.onrender.com`

For detailed troubleshooting, see [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md).

