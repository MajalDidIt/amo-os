const $ = (selector) => document.querySelector(selector);
const state = { response: "", recorder: null, chunks: [], session: crypto.randomUUID().replaceAll('-', '') };

function textElement(tag, text, className = "") {
  const element = document.createElement(tag);
  if (className) element.className = className;
  element.textContent = text;
  return element;
}

async function api(path, options = {}) {
  const response = await fetch(path, options);
  const body = await response.json();
  if (!response.ok) throw new Error(body.error || "Local service error");
  return body;
}

function setBusy(message, active = true) {
  $("#listen-state").textContent = message;
  $("#orb").classList.toggle("listening", active);
  $("#listen").disabled = active;
}

function render(result) {
  state.response = result.advice.summary;
  $("#heard").textContent = result.heard;
  $("#heard").classList.remove("empty");
  $("#correct-heard").hidden = !result.heard;
  state.correctionText = result.advice.suggested_command || result.heard;
  $("#correct-heard").textContent = result.advice.suggested_command ? 'Use suggested command' : 'Edit and retry';
  $("#correction-hint").hidden = !result.heard;
  $("#correction-hint").textContent = result.advice.suggested_command ? 'This is a suggested correction, not the recognized transcript. Review it in the command box, then press Assess to confirm. The microphone and playback stop when you choose it.' : 'Not what you said? Edit and retry stops the microphone and playback, and copies this text into the command box. Nothing is submitted until you press Assess.';
  $("#mode").textContent = result.advice.mode;
  $("#summary").textContent = result.advice.summary;
  $("#summary").classList.remove("empty");
  $("#action-list").replaceChildren(...result.advice.actions.map((action) => { const item = document.createElement("li"); item.textContent = action; return item; }));
  $("#guardrail").textContent = result.advice.saved_note ? "Verified on disk in Documents/Amo Output/Project Notes." : result.advice.requires_confirmation ? "Confirmation required: no external, financial, publishing, or desktop action will occur until you explicitly approve it." : "Advisory result only: this prototype does not execute desktop or online tasks.";
  $("#speak").disabled = false;
  if (result.audio_url) play(result.audio_url);
}

function play(url, owner = "general") { const audio = $("#reply"); audio.dataset.owner = owner; audio.hidden = false; audio.src = url; audio.play().catch(() => {}); }
function invalidateBriefingAudio() {
  const audio = $("#reply");
  if (audio.dataset.owner !== "briefing") return;
  audio.pause();audio.removeAttribute("src");audio.load();audio.hidden = true;
  delete audio.dataset.owner;
}

let healthRequest = 0;
let healthController = null;
async function loadHealth({automatic = false} = {}) {
  if (automatic && healthController) return;
  healthController?.abort();
  const controller = new AbortController();
  healthController = controller;
  const timeout = setTimeout(() => controller.abort(), 5000);
  const request = ++healthRequest;
  const summary = $("#health-summary");
  summary.textContent = "Refreshing local read-only signals…";
  summary.dataset.state = "checking";
  try {
    const health = await api("/api/health", {signal: controller.signal, cache: "no-store"});
    if (request !== healthRequest) return;
    summary.dataset.state = "current";
    summary.textContent = `Checked ${health.checked_at} · ${health.system.disk_free_gb} GB free of ${health.system.disk_total_gb} GB · load ${health.system.load_average}`;
    const readiness=health.readiness;
    $("#readiness-summary").textContent=readiness.manual_office_available?
      'Manual office path available. Model and voice status are separate.':
      'Ledger needs attention. Preserve it before any restore or new work.';
    $("#readiness-checks").replaceChildren(...readiness.checks.map(check=>{
      const card=textElement('article','','readiness-check');card.dataset.state=check.state;
      card.append(textElement('small',check.state.replaceAll('-',' ')),textElement('h4',check.name),textElement('p',check.detail));
      return card;
    }));
    const cards = [
      {name:"Voice files", kind:health.voice.output_ready && health.voice.input_ready ? "healthy" : "warning", detail:health.voice.output_ready && health.voice.input_ready ? "Local speech assets found; microphone and playback are not tested here." : "A local speech dependency needs attention; typed work remains available."},
      ...health.projects.map((project) => ({name:project.name, kind:project.kind, detail:project.detail})),
    ];
    $("#health-cards").replaceChildren(...cards.map((card) => {
      const item = document.createElement("article"); item.className = `health-card ${card.kind}`;
      item.append(textElement("p", card.kind, "eyebrow"), textElement("h3", card.name), textElement("p", card.detail));
      return item;
    }));
  } catch (error) {
    if (request !== healthRequest) return;
    summary.dataset.state = "disconnected";
    summary.textContent = "DISCONNECTED · Current local health is unknown. Refresh signals after checking the app.";
    $("#readiness-summary").textContent = "Readiness unavailable. Previous checks were cleared; do not rely on them.";
    $("#readiness-checks").replaceChildren();
    $("#health-cards").replaceChildren(textElement("p", "No current health result. The previous cards were cleared.", "muted"));
  } finally {
    clearTimeout(timeout);
    if (healthController === controller) healthController = null;
  }
}

