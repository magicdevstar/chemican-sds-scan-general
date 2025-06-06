const escapeMap = {
  "&": "&amp;",
  "<": "&lt;",
  ">": "&gt;",
  '"': "&quot;",
  "'": "&#39;",
  "|": "&#124;",
  "~": "&#126;",
  "\\": "&#92;",
  ".": "&#46;",
};

const decodeEscapedCharacter = (text) => {
  const unescapeMap = Object.fromEntries(
    Object.entries(escapeMap).map(([char, esc]) => [esc, char])
  );  
  const pattern = new RegExp(Object.keys(unescapeMap).join("|"), "g");
  return text.replace(pattern, (match) => unescapeMap[match]);
};
