// The theme, the menu on a phone, copying code, and the search. The pages can be read without it
(function () {
  const root = document.documentElement
  const $ = s => document.querySelector(s)

  $('.theme').onclick = () => {
    const dark = root.dataset.theme ? root.dataset.theme == 'dark' : matchMedia('(prefers-color-scheme: dark)').matches
    root.dataset.theme = dark ? 'light' : 'dark'
    try { localStorage.setItem('express-theme', root.dataset.theme) } catch (e) {}
  }

  const menu = $('#menu'), button = $('.menu-button')
  const showMenu = on => {
    menu.classList.toggle('open', on)
    button.setAttribute('aria-expanded', on)
    document.body.style.overflow = on ? 'hidden' : ''
  }
  button.onclick = () => showMenu(!menu.classList.contains('open'))
  matchMedia('(max-width: 820px)').addEventListener('change', () => showMenu(false))
  const here = menu.querySelector('[aria-current]')
  if (here && here.offsetTop > menu.clientHeight - 80) menu.scrollTop = here.offsetTop - menu.clientHeight / 2

  for (const block of document.querySelectorAll('.code[data-lang]')) {
    const copy = document.createElement('button')
    copy.className = 'copy'
    copy.textContent = 'Copy'
    copy.onclick = async () => {
      try {
        await navigator.clipboard.writeText(block.querySelector('code').textContent + '\n')
        copy.textContent = 'Copied'
      } catch (e) { copy.textContent = 'Not copied' }
      setTimeout(() => copy.textContent = 'Copy', 1500)
    }
    block.append(copy)
  }

  // the part that is read now, in the list at the right
  const links = new Map([...document.querySelectorAll('aside a')].map(a => [a.hash.slice(1), a]))
  const heads = [...links.keys()].map(id => document.getElementById(id))
  let waiting = false
  const mark = () => {
    waiting = false
    let now = null
    for (const h of heads) if (h.getBoundingClientRect().top < 120) now = h
    for (const [id, a] of links) a.classList.toggle('now', !!now && id == now.id)
  }
  addEventListener('scroll', () => { if (!waiting) { waiting = true; requestAnimationFrame(mark) } }, { passive: true })
  mark()

  // -- search -------------------------------------------------------------------------
  const input = $('#search'), hits = $('#hits')
  let items = null, loading = null, at = -1

  // [title, page, anchor, text, title of the page, 1 for a name of the reference]
  const load = () => loading = loading || fetch('assets/search.json').then(r => {
    if (!r.ok) throw new Error(r.status)
    return r.json()
  }).then(list => items = list.map(i => ({ i, name: i[0].toLowerCase(), text: i[3].toLowerCase() })))
    .catch(() => { loading = null })

  const score = (e, words, all) => {
    let n = 0
    const last = e.name.split('.').pop()
    for (const w of words) {
      if (e.name == w || last == w) n += 60
      else if (e.name.startsWith(w) || last.startsWith(w)) n += 30
      else if (e.name.includes(w)) n += 15
      else if (e.text.includes(w)) n += 4
      else return 0
    }
    if (e.name == all) n += 60
    if (!e.i[5]) n += 6          // a guide before a member
    if (!e.i[2]) n += 5          // and a whole page before a part of it
    return n - e.name.length / 40
  }

  const select = n => {
    const all = hits.querySelectorAll('a')
    if (!all.length) return
    at = (n + all.length) % all.length
    all.forEach((a, i) => a.setAttribute('aria-selected', i == at))
    all[at].scrollIntoView({ block: 'nearest' })
    input.setAttribute('aria-activedescendant', all[at].id)
  }
  const show = on => { hits.hidden = !on; input.setAttribute('aria-expanded', on) }

  const search = async () => {
    const all = input.value.trim().toLowerCase()
    if (!all) return show(false)
    if (!items) await load()
    if (all != input.value.trim().toLowerCase()) return
    hits.textContent = ''
    input.removeAttribute('aria-activedescendant')
    const say = s => { const p = document.createElement('p'); p.textContent = s; hits.append(p) }
    if (!items) say('The search could not be loaded. Is the page opened from a file?')
    else {
      const words = all.split(/\s+/)
      const found = items.map(e => [score(e, words, all), e.i]).filter(x => x[0] > 0).sort((a, b) => b[0] - a[0]).slice(0, 12)
      if (!found.length) say('Nothing found for “' + input.value.trim() + '”.')
      found.forEach(([, i], n) => {
        const a = document.createElement('a')
        a.href = i[1] + '.html' + (i[2] ? '#' + i[2] : '')
        a.id = 'hit' + n
        a.setAttribute('role', 'option')
        a.tabIndex = -1
        const b = document.createElement('b'), where = document.createElement('em'), text = document.createElement('span')
        b.textContent = i[0]
        if (i[5]) b.className = 'name-hit'
        where.textContent = i[4]
        text.textContent = i[3]
        a.append(b, where, text)
        a.onclick = () => { show(false); showMenu(false) }
        hits.append(a)
      })
    }
    show(true)
    select(0)
  }
  input.onfocus = () => { load(); if (input.value) search() }
  input.oninput = search
  input.onkeydown = e => {
    if (e.key == 'ArrowDown') { e.preventDefault(); select(at + 1) }
    else if (e.key == 'ArrowUp') { e.preventDefault(); select(at - 1) }
    else if (e.key == 'Enter') { const a = hits.querySelectorAll('a')[at]; if (a && !hits.hidden) { a.click(); input.blur() } }
    else if (e.key == 'Escape') { show(false); input.blur() }
  }
  document.addEventListener('click', e => { if (!e.target.closest('.search')) show(false) })
  document.addEventListener('keydown', e => {
    if (e.key == 'Escape') showMenu(false)
    if (e.key == '/' && !e.ctrlKey && !e.metaKey && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); input.focus() }
  })
})()
