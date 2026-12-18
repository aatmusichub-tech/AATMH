// All About The Music Hub — shared page script
{
  // The forms send for real once the site is on its own domain.
  // In the claude.ai preview the browser blocks outside submissions, so we say so instead.
  const live = !/claude|anthropic|usercontent/i.test(location.hostname);

  // Mobile menu
  const btn = document.getElementById('menu'), nav = document.querySelector('nav.main');
  if (btn && nav) btn.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
  });

  // Newsletter signup -> MailerLite "Website form" (General group, double opt-in)
  const ML = 'https://assets.mailerlite.com/jsonp/1641073/forms/159042700930188610/subscribe';
  document.querySelectorAll('form.signup').forEach(f => {
    const msg = f.querySelector('.msg');
    // A form can name a different MailerLite form with data-ml="<form id>" (e.g. volunteers)
    f.action = f.dataset.ml ? ML.replace('159042700930188610', f.dataset.ml) : ML;
    f.method = 'post'; f.target = 'ml-sink';
    f.addEventListener('submit', e => {
      if (!f.checkValidity()) { e.preventDefault(); f.reportValidity(); return; }
      // Tick boxes with no name are joined into one hidden field, e.g. data-combine="fields[mm_interest]"
      if (f.dataset.combine) {
        const h = f.querySelector(`input[type=hidden][name="${f.dataset.combine}"]`);
        if (h) h.value = [...f.querySelectorAll('input[type=checkbox]:checked')].map(c => c.value).join(', ');
      }
      if (!live) {
        e.preventDefault();
        msg.textContent = 'Preview only: this form connects to MailerLite once the site is live on allaboutthemusichub.org.';
      } else {
        msg.textContent = f.dataset.done || 'Thank you! We have sent you an email. Click the link in it to confirm your subscription.';
        setTimeout(() => f.reset(), 300);
      }
      msg.classList.add('show');
    });
  });
  if (document.querySelector('form.signup, #enquiry') && !document.getElementById('ml-sink')) {
    const fr = document.createElement('iframe');
    fr.name = fr.id = 'ml-sink'; fr.hidden = true; fr.title = 'signup';
    document.body.appendChild(fr);
  }

  // Enquiry form -> opens the visitor's email app addressed to the Hub
  const q = document.getElementById('enquiry');
  if (q) {
    const msg = q.querySelector('.msg');
    q.addEventListener('submit', e => {
      e.preventDefault();
      if (!q.checkValidity()) { q.reportValidity(); return; }
      const v = id => document.getElementById(id).value.trim();
      const subject = `Website enquiry: ${v('q-topic')} (${v('q-name')})`;
      const body = `Name: ${v('q-name')}\nEmail: ${v('q-email')}\nPhone: ${v('q-phone') || '-'}\nI am: ${v('q-role')}\nAbout: ${v('q-topic')}\n\n${v('q-message')}`;
      // Optional opt-in: also subscribe them via the MailerLite "Message" form
      let extra = '';
      if (document.getElementById('q-optin')?.checked) {
        if (live) {
          const s = document.createElement('form');
          s.action = ML.replace('159042700930188610', '159130499810330036');
          s.method = 'post'; s.target = 'ml-sink'; s.hidden = true;
          const add = (k, val) => { const i = document.createElement('input'); i.type = 'hidden'; i.name = k; i.value = val; s.appendChild(i); };
          add('fields[name]', v('q-name')); add('fields[email]', v('q-email'));
          add('fields[phone]', v('q-phone')); add('fields[type]', v('q-role'));
          add('ml-submit', '1'); add('anticsrf', 'true');
          document.body.appendChild(s); s.submit(); s.remove();
          extra = ' We\'ve also sent you an email to confirm your subscription.';
        } else {
          extra = ' (Preview only: the mailing list opt-in connects to MailerLite once the site is live.)';
        }
      }
      location.href = 'mailto:hello@allaboutthemusichub.org?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
      msg.textContent = 'Your email app should now open with your message ready to send. If it doesn\'t, email us at hello@allaboutthemusichub.org.' + extra;
      msg.classList.add('show');
    });
  }
}