async function loadActivity() {
  const list = $("#activity-list");
  try {
    const {events} = await api("/api/activity");
    if (!events.length) { list.replaceChildren(textElement("li", "No local operational events yet.", "muted")); return; }
    list.replaceChildren(...events.map((event) => {
      const item = document.createElement("li"); item.title = event.time;
      item.append(textElement("span", event.kind, "event-kind"), textElement("span", event.detail), textElement("span", event.status, "event-status"));
      return item;
    }));
  } catch (error) { list.replaceChildren(textElement("li", error.message, "muted")); }
}

let incidentRequest = 0;
let incidentController = null;
async function loadIncidents() {
  incidentController?.abort();
  const controller = new AbortController();
  incidentController = controller;
  const timeout = setTimeout(() => controller.abort(), 5000);
  const request = ++incidentRequest;
  const list = $("#incident-list");
  const status = $("#incident-feed-status");
  try {
    const {incidents} = await api("/api/incidents", {signal:controller.signal, cache:"no-store"});
    if (request !== incidentRequest) return;
    status.dataset.state = "current";
    status.textContent = "Current local incident records loaded.";
    if (!incidents.length) { list.replaceChildren(); return; }
    list.replaceChildren(...incidents.slice(0, 5).map((incident) => {
      const item = document.createElement("article"); item.className = `incident ${incident.impact}`;
      item.append(textElement("p", `${incident.id} • ${incident.impact} • ${incident.status}`, "eyebrow"), textElement("h3", incident.summary), textElement("p", incident.next_actions[0] || "No next action recorded."));
      return item;
    }));
  } catch (error) {
    if (request !== incidentRequest) return;
    status.dataset.state = "disconnected";
    status.textContent = "DISCONNECTED · Current incident records are unknown. Previous entries were cleared.";
    list.replaceChildren();
  } finally {
    clearTimeout(timeout);
    if (incidentController === controller) incidentController = null;
  }
}

let latestBriefing = "";
let briefingRequest = 0;
let briefingController = null;
async function loadBriefing() {
  invalidateBriefingAudio();
  latestBriefing = "";
  $("#speak-briefing").disabled = true;
  $("#briefing-list").replaceChildren(textElement("p", "Checking current priorities…", "muted"));
  briefingController?.abort();
  const controller = new AbortController();
  briefingController = controller;
  const timeout = setTimeout(() => controller.abort(), 5000);
  const request = ++briefingRequest;
  const list = $("#briefing-list");
  const source = $("#briefing-source");
  source.dataset.state = "checking";
  source.textContent = "Refreshing current briefing…";
  try {
    const briefing = await api("/api/briefing", {signal:controller.signal, cache:"no-store"});
    if (request !== briefingRequest) return;
    source.dataset.state = "current";
    source.textContent = `${briefing.source} Updated ${briefing.generated_at}.`;
    latestBriefing = briefing.priorities.map((priority, index) => `${index + 1}. ${priority.title}. ${priority.reason}. Recommended: ${priority.action}`).join(" ");
    list.replaceChildren(...briefing.priorities.map((priority) => {
      const item = document.createElement("article"); item.className = `priority ${priority.level}`;
      item.append(textElement("p", `${priority.level} priority`, "eyebrow"), textElement("h3", priority.title), textElement("p", priority.reason), textElement("p", priority.action, "priority-action"));
      return item;
    }));
    $("#speak-briefing").disabled = !latestBriefing || document.body.dataset.conversationActive === "true";
  } catch (error) {
    if (request !== briefingRequest) return;
    source.dataset.state = "disconnected";
    source.textContent = "Briefing unavailable · Current priorities are unknown. Refresh after checking the app.";
    latestBriefing = "";
    list.replaceChildren(textElement("p", "Previous recommendations were cleared; no current briefing is available.", "muted"));
    $("#speak-briefing").disabled = true;
  } finally {
    clearTimeout(timeout);
    if (briefingController === controller) briefingController = null;
  }
}

