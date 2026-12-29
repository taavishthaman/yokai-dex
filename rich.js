'use strict';
/* Story text: **bold**, *italic*, ~~struck~~, blank lines between paragraphs, a lone * between scenes,
   and {漢字|かんじ} for furigana. Everything is escaped first, so the text can never add its own tags. */
(root => {
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const ruby = s => esc(s).replace(/\{([^{}|]+)\|([^{}|]+)\}/g, '<ruby>$1<rt>$2</rt></ruby>');
  const plain = s => s.replace(/\{([^{}|]+)\|[^{}|]+\}/g, '$1');
  const kana = s => s.replace(/\{[^{}|]+\|([^{}|]+)\}/g, '$1');
  const line = s => ruby(s)
    .replace(/\*\*\*(.+?)\*\*\*/gs, '<strong><em>$1</em></strong>')
    .replace(/\*\*(.+?)\*\*/gs, '<strong>$1</strong>')
    .replace(/\*(.+?)\*/gs, '<em>$1</em>')
    .replace(/~~(.+?)~~/gs, '<s>$1</s>');
  const rich = s => s.split(/\n\s*\n/).map(p => /^\s*[*＊]\s*$/.test(p) ? '<hr>' : `<p>${line(p.trim()).replace(/\n/g, '<br>')}</p>`).join('');
  Object.assign(root, { esc, ruby, plain, kana, rich });
})(typeof module === 'object' ? module.exports : window);
