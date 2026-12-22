// Keep each question as one plain string in the index and in exports.
function promptText(text) {
  const end = text.indexOf('?') + 1;
  const start = Math.max(0, text.lastIndexOf('. ', end) + 1);
  const before = text.slice(0, start);
  const ask = text.slice(start, end).trim();
  const after = text.slice(end).trim();
  const facts = before.split(/(?<=\.) /);
  const setup = facts.length < 3 ? esc(before) :
    facts.map(fact=>`<span class="fact">${esc(fact)}</span>`).join(' ');
  return (before ? `<span class="setup">${setup}</span> ` : '') +
    `<strong class="ask">${esc(ask)}</strong>` +
    (after ? ` <span class="follow">${esc(after)}</span>` : '');
}
