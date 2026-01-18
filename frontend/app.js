/* WhatsApp-style portfolio chat (vanilla JS) */

const chatBody = document.getElementById("chatBody");
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const typingRow = document.getElementById("typingRow");
const typingTime = document.getElementById("typingTime");
const lastSeen = document.getElementById("lastSeen");

const API_BASE = (window.APP_CONFIG && window.APP_CONFIG.API_BASE_URL) || "";
const SESSION_KEY = "wp_portfolio_session_id";
const HISTORY_KEY = "wp_portfolio_history_v1";

const state = {
  sessionId: getOrCreateSessionId(),
  history: loadHistory()
};

// --- helpers ---
function pad2(n){ return String(n).padStart(2, "0"); }
function nowHHMM(date = new Date()){
  return `${pad2(date.getHours())}:${pad2(date.getMinutes())}`;
}
function escapeHTML(str){
  // frontend-side safety (backend also strips)
  return str
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}
function scrollToBottom(){
  chatBody.scrollTop = chatBody.scrollHeight;
}
function getOrCreateSessionId(){
  let sid = localStorage.getItem(SESSION_KEY);
  if(!sid){
    sid = crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + "_" + Math.random().toString(16).slice(2);
    localStorage.setItem(SESSION_KEY, sid);
  }
  return sid;
}
function loadHistory(){
  try{
    const raw = localStorage.getItem(HISTORY_KEY);
    if(!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  }catch{
    return [];
  }
}
function saveHistory(){
  localStorage.setItem(HISTORY_KEY, JSON.stringify(state.history.slice(-20))); // keep last 20
}

function addMessage({ role, text, time }){
  const row = document.createElement("div");
  row.className = `messageRow messageRow--${role === "user" ? "me" : "bot"}`;

  const bubble = document.createElement("div");
  bubble.className = `bubble bubble--${role === "user" ? "me" : "bot"}`;

  // keep safe
  const safeText = escapeHTML(text).slice(0, 1000);
  bubble.innerHTML = `${safeText}<span class="bubble__time">${time}</span>`;

  row.appendChild(bubble);
  chatBody.appendChild(row);
  scrollToBottom();
}

function setTyping(show){
  typingRow.hidden = !show;
  typingTime.textContent = nowHHMM();
  if(show) scrollToBottom();
}

function setLastSeen(){
  // If you want bio here instead, change this text
  lastSeen.textContent = `last seen today at ${nowHHMM()}`;
}

// --- initial render ---
(function init(){
  // seed greeting if empty
  if(state.history.length === 0){
    const t = nowHHMM();
    const greet = "Hi! I’m Pragnesh. Ask me about my projects, skills, experience, education, or links — I’ll reply like a quick WhatsApp chat.";
    state.history.push({ role:"assistant", content:greet });
    saveHistory();
    addMessage({ role:"assistant", text:greet, time:t });
  } else {
    // render history
    for(const msg of state.history){
      const t = nowHHMM(); // not storing timestamps for simplicity
      addMessage({ role: msg.role === "user" ? "user" : "assistant", text: msg.content, time: t });
    }
  }
  setLastSeen();
  messageInput.focus();
})();


// =========================
// ✅ RIGHT PANEL CHIPS HANDLER
// =========================
// Requires buttons like: <button class="chip" data-chip="Resume">Resume</button>
document.querySelectorAll(".chip").forEach((btn) => {
  btn.addEventListener("click", () => {
    const text = (btn.getAttribute("data-chip") || "").trim();
    if(!text) return;

    // Put the chip text into input and trigger normal submit flow
    messageInput.value = text;
    chatForm.dispatchEvent(new Event("submit", { cancelable: true }));
    messageInput.focus();
  });
});


// --- API call ---
async function sendToBackend(userText){
  if(!API_BASE){
    throw new Error("API_BASE_URL is empty. Set it in config.js");
  }

  const payload = {
    message: userText,
    session_id: state.sessionId,
    history: state.history.slice(-12) // backend will also cap
  };

  const res = await fetch(`${API_BASE}/chat`, {
    method: "POST",
    headers: { "Content-Type":"application/json" },
    body: JSON.stringify(payload)
  });

  if(!res.ok){
    const txt = await res.text().catch(()=>"");
    throw new Error(`API error ${res.status}: ${txt}`);
  }
  return await res.json();
}

// --- form submit ---
chatForm.addEventListener("submit", async (e) => {
  e.preventDefault();

  const text = (messageInput.value || "").trim();
  if(!text) return;

  // UI: add user bubble
  const t = nowHHMM();
  addMessage({ role:"user", text, time:t });

  // persist in history
  state.history.push({ role:"user", content:text });
  saveHistory();

  messageInput.value = "";
  messageInput.focus();

  // typing indicator for 0.6–1.2s minimum
  setTyping(true);
  const minDelay = 600 + Math.floor(Math.random() * 600);
  const start = performance.now();

  try{
    const data = await sendToBackend(text);

    const elapsed = performance.now() - start;
    if(elapsed < minDelay){
      await new Promise(r => setTimeout(r, minDelay - elapsed));
    }

    setTyping(false);

    const reply = (data && data.reply) ? String(data.reply) : "Sorry — I couldn’t generate a reply.";
    addMessage({ role:"assistant", text: reply, time: nowHHMM() });

    state.history.push({ role:"assistant", content: reply });
    saveHistory();
    setLastSeen();
  }catch(err){
    setTyping(false);
    const msg = "⚠️ Backend unavailable. Check API URL / CORS / Space status.";
    addMessage({ role:"assistant", text: msg, time: nowHHMM() });
    setLastSeen();
    console.error(err);
  }
});
