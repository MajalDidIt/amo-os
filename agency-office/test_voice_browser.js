// Run with the browser test runner's run_code filename option.
// Synthetic microphone only; real MediaRecorder, HTTP, STT, routing and TTS.
async (page) => {
  const browser = await page.context().browser().browserType().launch({
    channel: 'chrome', headless: true,
    args: ['--autoplay-policy=no-user-gesture-required'],
  });
  const outcomes = [];
  try {
    for (const [variant, followup, expectedMode] of [
      ['yes', '/runtime/audio/response-e0567ef26be94d399f1007cc27da69aa.wav', 'read-only local tool'],
      ['no', '/runtime/audio/response-70860bb7a68f42be8428782542bac8e5.wav', 'confirmation cancelled'],
    ]) {
      const p = await browser.newPage();
      const errors = [], responses = [], requests = [];
      p.on('pageerror', error => errors.push(error.message));
      p.on('request', request => {
        if (request.url().endsWith('/api/voice-turn')) requests.push(request.headers());
      });
      p.on('response', async response => {
        if (response.url().endsWith('/api/voice-turn')) responses.push(await response.json());
      });
      await p.addInitScript(({followup}) => {
        window.testCaptureCount = 0;
        const fixtures = ['/runtime/audio/response-8e6851ad8c684d618b0716c54f42630c.wav', followup];
        navigator.mediaDevices.getUserMedia = async () => {
          const fixture = fixtures[window.testCaptureCount++];
          const context = new AudioContext();
          const destination = context.createMediaStreamDestination();
          if (fixture) {
            const source = context.createBufferSource();
            source.buffer = await context.decodeAudioData(await (await fetch(fixture)).arrayBuffer());
            source.connect(destination);
            await context.resume();
            source.start(context.currentTime + 0.5);
          }
          for (const track of destination.stream.getTracks()) {
            const stop = track.stop.bind(track);
            track.stop = () => { stop(); context.close().catch(() => {}); };
          }
          return destination.stream;
        };
      }, {followup});
      await p.goto('http://127.0.0.1:8766');
      await p.locator('#speech-language').selectOption('en');
      await p.locator('#listen').click();
      await p.waitForFunction(() => window.testCaptureCount >= 3 && document.querySelector('#listen-state').textContent.startsWith('Microphone on'), null, {timeout: 90000});
      const mode = await p.locator('#mode').innerText();
      await p.locator('#listen').click();
      if (mode !== expectedMode) throw new Error(variant + ': unexpected mode ' + mode);
      if (responses.length !== 2 || !responses[0].advice.pending_confirmation) throw new Error('Missing clarification turn');
      if (requests[0]['x-voice-session'] !== requests[1]['x-voice-session'] || !requests[1]['x-pending-confirmation']) throw new Error('Session confirmation was not carried into the next turn');
      if (requests[1]['x-pending-confirmation'] !== responses[0].advice.pending_confirmation) throw new Error('Wrong confirmation token');
      if (variant === 'yes' && responses[1].advice.sources.length !== 5) throw new Error('Inspection did not return five files');
      if (variant === 'no' && (responses[1].advice.tool || responses[1].advice.sources.length)) throw new Error('Cancellation inspected files');
      if (errors.length) throw new Error(errors.join('; '));
      outcomes.push({variant, heard: responses.map(r => r.heard), modes: responses.map(r => r.advice.mode), sameSession: true, tokenCarried: true, resumedListening: true, stopState: await p.locator('#listen-state').innerText(), errors});
      await p.close();
    }
    return outcomes;
  } finally { await browser.close(); }
}
