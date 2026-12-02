(function () {
  const digits = {"0":"۰","1":"۱","2":"۲","3":"۳","4":"۴","5":"۵","6":"۶","7":"۷","8":"۸","9":"۹"};
  const convert = value => String(value).replace(/[0-9]/g, d => digits[d]);
  function convertText(root) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(node => {
      const parent = node.parentElement;
      if (!parent || parent.closest('script,style,code,pre,.keep-latin-digits')) return;
      const next = convert(node.nodeValue);
      if (next !== node.nodeValue) node.nodeValue = next;
    });
  }
  function convertAttributes(root) {
    root.querySelectorAll('[placeholder],[title],[aria-label]').forEach(el => {
      ['placeholder','title','aria-label'].forEach(attr => {
        if (el.hasAttribute(attr)) el.setAttribute(attr, convert(el.getAttribute(attr)));
      });
    });
  }
  function run(root) { convertText(root); convertAttributes(root); }
  document.addEventListener('DOMContentLoaded', function () {
    run(document.body);
    const observer = new MutationObserver(records => records.forEach(record => {
      record.addedNodes.forEach(node => {
        if (node.nodeType === Node.TEXT_NODE) {
          const parent = node.parentElement;
          if (parent && !parent.closest('script,style,code,pre,.keep-latin-digits')) node.nodeValue = convert(node.nodeValue);
        } else if (node.nodeType === Node.ELEMENT_NODE) run(node);
      });
    }));
    observer.observe(document.body, {childList:true,subtree:true});
  });
})();
