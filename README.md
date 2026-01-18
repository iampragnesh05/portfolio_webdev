# 💬 WhatsApp Portfolio

A WhatsApp-style interactive portfolio chat built with HTML5, CSS3, Vanilla JavaScript, and FastAPI.

## ✨ Features

- 🤖 **Interactive Chat Interface** - WhatsApp-style chat bubbles and UI
- 💾 **Session Persistence** - Messages saved in LocalStorage
- 🎨 **Dark Patterned Background** - Modern, responsive design
- ⚡ **Fast API Integration** - Backend powered by FastAPI and Gemini AI
- 🎯 **Quick Actions** - Quick-action chips for Projects, Skills, Resume

## 🚀 Quick Start

### Local Development

#### Frontend
1. Open `frontend/index.html` in a web browser
2. Or use a local server (VS Code Live Server extension)

#### Backend
1. Install dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
2. Set environment variables:
   ```bash
   export GEMINI_API_KEY=your_api_key_here
   export FRONTEND_ORIGIN=http://127.0.0.1:5500
   ```
3. Run the server:
   ```bash
   uvicorn app:app --reload --port 8000
   ```
4. Update `frontend/config.js` with backend URL:
   ```javascript
   window.APP_CONFIG = {
     API_BASE_URL: "http://127.0.0.1:8000"
   };
   ```

## 🌐 Deployment

**Ready to deploy? Check out the deployment guides:**

- 📖 **[Complete Deployment Guide](./DEPLOYMENT_GUIDE.md)** - Detailed step-by-step instructions
- ⚡ **[Quick Start Guide](./QUICK_START.md)** - Condensed checklist
- 📦 **[Deployment Summary](./DEPLOYMENT_SUMMARY.md)** - Overview and quick reference

### Recommended Platforms

- **Frontend:** Netlify (free, easy, automatic HTTPS)
- **Backend:** Render (free tier, perfect for FastAPI)

Both platforms offer free hosting with automatic deployments from GitHub!

## 📁 Project Structure

```
whatsapp-portfolio/
├── backend/           # FastAPI backend
│   ├── app.py        # Main API application
│   ├── requirements.txt
│   ├── portfolio.json
│   └── Dockerfile
├── frontend/         # Static frontend
│   ├── index.html
│   ├── styles.css
│   ├── app.js
│   ├── config.js
│   └── assets/
└── README.md
```

## 🔧 Tech Stack

### Frontend
- HTML5
- CSS3
- Vanilla JavaScript
- LocalStorage for session persistence

### Backend
- Python 3.11
- FastAPI
- Uvicorn
- Pydantic
- Google Gemini API

## 📝 License

MIT License - Feel free to use this project for your own portfolio!

## 🤝 Contributing

Feel free to fork, modify, and use this project for your own portfolio!

---

**Questions about deployment?** Check out [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md) for detailed instructions! 🚀

