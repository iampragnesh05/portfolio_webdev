# ✅ Deployment Checklist

Use this checklist to ensure everything is configured correctly before and after deployment.

---

## 📋 Pre-Deployment

### Code Preparation
- [ ] All code committed to Git
- [ ] Code pushed to GitHub
- [ ] `backend/app.py` exists and is working locally
- [ ] `frontend/index.html` works when opened locally
- [ ] `frontend/config.js` has local API URL (`http://127.0.0.1:8000`)

### Accounts Setup
- [ ] GitHub account created
- [ ] Netlify account created (or ready to create)
- [ ] Render account created (or ready to create)
- [ ] Google AI Studio account created
- [ ] Gemini API key obtained

### Files Check
- [ ] `backend/requirements.txt` exists
- [ ] `backend/Dockerfile` exists
- [ ] `backend/portfolio.json` exists
- [ ] `backend/app.py` exists
- [ ] `frontend/index.html` exists
- [ ] `frontend/config.js` exists
- [ ] `frontend/app.js` exists
- [ ] `frontend/styles.css` exists
- [ ] `backend/render.yaml` exists (optional, but helpful)
- [ ] `frontend/netlify.toml` exists (optional, but helpful)

---

## 🐍 Backend Deployment (Render)

### Service Creation
- [ ] Render account signed in
- [ ] GitHub connected to Render
- [ ] New Web Service created
- [ ] Repository selected: `whatsapp-portfolio`
- [ ] Root Directory set to: `backend`
- [ ] Runtime set to: `Docker`
- [ ] Plan set to: `Free`
- [ ] Branch set to: `main`

### Environment Variables
- [ ] `GEMINI_API_KEY` = `your_actual_api_key` (required)
- [ ] `FRONTEND_ORIGIN` = `https://your-site.netlify.app` (will update after frontend deploy)
- [ ] `GEMINI_MODEL` = `gemini-3-flash-preview` (optional)
- [ ] `REQUEST_TIMEOUT_S` = `30` (optional)
- [ ] `PORT` = `10000` (optional, Render sets this automatically)

### Deployment
- [ ] "Create Web Service" clicked
- [ ] Build logs showing no errors
- [ ] Service status: "Live"
- [ ] Backend URL copied: `https://your-service-name.onrender.com`

### Testing
- [ ] Backend health check works: `https://your-backend.onrender.com/health`
- [ ] Response shows: `{"ok": true, "has_key": true}`
- [ ] No errors in Render logs

---

## 🎨 Frontend Deployment (Netlify)

### Site Creation
- [ ] Netlify account signed in
- [ ] GitHub connected to Netlify
- [ ] "Add new site" → "Import from GitHub"
- [ ] Repository selected: `whatsapp-portfolio`
- [ ] Base directory set to: `frontend`
- [ ] Publish directory set to: `frontend`
- [ ] Build command left empty (no build needed)

### Deployment
- [ ] "Deploy site" clicked
- [ ] Build logs showing "Deploy log" (should be quick for static site)
- [ ] Site status: "Published"
- [ ] Frontend URL copied: `https://your-site-name.netlify.app`

### Testing
- [ ] Frontend loads: `https://your-site.netlify.app`
- [ ] Chat interface visible
- [ ] No console errors (F12 → Console)

---

## 🔗 Connect Frontend to Backend

### Update Frontend Config
- [ ] Opened `frontend/config.js`
- [ ] Updated `API_BASE_URL` to: `https://your-backend.onrender.com`
- [ ] Saved file
- [ ] Committed changes: `git add frontend/config.js`
- [ ] Committed: `git commit -m "Update API URL for production"`
- [ ] Pushed: `git push`
- [ ] Netlify automatically redeployed (check Deploys tab)

### Update Backend CORS
- [ ] Render dashboard → Your service → Environment
- [ ] Updated `FRONTEND_ORIGIN` to: `https://your-site.netlify.app`
- [ ] Clicked "Save Changes"
- [ ] Render automatically redeployed (check Events tab)
- [ ] Waited 5 minutes for redeployment to complete

