/* Hosted copy: static files only, so controls that need the local AI server are left out. */
const aiSettings = /\s*<section class="section-panel settings-panel api-settings">[\s\S]*?<\/section>/;
const aiLink = /<button[^>]*>Add optional AI<\/button>/;
const localSettings = settings, localCoachPage = coach, localRecapPage = recap;
settings = () => localSettings().replace(aiSettings, '');
coach = () => localCoachPage().replace(aiLink, '');
recap = () => localRecapPage().replace(aiLink, '');

// Keep the open page and setup answers when a new version reloads the page.
function restore(saved) {
  if (saved?.view) { view = saved.view; welcomeStep = saved.welcomeStep; draft = saved.draft; filter = saved.filter; search = saved.search; scenario = saved.scenario; }
  render();
  for (const [name, value] of Object.entries(saved?.fields || {})) {
    const field = document.querySelector(`#setup-form [name="${name}"]`);
    if (field) field.value = value;
  }
}
function snapshot() {
  const form = document.getElementById('setup-form');
  return {view, welcomeStep, draft, filter, search, scenario, fields:form ? Object.fromEntries(new FormData(form)) : {}};
}
const hot = window.claude?.hot;
hot?.snapshot(snapshot);
if (hot?.ready) hot.ready(restore); else restore(hot?.data);
