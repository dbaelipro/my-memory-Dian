// Relève les posts enregistrés sur LinkedIn, à exécuter par Claude dans Chrome.
//
// Usage : dans un onglet ouvert sur https://www.linkedin.com/my-items/saved-posts/,
// exécuter ce fichier, puis appeler les fonctions une par une (chaque appel doit
// rester sous 40 secondes, et une valeur renvoyée est coupée vers 1 000 caractères).
//
//   LI.setKnown("id1,id2,…")   identifiants déjà importés (python3 _memory_engine/bin/linkedin.py known)
//   await LI.more(25000)        fait défiler la liste au plus 25 s, et s'arrête dès qu'elle est
//                               complète (dix posts déjà importés en fin de liste) ; à répéter
//   LI.report(30)               posts non importés de moins de 30 jours ; listeComplete quand la
//                               liste se termine par dix posts déjà importés
//                               (LI.report(0) : tous les posts nouveaux, sans limite de date)
//   await LI.fetchLot(0, 10)    récupère le contenu des posts à importer, de la position 0 à 9
//   LI.show()                   affiche le lot dans la page : le lire avec get_page_text
//
// Lecture seule : rien n'est modifié sur LinkedIn. show() remplace l'affichage de
// l'onglet ; recharger la page pour relever de nouveau.
window.LI = (() => {
  let known = new Set();
  let lot = [];
  let listed = [];
  const dateOf = id => new Date(Number(BigInt(id) >> 22n)).toISOString().slice(0, 10);
  const decode = s => { const t = document.createElement('textarea'); t.innerHTML = s; return t.value; };
  // Espaces normalisés, à l'identique de normalize() dans _memory_engine/bin/linkedin.py.
  const norm = s => (s || '').replace(/\r\n?/g, '\n').replace(/[\u00a0\u202f\u2007\t ]+/g, ' ')
    .replace(/ *\n */g, '\n').replace(/\n{3,}/g, '\n\n').replace(/^[ \n]+|[ \n]+$/g, '');
  const ids = () => {
    const found = [...document.querySelectorAll('a[href*="/feed/update/urn:li:"]')]
      .map(a => (a.href.match(/urn:li:[a-zA-Z]+:(\d+)/) || [])[1]).filter(Boolean);
    if (found.length) listed = [...new Set(found)];
    return listed;
  };
  // Les posts nouveaux sont ceux dont l'identifiant n'est pas connu, où qu'ils soient dans
  // la liste. La liste est complète quand ses dix derniers posts sont tous connus : le
  // défilement a dépassé les nouveautés et atteint ce qui est déjà importé.
  const todo = days => {
    const all = ids();
    const fresh = all.filter(i => !known.has(i));
    let tailKnown = 0;
    for (let i = all.length - 1; i >= 0 && known.has(all[i]); i--) tailKnown++;
    const cut = days > 0 ? new Date(Date.now() - days * 86400000).toISOString().slice(0, 10) : '0000-00-00';
    return { all, fresh, tailKnown, cut, recent: fresh.filter(i => dateOf(i) >= cut) };
  };
  let window_ = 30;
  return {
    setKnown(csv) { known = new Set(csv.split(',').filter(Boolean)); return known.size; },
    async more(ms) {
      const start = Date.now();
      // Pas de défilement inutile : on s'arrête dès que la liste est complète.
      while (Date.now() - start < ms && todo(0).tailKnown < 10) {
        window.scrollTo(0, document.body.scrollHeight);
        const button = [...document.querySelectorAll('button')]
          .find(b => /more results|plus de résultats/i.test(b.innerText));
        if (button) button.click();
        await new Promise(r => setTimeout(r, 1200));
      }
      return ids().length;
    },
    report(days = 30) {
      window_ = days;
      const t = todo(days);
      return JSON.stringify({
        releves: t.all.length, nouveaux: t.fresh.length, depuis: t.cut, aImporter: t.recent.length,
        connusEnFin: t.tailKnown, listeComplete: t.tailKnown >= 10,
      });
    },
    async fetchLot(from, to) {
      const out = [];
      for (const id of todo(window_).recent.slice(from, to)) {
        const url = 'https://www.linkedin.com/feed/update/urn:li:activity:' + id;
        const page = await fetch(url, { credentials: 'omit', headers: { Accept: 'text/html' } });
        const html = await page.text();
        const meta = p => {
          const m = html.match(new RegExp('<meta[^>]+property="og:' + p + '"[^>]+content="([^"]*)"'));
          return m ? decode(decode(m[1])) : null;
        };
        const text = norm(meta('description'));
        out.push({ id, url, date: dateOf(id), status: page.status, title: meta('title'), text, length: text ? text.length : 0 });
        await new Promise(r => setTimeout(r, 400));
      }
      lot = out;
      return JSON.stringify({ posts: out.length, sansTexte: out.filter(o => !o.text).map(o => o.id), caracteres: out.reduce((n, o) => n + o.length, 0) });
    },
    show() {
      const article = document.createElement('article');
      const pre = document.createElement('pre');
      pre.textContent = JSON.stringify(lot);
      article.appendChild(pre);
      document.body.innerHTML = '';
      document.body.appendChild(article);
      return pre.textContent.length;
    },
  };
})();