async function loadIntegrations() {
  const cards = $("#integration-cards");
  try {
    const {services, requests} = await api("/api/integrations");
    const requested = new Set(requests.map((request) => request.service));
    cards.replaceChildren(...services.map((service) => {
      const card = document.createElement("article"); card.className = "integration";
      const buttonText = requested.has(service.id) ? "Connection request recorded" : "Request scoped connection";
      const scope = (label, value) => {
        const line = document.createElement("p");
        line.append(textElement("strong", `${label}: `), document.createTextNode(value));
        return line;
      };
      const button = textElement("button", buttonText);
      button.disabled = requested.has(service.id);
      const historicalStatus = service.recorded_status ?? service.status ?? "none";
      card.append(
        textElement("p", requested.has(service.id) ? "awaiting authorization" : "not connected in app", "eyebrow"),
        textElement("h3", service.name),
        scope("App configured", service.app_configuration ?? "not configured"),
        scope("Account authenticated", service.account_authentication ?? "not verified"),
        scope("End-to-end tested", service.functional_test ?? "not run"),
        textElement("p", (historicalStatus !== "none" && historicalStatus !== "disconnected" ? "Historical local note (not live proof): " : "") + service.note, "muted small"),
        scope("Read", service.read), scope("Draft", service.draft), scope("Execute", service.execute),
        button,
      );
      button.onclick = async () => { button.disabled = true; try { await api("/api/integrations/request", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({service:service.id})}); loadIntegrations(); loadActivity(); } catch (error) { button.disabled = false; button.textContent = error.message; } };
      return card;
    }));
  } catch (error) { cards.replaceChildren(textElement("p", error.message, "muted")); }
}

$("#record-incident").onclick = async () => {
  const summary = $("#incident-summary").value.trim();
  const result = $("#incident-result");
  if (!summary) { result.textContent = "Describe the incident first."; return; }
  $("#record-incident").disabled = true;
  try {
    const {incident} = await api("/api/incidents", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({summary, impact:$("#incident-impact").value, evidence:$("#incident-evidence").value})});
    result.textContent = `${incident.id} recorded locally with status open.`;
    $("#incident-summary").value = ""; $("#incident-evidence").value = "";
    loadIncidents(); loadActivity();
  } catch (error) { result.textContent = error.message; }
  finally { $("#record-incident").disabled = false; }
};
$("#refresh-briefing").onclick = loadBriefing;
$("#refresh-incidents").onclick = loadIncidents;
$("#speak-briefing").onclick = async () => {
  const text = latestBriefing, request = briefingRequest;
  if (!text || $("#briefing-source").dataset.state !== "current" || document.body.dataset.conversationActive === "true") return;
  try {
    const result = await api("/api/speak", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({text})});
    if (request === briefingRequest && text === latestBriefing && $("#briefing-source").dataset.state === "current" && document.body.dataset.conversationActive !== "true") play(result.audio_url, "briefing");
  } catch (error) {
    if (request === briefingRequest && text === latestBriefing && $("#briefing-source").dataset.state === "current") $("#briefing-source").textContent = error.message;
  }
};

async function runText() {
  const text = $("#command").value.trim();
  if (!text) return;
  $("#run").disabled = true;
  try { render(await api("/api/command", { method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({text, session:state.session}) })); }
  catch (error) { $("#summary").textContent = error.message; }
  finally { $("#run").disabled = false; }
}

