/**
 * The message the contact form hands to WhatsApp.
 *
 * Nothing is stored: the visitor writes the form, this module composes one
 * short message and the browser opens WhatsApp with it. The practical cap for
 * a wa.me link is around 1,500 characters, so the message is built compactly
 * and the least useful part is dropped whole rather than cut mid-word.
 */

export const LIMIT = 1500;

/** Product and service names the CTAs can carry, keyed by the page slug. */
export const REQUESTS = {
  erp360: ['ERP360', 'ERP360'],
  worktracker: ['WorkTracker', 'WorkTracker'],
  yourspace: ['YourSpace', 'YourSpace'],
  gathering: ['Liqaa', 'Liqaa'],
  loqma: ['Loqma', 'لقمة'],
  crisis: ['Crisis management planning', 'التخطيط لإدارة الأزمات'],
  continuity: ['Business continuity consulting', 'استشارات استمرارية الأعمال'],
  workflows: ['Business process and workflow improvement', 'تحسين العمليات ومسارات العمل'],
  dalili: ['Dalili', 'دليلي'],
  autostop: ['AutoStop', 'أوتو ستوب'],
  trabeza: ['Trabeza', 'ترابيزة'],
  'ai-software': ['AI & intelligent software', 'الذكاء الاصطناعي والبرمجيات الذكية'],
  'websites-ecommerce': ['Websites & e-commerce', 'المواقع والمتاجر الإلكترونية'],
  consulting: ['Business consulting', 'استشارات أعمال'],
};

const KIND = {
  trial: ['trial', 'تجربة'],
  quote: ['quote', 'عرض سعر'],
  demo: ['demo', 'ديمو'],
};

export function requestLabel(slug, lang) {
  if (!slug || !REQUESTS[slug]) return lang === 'ar' ? 'استفسار' : 'Enquiry';
  return REQUESTS[slug][lang === 'ar' ? 1 : 0];
}

export function requestChip({ slug, kind, lang }) {
  const name = requestLabel(slug, lang);
  const action = KIND[kind] ? KIND[kind][lang === 'ar' ? 1 : 0] : null;
  if (!action) return name;
  return lang === 'ar' ? `${action} · ${name}` : `${name} · ${action}`;
}

function lines(state, { withLink = true, about = null } = {}) {
  const ar = state.lang === 'ar';
  const out = [
    `${ar ? 'الطلب' : 'Request'}: ${requestChip(state)}`,
    `${ar ? 'الاسم' : 'Name'}: ${state.name}`,
    `${ar ? 'الشركة' : 'Company'}: ${state.company}`,
    `${ar ? 'الموبايل' : 'Mobile'}: ${state.mobile}`,
    `${ar ? 'النشاط' : 'Business'}: ${about === null ? state.about : about}`,
  ];
  if (withLink && state.link) out.push(`${ar ? 'اللينك' : 'Link'}: ${state.link}`);
  return out;
}

function join(parts) {
  return parts.join('\n');
}

/** Cut at a word boundary, never mid-word, and mark the cut. */
function shorten(text, budget) {
  if (budget <= 1) return '';
  const cut = text.slice(0, budget - 1);
  const space = cut.lastIndexOf(' ');
  const body = space > 20 ? cut.slice(0, space) : cut;
  return `${body.trimEnd()}…`;
}

/**
 * Compose the message. Over the cap: the optional link goes first, then the
 * note is shortened at a word boundary. Name, company, mobile and the request
 * itself are never dropped.
 */
export function composeMessage(state) {
  const full = join(lines(state));
  if (full.length <= LIMIT) return full;

  if (state.link) {
    const withoutLink = join(lines(state, { withLink: false }));
    if (withoutLink.length <= LIMIT) return withoutLink;
  }

  const base = lines(state, { withLink: false });
  const fixed = join([...base.slice(0, 4), '']).length;
  const prefix = `${base[4].split(': ')[0]}: `;
  const room = LIMIT - fixed - prefix.length;
  base[4] = prefix + shorten(state.about, room);
  const out = join(base);
  return out.length <= LIMIT ? out : out.slice(0, LIMIT - 1) + '…';
}

/** A wa.me link for a number and a message, with the text encoded once. */
export function whatsappUrl(number, message) {
  return `https://wa.me/${number}?text=${encodeURIComponent(message)}`;
}
