// Cole em javascript_tool (aba do Guruja) com o modal da atividade aberto na aba "Bizu".
// Lê o body do último <iframe> do modal, tira estilos e atributos (mantém negrito,
// itálico, sublinhado, src das imagens e colspan/rowspan), desfaz <span> vazios e
// devolve o HTML com o SHA-256 do texto. O "pad" força a ferramenta a gravar o
// resultado em tool-results/, de onde importar.py tira o HTML sem redigitar.
const fr = [...document.querySelectorAll('iframe')];
const b = fr[fr.length - 1].contentDocument.body;
const c = b.cloneNode(true);
c.querySelectorAll('script,style').forEach(x => x.remove());
c.querySelectorAll('*').forEach(e => {
  const st = e.getAttribute('style') || '';
  const keep = [];
  if (/font-weight\s*:\s*(bold|[6-9]00)/i.test(st)) keep.push('font-weight:700');
  if (/font-style\s*:\s*italic/i.test(st)) keep.push('font-style:italic');
  if (/text-decoration[^;]*underline/i.test(st)) keep.push('text-decoration:underline');
  const src = e.tagName === 'IMG' ? e.getAttribute('src') : null;
  const cs = e.getAttribute('colspan'), rs = e.getAttribute('rowspan');
  [...e.attributes].forEach(a => e.removeAttribute(a.name));
  if (keep.length) e.setAttribute('style', keep.join(';'));
  if (src) e.setAttribute('src', src);
  if (cs) e.setAttribute('colspan', cs);
  if (rs) e.setAttribute('rowspan', rs);
});
let h = c.innerHTML;
for (let i = 0; i < 6; i++) h = h.replace(/<span>((?:(?!<\/?span)[\s\S])*)<\/span>/g, '$1');
const t = new DOMParser().parseFromString(h, 'text/html').body.textContent
  .replace(/[\s ​️]+/g, '');
const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t));
({
  hash: [...new Uint8Array(buf)].map(x => x.toString(16).padStart(2, '0')).join(''),
  imgs: b.querySelectorAll('img').length,
  tables: b.querySelectorAll('table').length,
  html: h,
  pad: '.'.repeat(120000),
})
