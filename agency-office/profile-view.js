// Artifact text stays inert.
export function node(tag, value = '', className = '') {
  const e = document.createElement(tag);
  e.textContent = value;
  if (className) e.className = className;
  return e;
}

export function profilePreview(artifact, facts) {
  const preview = node('section', '', 'dossier-preview');
  preview.setAttribute('aria-label', 'Rendered coworker profile');
  const {content, number, version} = artifact;
  const field = (tag, key) => {
    const e = node(tag, content[key]);
    e.dir='auto';
    e.dataset.profileField = key;
    return e;
  };
  const top = node('div', '', 'dossier-identity'), meta = node('div');
  const glyph = node('span', content.name.slice(0, 1).toUpperCase(), 'dossier-monogram');
  glyph.setAttribute('aria-hidden', 'true');
  meta.append(node('small', 'PROFILE / V'+number), field('h3', 'name'), field('p', 'role'));
  top.append(glyph, meta);
  preview.append(top, field('p', 'summary'), node('small', 'NEXT STEP'), field('p', 'next_step'),
    node('code', version.slice(0, 12)));
  if (facts) {
    const lines = node('dl', '', 'dossier-facts');
    lines.append(node('dt', 'Approved name'), node('dd', facts.name),
      node('dt', 'Approved role'), node('dd', facts.role));
    preview.append(lines);
  }
  return preview;
}

export function renderHistory(run, customPreview, download) {
  const box = node('section', '', 'dossier-history');
  const versions = run.profile_versions||run.artifact_versions;
  if (!versions.length) {
    box.append(node('p', 'Waiting for the first artifact from '+run.section+'.'));
    return box;
  }
  const picker = node('select');
  picker.setAttribute('aria-label', run.workflow===4?'Artifact version':'Profile version');
  for (const version of versions) picker.add(new Option('Version ' + version.number, version.number));
  picker.value = versions.at(-1).number;
  const detail = node('div', '', 'dossier-evidence');
  const draw = () => {
    const chosen = versions.find(v => v.number === Number(picker.value));
    const reviews = (run.profile_reviews||run.artifact_reviews).filter(r => r.version === chosen.version);
    const record = node('div', '', 'dossier-receipt');
    record.append(node('small', 'QUALITY RECEIPT'), node('p', 'Submitted by ' + chosen.actor),
      node('p', 'Assigned reviewer: QA worker ' + run.qa_seat));
    if (reviews.length) for (const review of reviews) {
      record.append(node('strong', review.passed ? 'Passed' : 'Returned'),
        node('p', review.finding), node('code', review.actor));
      for (const [field, matched] of Object.entries(review.checks)) {
        record.append(node('p', field + ': ' + (matched ? 'matched source' : 'did not match source')));
      }
      if(review.tester_result){
        const t=review.tester_result, lab=node('section','','tester-panel');
        const history=run.profile_reviews.filter(r=>r.number<chosen.number && r.tester_result?.lens===t.lens && r.tester_result.rubric_version===t.rubric_version);
        lab.append(node('small','Tester Lab · synthetic review'),node('p',run.tester_lab.question),
          node('strong','v'+chosen.number+' · '+t.outcome),node('blockquote',t.quote),node('p',t.observation));
        if(history.length){
          const prior=history.at(-1);
          lab.append(node('strong','v'+prior.number+' '+prior.tester_result.outcome+' → v'+chosen.number+' '+t.outcome));
        }
        lab.append(node('small','One assigned reviewer. Not audience engagement.'));
        for(const child of lab.children)child.dir='auto';
        record.append(lab);
      }
    } else record.append(node('p', 'No independent review for this version.'));
    if(download&&reviews.some(r=>r.passed)){
      const button=node('button','Export reviewed artifact'), status=node('p','');
      button.type='button';status.setAttribute('role','status');
      button.onclick=async()=>{
        button.disabled=true;status.textContent='';
        try{await download(chosen)}catch(error){status.textContent=error.message}
        finally{button.disabled=false}
      };
      record.append(button,status);
    }
    detail.replaceChildren(customPreview?customPreview(chosen):profilePreview(chosen, run.profile_facts), record);
  };
  picker.onchange = draw;
  draw();
  box.append(picker, detail);
  return box;
}