### Testing Connection
- [ ] Opened frontend: `https://your-site.netlify.app`
- [ ] Opened browser console (F12)
- [ ] Sent test message: "Who are you?"
- [ ] Received reply from backend
- [ ] No CORS errors in console
- [ ] Network tab shows successful API call (status 200)

---

## ✅ Final Verification

### Backend
- [ ] Health endpoint works: `/health` returns `{"ok": true}`
- [ ] Chat endpoint works: `/chat` accepts POST requests
- [ ] API key is working (`has_key: true` in health check)
- [ ] No errors in Render logs

### Frontend
- [ ] Site loads correctly
- [ ] Chat interface visible
- [ ] Quick action chips work (Projects, Skills, Resume)
- [ ] Message input accepts text
- [ ] Send button works
- [ ] Messages display correctly

### Integration
- [ ] Frontend can communicate with backend
- [ ] Messages send successfully
- [ ] Replies received from backend
- [ ] No CORS errors
- [ ] No 404 errors
- [ ] No 502/503 errors (after cold start)

### User Experience
- [ ] Typing indicator appears
- [ ] Messages appear in correct order
- [ ] Auto-scroll works
- [ ] Session persistence works (refresh page, messages remain)
- [ ] Works on mobile (responsive)

---

## 🚨 Troubleshooting Checklist

If something isn't working:

### CORS Errors
- [ ] Check `FRONTEND_ORIGIN` in Render matches Netlify URL exactly
- [ ] Ensure URL starts with `https://` (not `http://`)
- [ ] Wait 5 minutes after updating environment variables
- [ ] Clear browser cache or use incognito mode

### 502 / Service Unavailable
- [ ] Wait 30-60 seconds (Render cold start)
- [ ] Check Render logs for errors
- [ ] Verify Dockerfile is correct
- [ ] Check that all files exist in backend directory

### API Key Not Working
- [ ] Verify `GEMINI_API_KEY` is set in Render dashboard
- [ ] Check no extra spaces around the key
- [ ] Test API key at [Google AI Studio](https://makersuite.google.com/app/apikey)
- [ ] Check Render logs for API errors

### Frontend Can't Connect
- [ ] Verify `config.js` has correct backend URL
- [ ] Check backend URL is accessible: `https://your-backend.onrender.com/health`
- [ ] Ensure URL has no trailing slash
- [ ] Check browser console for specific error messages

### Messages Not Saving
- [ ] Check browser console for errors
- [ ] Verify LocalStorage is enabled in browser
- [ ] Check `app.js` is loaded correctly
- [ ] Test in different browser

---

## 📊 Performance Checklist

- [ ] First backend request completes (even if slow due to cold start)
- [ ] Subsequent requests are fast (< 2 seconds)
- [ ] Frontend loads quickly (< 2 seconds)
- [ ] Images load correctly
- [ ] No unnecessary API calls

---

## 🎉 Success Criteria

Your deployment is successful when:

✅ Frontend loads at `https://your-site.netlify.app`  
✅ Backend responds at `https://your-backend.onrender.com/health`  
✅ Chat messages send and receive replies  
✅ No errors in browser console  
✅ No errors in Render logs  
✅ Works on desktop and mobile browsers  

---

## 📚 Next Steps

After successful deployment:

1. **Share your portfolio!** Send the Netlify URL to friends, employers, or on social media
2. **Monitor usage:** Check Render logs for any errors
3. **Update content:** Edit `backend/portfolio.json` and push to GitHub for automatic updates
4. **Customize:** Update colors, styling, or add more features

---

## 🆘 Need Help?

1. Check the detailed [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md)
2. Review [DEPLOYMENT_SUMMARY.md](./DEPLOYMENT_SUMMARY.md) for quick reference
3. Check Render logs: Dashboard → Your service → Logs
4. Check Netlify logs: Dashboard → Your site → Deploys → Build log
5. Check browser console (F12) for frontend errors

---

**You've got this! 🚀**

