'use strict';
const $ = (id) => document.getElementById(id);
async function copyText(text) {
  if (navigator.clipboard && window.isSecureContext) {
    await navigator.clipboard.writeText(text);
    return;
  }
  const input = document.createElement('textarea');
  input.value = text;
  input.style.position = 'fixed';
  input.style.opacity = '0';
  document.body.append(input);
  input.select();
  const copied = document.execCommand('copy');
  input.remove();
  if (!copied) throw new Error('Clipboard unavailable');
}
const form = $('submission');
if (form) {
  const draft = $('draft');
  const email = ['bookendlessapp','gmail.com'].join('@');
  function clearDraft() {
    draft.hidden = true;
    ['recipient','subject','message'].forEach(id => $(id).value = '');
    $('form-status').textContent = '';
    $('draft-status').textContent = '';
  }
  form.addEventListener('input', () => { if (!draft.hidden) clearDraft(); });
  form.addEventListener('reset', clearDraft);
  form.addEventListener('submit', e => {
    e.preventDefault();
    const data = new FormData(form);
    const val = k => String(data.get(k) || '').trim();
    const keyFields = ['title','author','genre','description','credit','buy','audience'];
    if (keyFields.some(k => !val(k))) {
      $('form-status').textContent = 'Please complete all required fields with text.';
      return;
    }
    if (!['All ages','Young adult','Mature themes'].includes(val('audience'))) {
      $('form-status').textContent = 'Choose an intended reading audience.'; return;
    }
    if (val('audience') === 'Mature themes' && !val('contentNotes')) {
      $('form-status').textContent = 'Please add content guidance for mature themes.'; return;
    }
    if (!['adult','permission','contentPolicy'].every(k => data.has(k))) {
      $('form-status').textContent = 'Please confirm the required submission statements.'; return;
    }
    for (const key of ['buy','website']) {
      if (!val(key)) continue;
      try { if (new URL(val(key)).protocol !== 'https:') throw Error(); }
      catch { $('form-status').textContent = 'Use an HTTPS link for the purchase page and author website.'; return; }
    }
    const subject = 'Indie Author Alley submission: ' + val('title');
    const body = [
      'Hello Bookendless,', '',
      'Please consider my book for Indie Author Alley.', '',
      'Title: ' + val('title'),
      'Author: ' + val('author'),
      'Genre: ' + val('genre'),
      'Intended audience: ' + val('audience'),
      'Content guidance: ' + (val('contentNotes') || 'No additional guidance supplied'),
      'ISBN / ASIN: ' + (val('identifier') || 'Not provided'),
      'Purchase / publisher page: ' + val('buy'),
      'Author website: ' + (val('website') || 'Not provided'), '',
      'Description:', val('description'), '',
      'Cover credit: ' + val('credit'), '',
      'I confirm that I am at least 18 and authorized to submit this work.',
      'I have the rights or permission needed to let Bookendless display my supplied cover and description for book discovery on its website, library and VR experiences.',
      'I have accurately described the book’s audience and relevant content, and understand that sexually explicit material is not accepted for the public catalog.',
      data.has('sample') ? 'I also authorize display of the optional sample I supply, if accepted.' : 'No sample permission provided.',
      '', 'I will attach my cover artwork and any optional sample before sending.'
    ].join('\n');
    $('recipient').value = email;
    $('subject').value = subject;
    $('message').value = body;
    $('form-status').textContent = 'Draft prepared locally. Nothing has been sent.';
    draft.hidden = false;
    draft.scrollIntoView({behavior:'instant',block:'nearest'});
  });
  $('open-email').addEventListener('click', () => {
    const href = 'mailto:' + email + '?subject=' + encodeURIComponent($('subject').value) + '&body=' + encodeURIComponent($('message').value);
    if (href.length > 1800) { $('draft-status').textContent = 'This draft is long. Copy the message and paste it into your email app to avoid truncation.'; return; }
    location.href = href;
    $('draft-status').textContent = 'Review the draft in your email app and attach the cover before sending.';
  });
  $('copy-draft').addEventListener('click', async () => {
    try { await copyText($('message').value); $('draft-status').textContent = 'Message copied. Paste it into your email app, then attach the cover.'; }
    catch { $('message').select(); $('draft-status').textContent = 'Select and copy the message manually.'; }
  });
  form.hidden = false; // Keep author inputs unavailable if the script cannot initialize.
}
const search = $('book-search');
if(search){
  const books = Array.from(document.querySelectorAll('.book-card'));
  const genre = $('genre-filter');
  const normalize = s => s.normalize('NFD').replace(/\p{Diacritic}/gu,'').toLowerCase();
  function filter(){
    const q = normalize(search.value.trim());
    let count = 0;
    for(const book of books){
      const match = (!genre.value || book.dataset.genre === genre.value) &&
        normalize(book.dataset.title + ' ' + book.dataset.author).includes(q);
      book.hidden = !match;
      if(match) count++;
    }
    $('result-count').textContent = count + (count===1?' book':' books');
    $('no-results').hidden = count !== 0;
  }
  search.addEventListener('input',filter);
  genre.addEventListener('change',filter);
  $('reset-search').addEventListener('click',()=>{search.value='';genre.value='';filter();search.focus();});
  for(const book of books){
    book.querySelector('.copy-book').addEventListener('click', async ()=>{
      const line = book.dataset.title + ' - ' + book.dataset.author;
      const status = book.querySelector('.copy-status');
      try{await copyText(line);status.textContent='Copied. In Your books, paste and choose Add to my books.';}
      catch{status.textContent='Copy manually: '+line;}
    });
  }
}
