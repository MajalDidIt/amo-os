// User-started, half-duplex conversation. Never listens during playback.
(() => {
  const button = document.querySelector('#listen');
  const label = document.querySelector('#listen-state');
  const audio = document.querySelector('#reply');
  let active = false, generation = 0, stream, recorder, context, timer, request;
  let session = '', pendingConfirmation = '';
  const competingControls = ['#run', '#speak', '#speak-briefing'];
  function lockControls(locked) { competingControls.forEach(id => { const item=document.querySelector(id); if(item) item.disabled=locked || (id==='#speak' && !state.response) || (id==='#speak-briefing' && (!latestBriefing || document.querySelector('#briefing-source').dataset.state!=='current')); }); }
  const status = text => { label.textContent = text; button.disabled = false; };
  function release() {
    clearInterval(timer);
    if (recorder?.state === 'recording') { recorder.onstop = null; recorder.stop(); }
    stream?.getTracks().forEach(track => track.stop());
    context?.close().catch(() => {});
  }
  function stop() {
    const stoppedSession = session;
    session = ''; pendingConfirmation = '';
    state.session = crypto.randomUUID().replaceAll('-', '');
    active = false; document.body.dataset.conversationActive='false'; generation++; release(); request?.abort();
    if (stoppedSession) fetch('/api/voice-session/stop', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({session:stoppedSession}), keepalive:true}).catch(() => {});
    lockControls(false);
    audio.pause(); audio.onended = null; audio.onplaying = null;
    button.textContent = 'Start conversation'; status('Microphone off. Conversation stopped.');
  }
  async function listenTurn(id) {
    if (!active || id !== generation) return;
    status('Waiting for microphone permission — no audio is being captured yet.');
    try {
      const acquired = await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true, noiseSuppression:true, autoGainControl:true}});
      if (!active || id !== generation) { acquired.getTracks().forEach(t => t.stop()); return; }
      status('Microphone on — speak naturally. A 2.5 second pause ends your turn.');
      stream = acquired; context = new AudioContext();
      const analyser = context.createAnalyser(); analyser.fftSize = 2048;
      context.createMediaStreamSource(stream).connect(analyser);
      const samples = new Float32Array(analyser.fftSize), chunks = [];
      let speechFrames = 0, lastSpeech = 0, began = performance.now();
      recorder = new MediaRecorder(stream);
      recorder.ondataavailable = event => chunks.push(event.data);
      recorder.onstop = async () => {
        clearInterval(timer); stream.getTracks().forEach(t => t.stop()); await context.close();
        if (!active || id !== generation) return;
        if (speechFrames < 3) { listenTurn(id); return; }
        const endOfSpeech = lastSpeech;
        status('Microphone off — processing locally…');
        request = new AbortController();
        try {
          const wav = await asWav(new Blob(chunks, {type:recorder.mimeType}));
          const result = await api('/api/voice-turn', {method:'POST', headers:{'Content-Type':'audio/wav', 'X-Speech-Language':document.querySelector('#speech-language').value, 'X-Voice-Session':session, 'X-Pending-Confirmation':pendingConfirmation}, body:wav, signal:request.signal});
          if (!active || id !== generation) return;
          pendingConfirmation = result.advice.pending_confirmation || '';
          const url = result.audio_url; delete result.audio_url; render(result);
          lockControls(true);
          status('Microphone off — speaking. Stop conversation cancels playback.');
          audio.onplaying = () => status(`Speaking — ${( (performance.now()-endOfSpeech)/1000).toFixed(1)}s from last detected speech to playback start.`);
          audio.onended = () => { setTimeout(() => listenTurn(id), 500); };
          audio.onerror = () => { if(id===generation) {stop(); status('Audio playback failed. Microphone off.');} };
          audio.dataset.owner = 'conversation'; audio.hidden = false; audio.src = url; await audio.play();
        } catch (error) { if (id === generation) { stop(); status(`Stopped: ${error.message}`); } }
      };
      recorder.start();
      timer = setInterval(() => {
        analyser.getFloatTimeDomainData(samples);
        const rms = Math.sqrt(samples.reduce((sum, x) => sum + x*x, 0)/samples.length);
        const now = performance.now();
        if (rms > 0.018) { speechFrames++; lastSpeech = now; }
        if ((speechFrames >= 3 && now-lastSpeech > 2500) || now-began > 30000) {
          clearInterval(timer); if (recorder.state === 'recording') recorder.stop();
        }
      }, 100);
    } catch (error) { if (id === generation) { stop(); status(`Microphone unavailable: ${error.message}`); } }
  }
  button.textContent = 'Start conversation';
  button.onclick = () => {
    if (active) { stop(); return; }
    invalidateBriefingAudio();
    session = crypto.randomUUID().replaceAll('-', ''); pendingConfirmation = '';
    state.session = session;
    active = true; document.body.dataset.conversationActive='true'; generation++; lockControls(true); button.textContent = 'Stop conversation'; listenTurn(generation);
  };
  window.addEventListener('pagehide', stop);
  window.addEventListener('amo-correct-transcript', stop);
})();