async function asWav(blob) {
  const context = new AudioContext();
  const decoded = await context.decodeAudioData(await blob.arrayBuffer());
  const rate = 16000;
  const frames = Math.ceil(decoded.duration * rate);
  const mono = new Float32Array(frames);
  for (let channel = 0; channel < decoded.numberOfChannels; channel += 1) {
    const source = decoded.getChannelData(channel);
    for (let index = 0; index < frames; index += 1) {
      mono[index] += source[Math.min(source.length - 1, Math.floor(index * decoded.sampleRate / rate))] / decoded.numberOfChannels;
    }
  }
  const buffer = new ArrayBuffer(44 + mono.length * 2);
  const view = new DataView(buffer);
  const text = (offset, value) => [...value].forEach((char, index) => view.setUint8(offset + index, char.charCodeAt(0)));
  text(0, "RIFF"); view.setUint32(4, 36 + mono.length * 2, true); text(8, "WAVE"); text(12, "fmt ");
  view.setUint32(16, 16, true); view.setUint16(20, 1, true); view.setUint16(22, 1, true); view.setUint32(24, rate, true);
  view.setUint32(28, rate * 2, true); view.setUint16(32, 2, true); view.setUint16(34, 16, true); text(36, "data"); view.setUint32(40, mono.length * 2, true);
  mono.forEach((sample, index) => view.setInt16(44 + index * 2, Math.max(-1, Math.min(1, sample)) * 0x7fff, true));
  context.close();
  return new Blob([buffer], {type:"audio/wav"});
}

async function voiceTurn(blob) {
  setBusy("Transcribing locally and preparing a response…");
  try { const wav = await asWav(blob); render(await api("/api/voice-turn", { method:"POST", headers:{"Content-Type":"audio/wav"}, body:wav })); setBusy("Voice turn complete. Press Start listening for another turn.", false); }
  catch (error) { setBusy(error.message, false); }
}

async function listen() {
  if (!navigator.mediaDevices?.getUserMedia || !window.MediaRecorder) { setBusy("This browser does not expose microphone recording. Use the typed command box.", false); return; }
  try {
    const stream = await navigator.mediaDevices.getUserMedia({audio:true});
    state.chunks = [];
    state.recorder = new MediaRecorder(stream);
    state.recorder.ondataavailable = (event) => state.chunks.push(event.data);
    state.recorder.onstop = () => { stream.getTracks().forEach((track) => track.stop()); voiceTurn(new Blob(state.chunks, {type:state.recorder.mimeType || "audio/webm"})); };
    state.recorder.start();
    setBusy("Listening locally… click Stop listening when you are finished.");
    $("#listen").textContent = "Stop listening";
    $("#listen").disabled = false;
    $("#listen").onclick = () => { state.recorder.stop(); $("#listen").textContent = "Start listening"; $("#listen").onclick = listen; };
  } catch (error) { setBusy(`Microphone unavailable: ${error.message}`, false); }
}

$("#listen").onclick = listen;
$("#run").onclick = runText;
$("#correct-heard").onclick = () => {
  window.dispatchEvent(new Event('amo-correct-transcript'));
  $("#command").value = state.correctionText;
  $("#command").focus();
  $("#listen-state").textContent = 'Microphone off. Edit the text, then press Assess. Check Speech input language before speaking again.';
};
$("#speak").onclick = async () => { try { const result = await api("/api/speak", { method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({text:state.response}) }); play(result.audio_url); } catch (error) { $("#listen-state").textContent = error.message; } };

api("/api/status").then((system) => { $("#status").textContent = `LOCAL • configured voice: ${system.voice_output} • configured model: ${system.reasoning_model || 'none'} • build ${system.build || 'unknown'}`; }).catch(() => { $("#status").textContent = "Local services need attention"; });
$("#refresh-health").onclick = loadHealth;
$("#refresh-activity").onclick = loadActivity;
document.querySelectorAll("[data-open]").forEach((button) => button.onclick = async () => {
  const result = $("#desktop-result");
  button.disabled = true;
  try {
    const response = await api("/api/desktop/open", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({target:button.dataset.open})});
    result.textContent = response.message;
  } catch (error) { result.textContent = error.message; }
  finally { button.disabled = false; }
});
$("#read-apps").onclick = async () => {
  const result = $("#apps-result");
  const chips = $("#app-chips");
  $("#read-apps").disabled = true;
  result.textContent = "Reading visible apps locally…";
  try {
    const state = await api("/api/desktop/visible-apps");
    result.textContent = state.message;
    chips.replaceChildren(...state.apps.map((app) => { const chip = document.createElement("span"); chip.textContent = app; return chip; }));
  } catch (error) { result.textContent = error.message; }
  finally { $("#read-apps").disabled = false; }
};
loadHealth();
setInterval(() => { if (document.visibilityState === 'visible' && $('#workbench').open) loadHealth({automatic:true}); }, 15000);
loadActivity();
loadIncidents();
loadBriefing();
loadIntegrations();
