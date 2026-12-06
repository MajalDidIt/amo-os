# Department Studio

Unlock the Office owner console, choose a template under **Commission
department work**, provide the approved source packet, and assign a worker
and an independent QA worker. The seat workspace presents the appropriate
editor and the exact submitted version. The worker's department Observer
forwards it to QA. A rejected item returns with its finding; a changed
submission creates a new version.

For the Marketing campaign draft, keep the approved claim separate from the optional exact
call to action. If an action is supplied, the draft copy itself must contain
it verbatim before Independent QA can pass that version. Mentioning it in
the draft's verification question does not count. This literal check does
not verify meaning, publication authority, or audience impact.

| Department | Deliverable | Automatic gate before independent QA can pass |
|---|---|---|
| Research | Source table with claim, date, excerpt, limitation | Date and title match; excerpt occurs in the supplied text |
| Web Dev | Local page with a working details disclosure | Approved heading and action label match |
| Marketing | Campaign copy and QA question | Audience and exact approved claim match; copy contains the claim |
| Marketing content plan | Positioning hypothesis, three pillars, 3–7 draft schedule rows, campaign message, measurement and limitations | Audience and objective match; message contains exact approved claim and CTA. Schedule rows are plain text, not executable schedules or verified calendar dates. |
| Operations | Trigger, inputs, steps and failure route | Trigger and escalation match the approved procedure |
| Knowledge | Source-backed brief and limitation | Approved title and verbatim passage |
| Accessibility | Target, criterion, observation and proposed remedy | Target and criterion match; **not** an automated audit |
| Accessibility audit (staged) | Keyboard steps and observed result, specified colors, calculated contrast, finding and next check | Target/action/colors match; sRGB ratio and pass/fail agree with supplied opaque colors. Independent QA must verify actual keyboard evidence and rendered colors. |
| Data Analysis | Total and a reproduction method | Server independently adds the approved whole numbers |
| Customer Experience | Unsent reply and internal note | Case and approved resolution match; reply includes the resolution |
| Documentation | Before/after with verification steps | Existing step matches; revision changes it. Executed procedure evidence requires a separate real test. |
| Localization | Translated text and caveat | Target label and exact glossary terms match; **not** proof of translation quality |

These are checks against supplied records, not an external fact-check.
The content plan is a small planning artifact, not a completed campaign or
automatic multi-floor orchestration. Independent QA must assess coherence,
unsupported promises, feasibility and whether measurement is meaningful; the
literal gates cannot establish strategic quality or audience response. No
research is fetched automatically. New local drafts default to 2,048 output
tokens, with an Owner-selectable maximum of 4,096. Existing saved limits are
preserved. If a plan still truncates, inspect the task's actual budget and
request a scoped change rather than silently switching providers. A larger calendar can be split into reviewed
follow-up work. The Owner can choose **Marketing · Content strategy plan** in
the department template menu; it follows the existing versioned handoff path.
People still judge whether a claim follows from a quote, a draft makes
unsupported promises, a procedure works, or a translation reads naturally.
The Accessibility audit is a report contract, not a WCAG conformance claim:
specified flat colors do not prove rendered contrast across opacity, gradients,
hover/focus states or actual font size. An honest failed contrast result can
pass QA as an accurately reported finding. The report must be checked against
an actual keyboard walk; typed observations alone are not proof.
The Web Dev preview renders approved plain fields using local app code;
it never runs submitted HTML or JavaScript. No templates publish, send,
spend, or change permissions.

## API and review receipts

Owner action `work-start` accepts `template`, `source`, `worker_seat`,
`qa_seat` and `brief`. It can also take a `council` question and invited
departments; the originating department and QA are required. The server
pins the current template and its fingerprint at commission time.

An eligible seat receives `kind: department-artifact`, `contract`,
`contract_version`, `source`, revision and current artifact in its inbox.
Use the existing decision endpoint; a worker supplies the typed
`artifact` and an Observer or QA seat supplies the exact `artifact_version`.
The one-shot local Qwen runner can prepare and submit typed worker drafts;
its review advice never approves the assignment.

The Owner can export an exact passing version from the dossier. The JSON
includes the artifact, its version, and the QA receipt, but not the source
packet or full trail. The content fingerprint is SHA-256 over Python
`json.dumps([id, number, content], ensure_ascii=True, sort_keys=True)`
encoded as UTF-8. This checks content identity, not a digital signature
or the truth of the QA finding. Review downloaded text before sharing.

## Verified evidence

- `test_department_work.py` exercises all twelve contracts through a failed
  QA pass, return, correction and approved version, including non-Design
  council routing, pinned contracts and receipt export.
- The new Accessibility audit's source colors, 4.5:1 normal-text / 3:1
  large-text thresholds, ratio truncation and false-pass rejection were
  exercised in a disposable ledger. A disposable browser confirmed that Tab
  from the launch-key field focused the Open office button and Enter opened
  the Owner panel. Its computed normal-text pair was `#edfbff` over `#083d57`
  without a background image, yielding 10.930:1. The Accessibility worker
  submitted that sampled keyboard/contrast report; its Observer forwarded the
  exact version, QA passed the source checks, and the Section CEO received it.
  `test_accessibility_audit_browser.js` is the reproducible route. This is not
  an all-states or VoiceOver conformance result. The older live Owner process
  does not load this contract; its feature probe keeps the option hidden
  until a controlled restart.
- `test_documentation_procedure_browser.js` ran the Owner stop lesson on a
  disposable order. The run became Stopped with its reason in the stored
  trail; the worker inbox dropped it and an old-revision decision was
  rejected. A Documentation worker then submitted the exact before/after
  guide, its Observer forwarded the version, QA reviewed the observed
  result and the Section CEO received it. The revised Owner field guide
  reflects that tested path. No live run was stopped, and a rejected late
  decision does not prove immediate model-compute termination.
- `test_department_browser.js` covers the Web Dev order and actual QA
  interaction: commission, draft, Observer, preview disclosure, pass,
  owner receipt and download.
- Real local Qwen runs produced a Research source table and a Data
  Analysis total in a disposable ledger. Independent source checks
  passed both. No production work order or external action ran.
