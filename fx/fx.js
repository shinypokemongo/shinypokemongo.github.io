/* 이로치수집가 도구함 공용 반응 키트 (2026-11-27)
   원본 위치: 2_블로그/예전원고/_공용fx/fx.js → 배포: pogo-site/fx/fx.js (그대로 복사)
   도구 원본에 <script src="/fx/fx.js" defer></script> 한 줄 + data-fx-* 표시만 달면 동작한다.
   계산·데이터는 건드리지 않는다. 화면 반응만.

   자동(표시 없이)
   - 모든 버튼: 누르면 아래로 꾹(01) + 짧은 진동
   - aria-pressed 버튼 묶음(2~8개): 선택이 바뀌면 표시가 옆 칸으로 미끄러짐(02)  · 끄기 data-fx-noseg · 9개 넘어도 켜기 data-fx-seg
   표시로 켜는 것
   data-fx-pick            포켓몬 목록 칸. 고르면(aria-pressed=true) 원고정 링이 조여 듦(03)
   data-fx-copy            복사 버튼. 볼이 흔들리고 별이 튐(04)
   data-fx-roll            결과 숫자. 바뀌면 굴러 올라감(05)  · data-fx-roll="fast" 0.35초
   data-fx-float="결과선택자"  누르면 버튼 글자(×1.6 등)가 떠올라 결과로 빨려 듦(06)
   data-fx-shiny="그림선택자"  이로치로 바뀌면 그림에서 별 반짝(07)
   data-fx-hold            꾹 눌러 확정(08). 0.8초 채우면 'fx-hold' 이벤트, 짧게 누른 click은 막음
   data-fx-max="15" data-fx-msg="…"  범위 밖 숫자면 칸이 흔들리고 안내(09)
   data-fx-advance         (입력칸 묶음) 다 치면 다음 칸으로
   data-fx-iv              개체값 칸 아래에 감정 막대(13). 막대를 쓸면 칸 값이 바뀌고 input 이벤트
   data-fx-shutter="카드선택자"  저장할 때 셔터 번쩍(11)
   data-fx-flip            (목록) 순서가 바뀌면 칸이 새 자리로 미끄러짐(12)  · 항목 키 data-fx-key (없으면 글자)
   data-fx-steps           (섹션 묶음) 위에 붙는 단계 줄(20). 섹션마다 data-fx-step="이름"
   data-fx-empty           빈 목록 장면(19). ="down"이면 아래 화살표
   data-fx-arc             레벨 select/input 위에 CP 반원(14)
   data-fx-hp="배율선택자"   레이드 보스 HP 막대(15)
   data-fx-share="범위선택자" 결과 링크 복사(23). 범위 안 [data-fx-state] 칸 값·눌림을 #s= 로
   data-fx-param="이름"     주소 ?이름=값 으로 칸 채우기 (버튼은 data-fx-value="값"도). 도구가 직접 읽을 값은 FX.params
   (자동) 결과 링크 범위의 칸은 마지막 값을 이 기기에 기억 · 끄기 data-fx-noremember
   JS: FX.fly(from,to) · FX.toast(msg,{undo}) · FX.burst(el) · FX.stars(el) · FX.stop(el) · FX.recent · FX.buzz()
*/
(function () {
  'use strict';
  if (window.FX) return;
  const D = document, RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const LANG = (D.documentElement.lang || 'ko').slice(0, 2);
  const T = {
    ko: { undo: '되돌리기', copied: '링크를 복사했어요', boss: '레이드 보스', hit: '공격!', heal: 'HP 다시 채우기', base: '맨몸 100 기준', loading: '불러오는 중…', share: '이 결과 링크 복사', shareFail: '주소창의 링크를 복사해 주세요', hold: '꾹 누르고 있으세요', lv: 'Lv' },
    en: { undo: 'Undo', copied: 'Link copied', boss: 'Raid boss', hit: 'Attack!', heal: 'Refill HP', base: 'Base hit = 100', loading: 'Loading…', share: 'Copy link to this result', shareFail: 'Copy the link from the address bar', hold: 'Keep holding', lv: 'Lv' },
    ja: { undo: '元に戻す', copied: 'リンクをコピーしました', boss: 'レイドボス', hit: 'こうげき！', heal: 'HPを戻す', base: '素の100が基準', loading: '読み込み中…', share: 'この結果のリンクをコピー', shareFail: 'アドレスバーのリンクをコピーしてください', hold: '長押ししてください', lv: 'Lv' },
    zh: { undo: '復原', copied: '已複製連結', boss: '團體戰頭目', hit: '攻擊！', heal: '補滿HP', base: '以基本100為準', loading: '載入中…', share: '複製這個結果的連結', shareFail: '請複製網址列的連結', hold: '請繼續按住', lv: 'Lv' },
    es: { undo: 'Deshacer', copied: 'Enlace copiado', boss: 'Jefe de incursión', hit: '¡Atacar!', heal: 'Recuperar PS', base: 'Golpe base = 100', loading: 'Cargando…', share: 'Copiar enlace del resultado', shareFail: 'Copia el enlace de la barra de direcciones', hold: 'Sigue manteniendo', lv: 'Nv.' },
    pt: { undo: 'Desfazer', copied: 'Link copiado', boss: 'Chefe de Reide', hit: 'Atacar!', heal: 'Recuperar PS', base: 'Golpe base = 100', loading: 'Carregando…', share: 'Copiar link do resultado', shareFail: 'Copie o link da barra de endereços', hold: 'Continue segurando', lv: 'Nv.' },
    fr: { undo: 'Annuler', copied: 'Lien copié', boss: 'Boss de raid', hit: 'Attaque !', heal: 'Restaurer les PV', base: 'Coup de base = 100', loading: 'Chargement…', share: 'Copier le lien du résultat', shareFail: 'Copiez le lien dans la barre d’adresse', hold: 'Continuez d’appuyer', lv: 'N.' },
    de: { undo: 'Rückgängig', copied: 'Link kopiert', boss: 'Raid-Boss', hit: 'Angriff!', heal: 'KP auffüllen', base: 'Basis-Treffer = 100', loading: 'Lädt …', share: 'Ergebnis-Link kopieren', shareFail: 'Kopiere den Link aus der Adresszeile', hold: 'Weiter gedrückt halten', lv: 'Lv.' }
  }[LANG] || null;
  const S = T || { undo: '되돌리기', copied: '링크를 복사했어요', boss: '레이드 보스', hit: '공격!', heal: 'HP 다시 채우기', base: '맨몸 100 기준', loading: '불러오는 중…', share: '이 결과 링크 복사', shareFail: '주소창의 링크를 복사해 주세요', hold: '꾹 누르고 있으세요', lv: 'Lv' };

  /* ---------- CSS ---------- */
  const css = `
:root{--fx-ease:cubic-bezier(.16,1,.3,1);--fx-gold:var(--gold,#FFD166);--fx-accent:var(--lilac,var(--accent,#C6A8FF));--fx-red:var(--red,#FF7A87);--fx-green:var(--green,#6BF2A6)}
button:not(:disabled),[role=button],.chip,summary{transition-property:translate,scale,background-color,border-color,color,box-shadow,opacity;transition-duration:.12s,.12s,.15s,.15s,.15s,.15s,.15s;transition-timing-function:var(--fx-ease)}
button:not(:disabled):active,[role=button]:active{translate:0 2px;scale:.97}
.fx-ghost{position:absolute;z-index:0;pointer-events:none;border-radius:999px;transition:none}
.fx-ring{position:absolute;inset:-3px;border:3px solid var(--fx-accent);border-radius:inherit;pointer-events:none;animation:fx-ring .42s var(--fx-ease) forwards;z-index:3}
@keyframes fx-ring{0%{opacity:0;transform:scale(1.45);border-radius:50%}60%{opacity:1}100%{opacity:0;transform:scale(1)}}
.fx-pop{animation:fx-pop .32s var(--fx-ease)}
@keyframes fx-pop{40%{transform:scale(1.06)}}
.fx-dot{position:fixed;z-index:9999;width:6px;height:6px;border-radius:50%;background:var(--fx-gold);pointer-events:none}
.fx-star{position:fixed;z-index:9999;width:16px;height:16px;pointer-events:none}
.fx-star path{fill:var(--fx-gold)}
.fx-wob{animation:fx-wob .8s ease-in-out}
@keyframes fx-wob{12%{rotate:-8deg}25%{rotate:6deg}37%{rotate:0deg}50%{rotate:-5deg}62%{rotate:4deg}75%{rotate:0deg}}
.fx-float{position:fixed;z-index:9999;font-weight:900;pointer-events:none;white-space:nowrap;color:var(--sky,var(--fx-gold));text-shadow:0 2px 0 rgba(0,0,0,.35)}
.fx-holding{position:relative;overflow:hidden}
.fx-holdfill{position:absolute;inset:0;background:currentColor;opacity:.18;transform-origin:left;transform:scaleX(0);pointer-events:none}
.fx-holding .fx-holdfill{transform:scaleX(1);transition:transform .8s linear}
.fx-bad{animation:fx-shake .36s;border-color:var(--fx-red)!important}
@keyframes fx-shake{20%{translate:-6px 0}40%{translate:6px 0}60%{translate:-4px 0}80%{translate:3px 0}}
.fx-tip{position:fixed;z-index:9999;max-width:260px;padding:6px 10px;border-radius:8px;background:var(--fx-red);color:#1a0d10;font-size:13px;font-weight:700;line-height:1.4;pointer-events:none;animation:fx-in .2s var(--fx-ease)}
@keyframes fx-in{from{opacity:0;translate:0 4px}}
.fx-iv{display:grid;grid-template-columns:repeat(3,1fr);gap:3px;height:12px;margin-top:6px;cursor:pointer;touch-action:none;padding:6px 0;box-sizing:content-box}
.fx-iv i{display:block;border-radius:4px;background:var(--line,rgba(127,127,127,.35));position:relative;overflow:hidden}
.fx-iv i::after{content:"";position:absolute;inset:0;background:#F5A04A;transform-origin:left;transform:scaleX(var(--f,0));transition:transform .15s var(--fx-ease)}
.fx-iv.max i::after{background:#E8434F}
.fx-flash{position:fixed;z-index:9998;background:#fff;pointer-events:none;border-radius:12px;animation:fx-flash .45s ease-out forwards}
@keyframes fx-flash{0%{opacity:.85}100%{opacity:0}}
.fx-steps{position:sticky;top:0;z-index:20;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:4px;padding:6px;margin:0 0 12px;border-radius:12px;background:var(--surface,#1A1830);border:1px solid var(--line,#34305A);box-shadow:0 6px 14px -10px rgba(0,0,0,.5)}
.fx-steps button{min-height:40px;border:0;background:none;border-radius:8px;color:var(--faint,var(--dim,#9590B3));font:inherit;font-size:12.5px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:5px;cursor:pointer;padding:0 2px}
.fx-steps .d{flex:none;width:22px;height:22px;border-radius:50%;border:2px solid var(--line,#34305A);display:grid;place-items:center;font-size:12.5px;transition:all .25s var(--fx-ease)}
.fx-steps button.ok{color:var(--fx-green)}.fx-steps button.ok .d{background:var(--fx-green);border-color:var(--fx-green);color:var(--ink,#0F0D1C)}
.fx-steps button.cur .d{border-color:currentColor}
.fx-toast{position:fixed;left:50%;bottom:max(16px,env(safe-area-inset-bottom,0px));translate:-50% 140%;z-index:9999;display:flex;align-items:center;gap:12px;min-height:48px;padding:6px 8px 6px 16px;border-radius:12px;background:var(--text,#F1EEFA);color:var(--ink,#0F0D1C);font-size:14.5px;box-shadow:0 10px 30px -8px rgba(0,0,0,.5);transition:translate .3s var(--fx-ease);max-width:calc(100% - 32px);overflow:hidden}
.fx-toast.show{translate:-50% 0}
.fx-toast button{min-height:40px;padding:0 12px;border:0;border-radius:8px;background:transparent;color:inherit;font:inherit;font-weight:800;text-decoration:underline;cursor:pointer}
.fx-toast i{position:absolute;left:0;bottom:0;height:3px;width:100%;background:var(--fx-gold);transform-origin:left}
.fx-empty-ball{display:block;width:40px;height:40px;margin:0 auto 6px;animation:fx-idle 2.6s ease-in-out infinite;transform-origin:50% 90%}
@keyframes fx-idle{0%,70%,100%{rotate:0deg}76%{rotate:-14deg}84%{rotate:10deg}92%{rotate:-5deg}}
.fx-empty-arrow{display:block;margin:4px auto 0;font-size:18px;color:inherit;animation:fx-bob 1.2s ease-in-out infinite}
@keyframes fx-bob{50%{translate:0 5px}}
.fx-arc{display:block;width:min(100%,280px);margin:4px auto 0;touch-action:none;cursor:pointer;overflow:visible}
.fx-arc .bg{fill:none;stroke:var(--line,#34305A);stroke-width:5;stroke-linecap:round}
.fx-arc .fg{fill:none;stroke:var(--text,#F1EEFA);stroke-width:5;stroke-linecap:round}
.fx-arc circle{fill:var(--text,#F1EEFA);stroke:var(--surface-2,var(--surface,#221F3D));stroke-width:3}
.fx-arc text{fill:var(--text,#F1EEFA);font-weight:900;font-size:20px;text-anchor:middle}
.fx-hp{display:grid;gap:10px;margin:12px 0 4px;padding:12px;border-radius:12px;background:var(--surface-2,rgba(127,127,127,.12))}
.fx-hp .lab{display:flex;justify-content:space-between;font-size:13px;color:var(--dim,#B4AFCF)}
.fx-hp .lab b{color:var(--text,#F1EEFA);font-variant-numeric:tabular-nums}
.fx-hp .bar{position:relative;height:14px;border-radius:999px;background:var(--line,#34305A);overflow:hidden}
.fx-hp .bar i{position:absolute;inset:0;transform-origin:left}
.fx-hp .lag{background:#F5A04A;transition:transform .6s .25s ease-out}
.fx-hp .now{background:var(--fx-green);transition:transform .15s}
.fx-hp .row{display:flex;gap:8px;flex-wrap:wrap}
.fx-hp .row button{min-height:44px;padding:0 16px;border-radius:12px;font:inherit;font-weight:800;cursor:pointer;border:1px solid var(--line,#34305A);background:var(--surface,#1A1830);color:var(--text,#F1EEFA)}
.fx-hp .row button.fx-go{background:var(--fx-gold);border-color:var(--fx-gold);color:#1E1400}
.fx-hp.shake .bar{animation:fx-shake .25s}
.fx-stop{display:grid;justify-items:center;gap:6px;padding:14px 0}
.fx-stop svg{width:84px;height:84px}
.fx-stop.spin svg{animation:fx-spin .55s linear infinite}
@keyframes fx-spin{to{rotate:360deg}}
.fx-stop .face{fill:#3BB8F0;stroke:#1B7FB8;transition:fill .3s,stroke .3s}
.fx-stop.used .face{fill:#B26CF0;stroke:#7B3CC0}
.fx-stop p{margin:0;font-size:14px;color:var(--dim,#B4AFCF)}
.fx-share{display:inline-flex;align-items:center;gap:6px}
@media (prefers-reduced-motion: reduce){
  button:active,[role=button]:active{translate:none;scale:none}
  .fx-ring,.fx-wob,.fx-pop,.fx-empty-ball,.fx-empty-arrow,.fx-bad{animation:none!important}
  .fx-stop.spin svg{animation-duration:2s}
}`;
  const st = D.createElement('style'); st.id = 'fx-css'; st.textContent = css; (D.head || D.documentElement).appendChild(st);

  /* ---------- 공통 ---------- */
  const buzz = (ms) => { try { const ua = navigator.userActivation; if (ua && !ua.hasBeenActive) return; navigator.vibrate && navigator.vibrate(ms || 8); } catch (e) {} };
  const pressed = (b) => b.getAttribute('aria-pressed') === 'true';
  const rect = (el) => el.getBoundingClientRect();
  const STAR = '<svg class="fx-star" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 0l2.2 7.8L20 10l-7.8 2.2L10 20l-2.2-7.8L0 10l7.8-2.2z"/></svg>';
  const BALL = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5" fill="#fff" stroke="#1a1730" stroke-width="1.5"/><path d="M1.5 12a10.5 10.5 0 0 1 21 0z" fill="#E8434F" stroke="#1a1730" stroke-width="1.5"/><path d="M1.5 12h21" stroke="#1a1730" stroke-width="1.5"/><circle cx="12" cy="12" r="3.2" fill="#fff" stroke="#1a1730" stroke-width="1.5"/></svg>';

  function burst(el, n, dist) {
    if (RM || !el) return; const r = rect(el), cx = r.left + r.width / 2, cy = r.top + r.height / 2; n = n || 10; dist = dist || 44;
    for (let i = 0; i < n; i++) {
      const d = D.createElement('span'); d.className = 'fx-dot'; d.style.left = cx + 'px'; d.style.top = cy + 'px'; D.body.appendChild(d);
      const a = Math.PI * 2 * i / n + Math.random() * .4, rr = dist * (.7 + Math.random() * .5);
      d.animate([{ transform: 'translate(-50%,-50%) scale(1)', opacity: 1 }, { transform: `translate(calc(-50% + ${Math.cos(a) * rr}px),calc(-50% + ${Math.sin(a) * rr}px)) scale(.2)`, opacity: 0 }], { duration: 520, easing: 'cubic-bezier(.16,1,.3,1)' }).onfinish = () => d.remove();
    }
  }
  function stars(el, n) {
    if (RM || !el) return; const r = rect(el), cx = r.left + r.width / 2, cy = r.top + r.height / 2, R = Math.max(40, Math.min(r.width, r.height) * .55); n = n || 7;
    for (let i = 0; i < n; i++) {
      const w = D.createElement('div'); w.innerHTML = STAR; const s = w.firstChild; s.style.left = cx + 'px'; s.style.top = cy + 'px'; D.body.appendChild(s);
      const a = Math.PI * 2 * i / n - Math.PI / 2, rr = R + Math.random() * 14;
      s.animate([{ transform: 'translate(-50%,-50%) scale(0) rotate(0)', opacity: 1 }, { transform: `translate(calc(-50% + ${Math.cos(a) * rr}px),calc(-50% + ${Math.sin(a) * rr}px)) scale(1) rotate(90deg)`, opacity: 1, offset: .6 }, { transform: `translate(calc(-50% + ${Math.cos(a) * (rr + 10)}px),calc(-50% + ${Math.sin(a) * (rr + 10)}px)) scale(0) rotate(180deg)`, opacity: 0 }], { duration: 800, delay: i * 25, easing: 'cubic-bezier(.16,1,.3,1)' }).onfinish = () => s.remove();
    }
  }
  function pop(el) { if (!el || RM) return; el.classList.remove('fx-pop'); void el.offsetWidth; el.classList.add('fx-pop'); }

  /* 01 진동 */
  D.addEventListener('pointerdown', (e) => { const b = e.target.closest && e.target.closest('button:not(:disabled),[role=button]'); if (b) buzz(6); }, true);

  /* 02 미끄러지는 선택 · 03 링 · 07 이로치 — aria-pressed 변화 감시 */
  const lastSel = new WeakMap();
  function segGroup(b) {
    const p = b.parentElement; if (!p || p.closest('[data-fx-noseg],[data-fx-pick]')) return null;
    const sib = [...p.children].filter((x) => x.hasAttribute('aria-pressed'));
    if (sib.filter(pressed).length > 1) return null; // 여러 칸이 켜지는 묶음(구간 고르기)은 건너뜀
    return sib.length >= 2 && (sib.length <= 8 || p.hasAttribute('data-fx-seg')) ? p : null; // 9개 넘는 묶음은 data-fx-seg로 강제
  }
  function ghost(p, from, to) {
    if (RM || !from || !to || from === to) return;
    const pr = rect(p), a = rect(from), b = rect(to); if (!a.width || !b.width) return;
    if (getComputedStyle(p).position === 'static') p.style.position = 'relative';
    const g = D.createElement('span'); g.className = 'fx-ghost';
    const cs = getComputedStyle(to); g.style.background = cs.backgroundColor === 'rgba(0, 0, 0, 0)' ? 'var(--fx-gold)' : cs.backgroundColor; g.style.borderRadius = cs.borderRadius;
    const off = (r) => ({ x: r.left - pr.left + p.scrollLeft - p.clientLeft, y: r.top - pr.top + p.scrollTop - p.clientTop });
    const A = off(a), B = off(b);
    Object.assign(g.style, { left: B.x + 'px', top: B.y + 'px', width: b.width + 'px', height: b.height + 'px' });
    p.insertBefore(g, p.firstChild);
    g.animate([{ transform: `translate(${A.x - B.x}px,${A.y - B.y}px)`, width: a.width + 'px', height: a.height + 'px', opacity: .9 }, { transform: 'none', width: b.width + 'px', height: b.height + 'px', opacity: .9, offset: .85 }, { transform: 'none', opacity: 0 }], { duration: 300, easing: 'cubic-bezier(.16,1,.3,1)' }).onfinish = () => g.remove();
  }
  function ring(el) {
    if (RM || !el) return; if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
    const r = D.createElement('span'); r.className = 'fx-ring'; el.appendChild(r); setTimeout(() => r.remove(), 460);
  }
  new MutationObserver((ms) => {
    const seen = new Set();
    for (const m of ms) {
      const b = m.target; if (!pressed(b) || seen.has(b)) continue; seen.add(b);
      if (b.closest('[data-fx-pick]')) { ring(b); continue; }
      const p = segGroup(b);
      if (p) { ghost(p, lastSel.get(p), b); lastSel.set(p, b); }
    }
  }).observe(D.documentElement, { subtree: true, attributes: true, attributeFilter: ['aria-pressed'], attributeOldValue: false });
  function seedSel() { D.querySelectorAll('[aria-pressed="true"]').forEach((b) => { const p = segGroup(b); if (p) lastSel.set(p, b); }); }

  /* 04 복사 */
  D.addEventListener('click', (e) => {
    const b = e.target.closest && e.target.closest('[data-fx-copy]'); if (!b) return;
    b.classList.remove('fx-wob'); void b.offsetWidth; b.classList.add('fx-wob');
    setTimeout(() => { burst(b, 10, 46); buzz(12); }, RM ? 0 : 750);
  });

  /* 05 숫자 굴림 */
  const NUM = /\d[\d,]*(?:\.\d+)?/g;
  function rollEl(el) {
    let prev = el.textContent, busy = false, raf = 0;
    const ob = new MutationObserver(() => {
      if (busy) return; const now = el.textContent; if (now === prev) return;
      const a = prev.match(NUM) || [], b = now.match(NUM) || []; const old = prev; prev = now;
      if (RM || !b.length || a.length !== b.length) { pop(el); return; }
      const from = a.map((x) => parseFloat(x.replace(/,/g, ''))), to = b.map((x) => parseFloat(x.replace(/,/g, '')));
      if (from.every((v, i) => v === to[i])) return;
      const dec = b.map((x) => (x.split('.')[1] || '').length), comma = b.map((x) => x.includes(','));
      // 숫자가 든 글자 노드만 굴리고 끝나면 원래 글자로 정확히 되돌린다
      const nodes = []; const w = D.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) if (/\d/.test(n.nodeValue)) nodes.push([n, n.nodeValue]);
      const t0 = performance.now(), ms = el.getAttribute('data-fx-roll') === 'fast' ? 350 : 600; cancelAnimationFrame(raf);
      const fmt = (v, i) => { const s = v.toFixed(dec[i]); if (!comma[i]) return s; const [ii, dd] = s.split('.'); return ii.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (dd ? '.' + dd : ''); };
      const step = (tt) => {
        const p = Math.min(1, (tt - t0) / ms), k = 1 - Math.pow(1 - p, 3); let idx = 0; busy = true;
        for (const [node, orig] of nodes) { if (!node.isConnected) continue; node.nodeValue = p >= 1 ? orig : orig.replace(NUM, () => { const i = idx++; return i < to.length ? fmt(from[i] + (to[i] - from[i]) * k, i) : ''; }); }
        ob.takeRecords(); busy = false; if (p < 1) raf = requestAnimationFrame(step); else { prev = el.textContent; pop(el); }
      };
      raf = requestAnimationFrame(step); void old;
    });
    ob.observe(el, { subtree: true, childList: true, characterData: true });
  }

  /* 06 떠오르는 배율 */
  D.addEventListener('click', (e) => {
    const b = e.target.closest && e.target.closest('[data-fx-float]'); if (!b || RM) return;
    setTimeout(() => {
      if (b.hasAttribute('aria-pressed') && !pressed(b)) return;
      const tgt = D.querySelector(b.getAttribute('data-fx-float')); if (!tgt) return;
      const m = (b.textContent.match(/[×x]\s?[\d.]+|[+\-]\d+%/) || [])[0]; if (!m) return;
      const a = rect(b), z = rect(tgt), f = D.createElement('span'); f.className = 'fx-float'; f.textContent = m.replace('x', '×'); f.style.fontSize = '20px'; D.body.appendChild(f);
      const x0 = a.left + a.width / 2, y0 = a.top, x1 = z.left + z.width / 2, y1 = z.top + z.height / 2;
      f.animate([{ left: x0 + 'px', top: y0 + 'px', transform: 'translate(-50%,-50%) scale(.8)', opacity: 0 }, { left: x0 + 'px', top: (y0 - 34) + 'px', transform: 'translate(-50%,-50%) scale(1.15)', opacity: 1, offset: .35 }, { left: x1 + 'px', top: y1 + 'px', transform: 'translate(-50%,-50%) scale(.5)', opacity: 0 }], { duration: 700, easing: 'cubic-bezier(.5,0,.3,1)' }).onfinish = () => f.remove();
    }, 0);
  });

  /* 07 이로치 — 버튼에 data-fx-shiny="그림선택자" data-fx-shiny-on (이로치 쪽 버튼에만) */
  D.addEventListener('click', (e) => {
    const b = e.target.closest && e.target.closest('[data-fx-shiny][data-fx-shiny-on]'); if (!b) return;
    setTimeout(() => { if (b.hasAttribute('aria-pressed') && !pressed(b)) return; D.querySelectorAll(b.getAttribute('data-fx-shiny')).forEach((t) => { pop(t); stars(t); }); buzz(10); }, 30);
  });

  /* 08 꾹 눌러 확정 */
  let holdT = 0, holdB = null, holdOK = false;
  D.addEventListener('pointerdown', (e) => {
    const b = e.target.closest && e.target.closest('[data-fx-hold]'); if (!b || b.disabled) return;
    holdB = b; holdOK = false; if (!b.querySelector('.fx-holdfill')) { const f = D.createElement('span'); f.className = 'fx-holdfill'; b.prepend(f); }
    b.classList.add('fx-holding');
    holdT = setTimeout(() => { holdOK = true; b.classList.remove('fx-holding'); buzz(30); b.dispatchEvent(new CustomEvent('fx-hold', { bubbles: true })); }, 800);
  });
  const holdEnd = () => { clearTimeout(holdT); if (holdB) holdB.classList.remove('fx-holding'); };
  ['pointerup', 'pointercancel', 'pointerleave'].forEach((t) => D.addEventListener(t, holdEnd, true));
  D.addEventListener('click', (e) => {
    const b = e.target.closest && e.target.closest('[data-fx-hold]'); if (!b) return;
    e.stopImmediatePropagation(); e.preventDefault();
    if (!holdOK && e.detail !== 0) tip(b, b.getAttribute('data-fx-hold-msg') || S.hold);
    if (e.detail === 0) b.dispatchEvent(new CustomEvent('fx-hold', { bubbles: true })); // 키보드 Enter는 바로 확정
    holdOK = false;
  }, true);
  D.addEventListener('contextmenu', (e) => { if (e.target.closest && e.target.closest('[data-fx-hold]')) e.preventDefault(); });

  /* 09 범위 밖 숫자 · 다음 칸 */
  let tipEl = null, tipT = 0;
  function tip(el, msg) {
    if (!msg) return; if (tipEl) tipEl.remove(); clearTimeout(tipT);
    const r = rect(el); tipEl = D.createElement('div'); tipEl.className = 'fx-tip'; tipEl.textContent = msg; D.body.appendChild(tipEl);
    const w = tipEl.offsetWidth; tipEl.style.left = Math.max(8, Math.min(innerWidth - w - 8, r.left + r.width / 2 - w / 2)) + 'px'; tipEl.style.top = (r.bottom + 6) + 'px';
    tipT = setTimeout(() => { tipEl && tipEl.remove(); tipEl = null; }, 1800);
  }
  D.addEventListener('input', (e) => {
    const el = e.target; if (!el.matches || !el.matches('input[data-fx-max]')) return;
    const raw = String(el.value).trim(); if (raw === '') return; const v = parseFloat(raw), mx = parseFloat(el.getAttribute('data-fx-max')), mn = parseFloat(el.getAttribute('data-fx-min') || '0');
    if (isNaN(v) || v > mx || v < mn) { el.classList.remove('fx-bad'); void el.offsetWidth; el.classList.add('fx-bad'); setTimeout(() => el.classList.remove('fx-bad'), 400); buzz(20); tip(el, el.getAttribute('data-fx-msg')); }
  }, true);
  D.addEventListener('input', (e) => {
    const el = e.target; const box = el.closest && el.closest('[data-fx-advance]'); if (!box || el.tagName !== 'INPUT' || e.isTrusted === false) return;
    setTimeout(() => {
      const raw = String(el.value), mx = parseFloat(el.getAttribute('data-fx-max') || el.max || '15'), ml = parseInt(el.getAttribute('maxlength') || String(mx).length, 10), v = parseFloat(raw);
      if (raw.length >= ml || (!isNaN(v) && v * 10 > mx)) { const all = [...box.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([disabled])')]; const nx = all[all.indexOf(el) + 1]; if (nx) { nx.focus(); try { nx.select(); } catch (x) {} } }
    }, 0);
  });

  /* 13 감정 막대 */
  function ivBar(input) {
    if (input._fxiv) return; input._fxiv = true;
    const mx = parseFloat(input.getAttribute('data-fx-max') || input.max || '15') || 15;
    const bar = D.createElement('div'); bar.className = 'fx-iv'; bar.setAttribute('aria-hidden', 'true'); bar.innerHTML = '<i></i><i></i><i></i>';
    input.insertAdjacentElement('afterend', bar);
    const draw = () => { const v = Math.max(0, Math.min(mx, parseFloat(input.value) || 0)); [...bar.children].forEach((s, i) => s.style.setProperty('--f', Math.max(0, Math.min(5, v - i * 5)) / 5)); bar.classList.toggle('max', v === mx); };
    const set = (e) => { const r = rect(bar); const v = Math.round(Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)) * mx); if (String(v) !== String(input.value)) { input.value = v; input.dispatchEvent(new Event('input', { bubbles: true })); input.dispatchEvent(new Event('change', { bubbles: true })); draw(); if (v === mx) buzz(10); } };
    bar.addEventListener('pointerdown', (e) => { e.preventDefault(); bar.setPointerCapture(e.pointerId); set(e); bar.onpointermove = set; });
    bar.addEventListener('pointerup', () => (bar.onpointermove = null));
    bar.addEventListener('click', (e) => { e.preventDefault(); e.stopPropagation(); }); // label 안에 있어도 입력칸 초점(폰 키보드) 안 뜨게
    input.addEventListener('input', draw); input.addEventListener('change', draw);
    draw(); setInterval(() => { if (bar.isConnected) draw(); }, 600);
  }

  /* 10 날아들기 */
  function fly(from, to, opt) {
    if (!from || !to) return Promise.resolve(); if (RM) return Promise.resolve();
    const img = from.tagName === 'IMG' ? from : from.querySelector('img'); const src = img ? img.currentSrc || img.src : null;
    const a = rect(img || from), b = rect(to.tagName === 'IMG' ? to : (to.querySelector('img') || to)); if (!a.width || !b.width) return Promise.resolve();
    const f = src ? D.createElement('img') : from.cloneNode(true); if (src) { f.src = src; f.style.objectFit = 'contain'; }
    Object.assign(f.style, { position: 'fixed', zIndex: 9999, left: a.left + 'px', top: a.top + 'px', width: a.width + 'px', height: a.height + 'px', pointerEvents: 'none', transformOrigin: '0 0', margin: 0 });
    D.body.appendChild(f); const dx = b.left - a.left, dy = b.top - a.top, s = b.width / a.width;
    return new Promise((res) => { f.animate([{ transform: 'translate(0,0) scale(1)' }, { transform: `translate(${dx * .5}px,${dy * .5 - 50}px) scale(${(1 + s) / 2 * 1.1})`, offset: .5 }, { transform: `translate(${dx}px,${dy}px) scale(${s})` }], { duration: (opt && opt.ms) || 520, easing: 'cubic-bezier(.4,0,.2,1)' }).onfinish = () => { f.remove(); pop(to); res(); }; });
  }

  /* 11 셔터 */
  D.addEventListener('click', (e) => {
    const b = e.target.closest && e.target.closest('[data-fx-shutter]'); if (!b) return;
    const c = D.querySelector(b.getAttribute('data-fx-shutter')); if (!c) return; const r = rect(c);
    const f = D.createElement('div'); f.className = 'fx-flash'; Object.assign(f.style, { left: r.left + 'px', top: r.top + 'px', width: r.width + 'px', height: r.height + 'px' }); D.body.appendChild(f);
    setTimeout(() => f.remove(), 500); if (!RM) c.animate([{ transform: 'scale(1)' }, { transform: 'scale(.97)' }, { transform: 'scale(1)' }], { duration: 300 }); buzz(15);
  });

  /* 12 정렬 이동 (FLIP) */
  let flipSnap = null;
  function snapFlip() {
    flipSnap = [...D.querySelectorAll('[data-fx-flip]')].map((list) => {
      const items = [...list.children].slice(0, 300); const m = new Map();
      for (const it of items) { const r = rect(it); if (r.bottom < -200 || r.top > innerHeight + 200) continue; m.set(it.getAttribute('data-fx-key') || it.textContent.trim().slice(0, 60), r.top); }
      return [list, m];
    });
  }
  D.addEventListener('click', () => { if (!RM && D.querySelector('[data-fx-flip]')) { snapFlip(); requestAnimationFrame(playFlip); } }, true);
  D.addEventListener('change', () => { if (!RM && D.querySelector('[data-fx-flip]')) requestAnimationFrame(playFlip); }, false);
  D.addEventListener('pointerdown', () => { if (!RM && D.querySelector('[data-fx-flip]')) snapFlip(); }, true);
  function playFlip() {
    if (!flipSnap) return; const snap = flipSnap; flipSnap = null;
    for (const [list, m] of snap) {
      if (!m.size) continue; let k = 0; const items = [...list.children].slice(0, 300);
      const moved = items.filter((it) => { const key = it.getAttribute('data-fx-key') || it.textContent.trim().slice(0, 60); return m.has(key) && Math.abs(m.get(key) - rect(it).top) > 2; });
      if (moved.length > 120 || moved.length < 2) continue;
      for (const it of moved) { const key = it.getAttribute('data-fx-key') || it.textContent.trim().slice(0, 60); const d = m.get(key) - rect(it).top; if (Math.abs(d) > innerHeight * 1.5) continue; it.animate([{ transform: `translateY(${d}px)` }, { transform: 'none' }], { duration: 420, delay: Math.min(k++ * 18, 200), easing: 'cubic-bezier(.16,1,.3,1)' }); }
    }
  }

  /* 20 단계 줄 */
  function steps(box) {
    const secs = [...box.querySelectorAll('[data-fx-step]')]; if (secs.length < 2) return;
    const bar = D.createElement('nav'); bar.className = 'fx-steps'; bar.setAttribute('aria-label', 'steps');
    bar.innerHTML = secs.map((s, i) => `<button type="button" data-i="${i}"><span class="d">${i + 1}</span><span>${s.getAttribute('data-fx-step')}</span></button>`).join('');
    box.insertBefore(bar, box.firstChild); const bs = [...bar.children];
    const done = new Set();
    secs.forEach((s, i) => { const mark = () => { if (!done.has(i)) { done.add(i); bs[i].classList.add('ok'); pop(bs[i].querySelector('.d')); } }; s.addEventListener('click', (e) => { if (e.target.closest('button,input,select,label')) mark(); }); s.addEventListener('input', mark); s.addEventListener('change', mark); });
    bs.forEach((b, i) => b.addEventListener('click', () => { const y = rect(secs[i]).top + scrollY - bar.offsetHeight - 10; scrollTo({ top: y, behavior: RM ? 'auto' : 'smooth' }); }));
    const io = new IntersectionObserver((es) => { es.forEach((e) => { if (e.isIntersecting) { const i = secs.indexOf(e.target); bs.forEach((b, k) => b.classList.toggle('cur', k === i)); } }); }, { rootMargin: '-35% 0px -55% 0px' });
    secs.forEach((s) => io.observe(s));
  }

  /* 21 되돌리기 쪽지 */
  let toastEl = null, toastT = 0;
  function toast(msg, opt) {
    opt = opt || {}; if (!toastEl) { toastEl = D.createElement('div'); toastEl.className = 'fx-toast'; toastEl.setAttribute('role', 'status'); D.body.appendChild(toastEl); }
    clearTimeout(toastT); toastEl.innerHTML = ''; const sp = D.createElement('span'); sp.textContent = msg; toastEl.appendChild(sp);
    const ms = opt.ms || 4000;
    if (opt.undo) { const b = D.createElement('button'); b.type = 'button'; b.textContent = S.undo; b.onclick = () => { clearTimeout(toastT); toastEl.classList.remove('show'); opt.undo(); buzz(10); }; toastEl.appendChild(b); }
    const bar = D.createElement('i'); toastEl.appendChild(bar); bar.animate([{ transform: 'scaleX(1)' }, { transform: 'scaleX(0)' }], { duration: ms, fill: 'forwards' });
    requestAnimationFrame(() => toastEl.classList.add('show'));
    toastT = setTimeout(() => { toastEl.classList.remove('show'); opt.done && opt.done(); }, ms);
  }

  /* 22 최근 */
  const recent = {
    list(key) { try { return JSON.parse(localStorage.getItem('fx-recent-' + key) || '[]'); } catch (e) { return []; } },
    add(key, item, max) { const id = typeof item === 'object' ? item.id : item; let l = recent.list(key).filter((x) => (typeof x === 'object' ? x.id : x) !== id); l.unshift(item); l = l.slice(0, max || 8); try { localStorage.setItem('fx-recent-' + key, JSON.stringify(l)); } catch (e) {} return l; }
  };

  /* 19 빈 장면 */
  function empty(el) {
    if (el._fxe) return; el._fxe = true; const w = D.createElement('span'); w.innerHTML = BALL; const s = w.firstChild; s.classList.add('fx-empty-ball'); el.prepend(s);
    if (el.getAttribute('data-fx-empty') === 'down') { const a = D.createElement('span'); a.className = 'fx-empty-arrow'; a.textContent = '↓'; a.setAttribute('aria-hidden', 'true'); el.appendChild(a); }
  }

  /* 14 CP 반원 */
  function arc(el) {
    if (el._fxarc) return; el._fxarc = true;
    const opts = el.tagName === 'SELECT' ? [...el.options].map((o) => parseFloat(o.value)).filter((v) => !isNaN(v)) : null;
    const lo = opts ? Math.min(...opts) : parseFloat(el.min || '1'), hi = opts ? Math.max(...opts) : parseFloat(el.max || '50');
    const ns = 'http://www.w3.org/2000/svg', svg = D.createElementNS(ns, 'svg'); svg.setAttribute('viewBox', '0 0 240 132'); svg.setAttribute('class', 'fx-arc'); svg.setAttribute('aria-hidden', 'true');
    svg.innerHTML = '<path class="bg" d="M20 120 A100 100 0 0 1 220 120"/><path class="fg" d="M20 120 A100 100 0 0 1 220 120" pathLength="100"/><circle r="10" cx="20" cy="120"/><text x="120" y="112"></text>';
    const anchor = el.getAttribute('data-fx-arc') ? D.querySelector(el.getAttribute('data-fx-arc')) : el; (anchor || el).insertAdjacentElement('beforebegin', svg);
    const fg = svg.querySelector('.fg'), dot = svg.querySelector('circle'), tx = svg.querySelector('text');
    const draw = () => { const v = parseFloat(el.value); if (isNaN(v)) { svg.style.opacity = .35; tx.textContent = '?'; return; } svg.style.opacity = 1; const p = (v - lo) / (hi - lo || 1), a = Math.PI * (1 - p); dot.setAttribute('cx', 120 + 100 * Math.cos(a)); dot.setAttribute('cy', 120 - 100 * Math.sin(a)); fg.style.strokeDasharray = (p * 100) + ' 100'; tx.textContent = S.lv + ' ' + v; };
    const set = (e) => {
      const r = svg.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 240 - 120, y = 120 - (e.clientY - r.top) / r.height * 132; let a = Math.atan2(Math.max(0, y), x); const p = 1 - a / Math.PI;
      let v = lo + p * (hi - lo); if (opts) v = opts.reduce((b, o) => (Math.abs(o - v) < Math.abs(b - v) ? o : b), opts[0]); else { const stp = parseFloat(el.step) || .5; v = Math.round(v / stp) * stp; }
      const sv = opts ? [...el.options].find((o) => parseFloat(o.value) === v).value : String(v);
      if (el.value !== sv) { el.value = sv; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); draw(); }
    };
    svg.addEventListener('pointerdown', (e) => { e.preventDefault(); svg.setPointerCapture(e.pointerId); set(e); svg.onpointermove = set; });
    svg.addEventListener('pointerup', () => (svg.onpointermove = null));
    el.addEventListener('change', draw); el.addEventListener('input', draw); draw(); setInterval(() => svg.isConnected && draw(), 700);
  }

  /* 15 HP 막대 */
  function hp(box) {
    if (box._fxhp) return; box._fxhp = true; const src = () => D.querySelector(box.getAttribute('data-fx-hp'));
    box.classList.add('fx-hp'); box.innerHTML = `<div class="lab"><span>${S.boss} · ${S.base}</span><b></b></div><div class="bar"><i class="lag"></i><i class="now"></i></div><div class="row"><button type="button" class="fx-go">${S.hit}</button><button type="button">${S.heal}</button></div>`;
    let h = 1000; const nb = box.querySelector('.now'), lg = box.querySelector('.lag'), lb = box.querySelector('.lab b');
    const draw = () => { nb.style.transform = `scaleX(${h / 1000})`; lg.style.transform = `scaleX(${h / 1000})`; lb.textContent = Math.round(h).toLocaleString(D.documentElement.lang || undefined) + ' / ' + (1000).toLocaleString(D.documentElement.lang || undefined); };
    const [go, heal] = box.querySelectorAll('.row button');
    go.addEventListener('click', () => {
      const el = src(); const m = el ? parseFloat((el.textContent.match(/[\d.]+/) || ['1'])[0]) : 1; const d = Math.round(100 * (m || 1)); h = Math.max(0, h - d); draw(); buzz(15);
      box.classList.remove('shake'); void box.offsetWidth; box.classList.add('shake');
      if (!RM) { const r = rect(box.querySelector('.bar')), f = D.createElement('span'); f.className = 'fx-float'; f.textContent = d.toLocaleString(D.documentElement.lang || undefined); f.style.fontSize = '26px'; f.style.color = 'var(--fx-gold)'; D.body.appendChild(f); const x = r.left + 30 + Math.random() * Math.max(10, r.width - 60);
        f.animate([{ left: x + 'px', top: r.top + 'px', transform: 'translate(-50%,-50%) scale(.6)', opacity: 0 }, { top: (r.top - 26) + 'px', transform: 'translate(-50%,-50%) scale(1.2)', opacity: 1, offset: .3 }, { top: (r.top - 44) + 'px', transform: 'translate(-50%,-50%) scale(1)', opacity: 0 }], { duration: 800, easing: 'ease-out' }).onfinish = () => f.remove(); }
    });
    heal.addEventListener('click', () => { h = 1000; draw(); }); draw();
  }

  /* 18 포켓스톱 로딩 */
  function stop(el, msg) {
    el.innerHTML = `<div class="fx-stop spin"><svg viewBox="0 0 96 96" aria-hidden="true"><circle class="face" cx="48" cy="48" r="40" stroke-width="4"/><circle cx="48" cy="48" r="14" fill="#fff"/><rect x="10" y="44" width="76" height="8" fill="#fff" opacity=".8"/></svg><p>${msg || S.loading}</p></div>`;
    const w = el.firstChild;
    return { done(text) { w.classList.remove('spin'); w.classList.add('used'); if (text != null) w.querySelector('p').textContent = text; buzz(12); burst(w.querySelector('svg'), 8, 50); } };
  }

  /* 23 결과 링크 */
  const b64 = { enc: (s) => btoa(unescape(encodeURIComponent(s))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''), dec: (s) => decodeURIComponent(escape(atob(s.replace(/-/g, '+').replace(/_/g, '/')))) };
  function stateOf(scope) {
    const o = {};
    scope.querySelectorAll('[data-fx-state]').forEach((el) => {
      if (!el.id) return;
      if (el.matches('input[type=checkbox],input[type=radio]')) o[el.id] = el.checked ? 1 : 0;
      else if (el.matches('input,select,textarea')) o[el.id] = el.value;
      else if (el.hasAttribute('aria-pressed')) { if (pressed(el)) o[el.id] = 'p'; }
    });
    return o;
  }
  function applyState(scope, o) {
    scope.querySelectorAll('[data-fx-state]').forEach((el) => {
      if (!el.id || !(el.id in o)) return; const v = o[el.id];
      if (el.matches('input[type=checkbox],input[type=radio]')) { if (!!v !== el.checked) el.click(); }
      else if (el.matches('input,select,textarea')) { el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); }
      else if (el.hasAttribute('aria-pressed') && v === 'p' && !pressed(el)) el.click();
    });
  }
  D.addEventListener('click', async (e) => {
    const b = e.target.closest && e.target.closest('[data-fx-share]'); if (!b) return;
    const scope = D.querySelector(b.getAttribute('data-fx-share')) || D; const url = location.origin + location.pathname + '#s=' + b64.enc(JSON.stringify(stateOf(scope)));
    try { history.replaceState(null, '', url); } catch (x) {}
    let ok = false; try { await navigator.clipboard.writeText(url); ok = true; } catch (x) {}
    toast(ok ? S.copied : S.shareFail, { ms: 2200 }); burst(b, 8, 36);
  });
  function restoreShare() {
    const m = location.hash.match(/^#s=([\w-]+)/); if (!m) return; let o; try { o = JSON.parse(b64.dec(m[1])); } catch (e) { return; }
    const b = D.querySelector('[data-fx-share]'); const scope = (b && D.querySelector(b.getAttribute('data-fx-share'))) || D;
    applyState(scope, o); setTimeout(() => applyState(scope, o), 250); // 버튼이 다른 칸을 다시 그리는 도구를 위해 한 번 더
  }

  /* 주소로 값 채우기 (AI·블로그가 값이 든 링크를 줄 수 있게) — ?이름=값
     칸에 data-fx-param="이름" (input·select·checkbox). 버튼 묶음은 버튼마다 data-fx-param="이름" data-fx-value="값".
     도구가 직접 처리할 값(포켓몬 이름 등)은 FX.params.이름 으로 읽는다.
     utm_source처럼 모르는 값만 붙어 오면 마지막 값 기억을 그대로 되살린다. */
  const params = {}; try { new URLSearchParams(location.search).forEach((v, k) => (params[k] = v)); } catch (e) {}
  function applyParams() {
    let n = 0;
    D.querySelectorAll('[data-fx-param]').forEach((el) => {
      const k = el.getAttribute('data-fx-param'); if (!(k in params)) return; const v = params[k]; n++;
      if (el.matches('input[type=checkbox]')) { if ((v === '1' || v === 'true') !== el.checked) el.click(); }
      else if (el.matches('input,select,textarea')) { el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); }
      else if (el.hasAttribute('data-fx-value')) { if (el.getAttribute('data-fx-value') === v && !pressed(el)) el.click(); }
    });
    return n;
  }

  /* 마지막 값 기억 — 결과 링크 범위(data-fx-share)의 칸을 이 기기에 저장, 다시 열면 이어서. 끄기: 버튼에 data-fx-noremember */
  const LKEY = 'fx-last:' + location.pathname;
  function shareScope() { const b = D.querySelector('[data-fx-share]'); if (!b || b.hasAttribute('data-fx-noremember')) return null; return D.querySelector(b.getAttribute('data-fx-share')) || D; }
  let remT = 0;
  function remember(e) { if (e && e.isTrusted === false) return; clearTimeout(remT); remT = setTimeout(() => { const sc = shareScope(); if (!sc) return; try { localStorage.setItem(LKEY, JSON.stringify(stateOf(sc))); } catch (x) {} }, 500); }
  ['input', 'change', 'click'].forEach((t) => D.addEventListener(t, remember));
  function restoreLast() { const sc = shareScope(); if (!sc) return; let o; try { o = JSON.parse(localStorage.getItem(LKEY) || 'null'); } catch (e) { return; } if (!o) return; applyState(sc, o); setTimeout(() => applyState(sc, o), 250); }

  /* ---------- 시작 ---------- */
  function init(root) {
    root = root || D;
    root.querySelectorAll('[data-fx-roll]').forEach((el) => { if (!el._fxr) { el._fxr = 1; rollEl(el); } });
    root.querySelectorAll('input[data-fx-iv]').forEach(ivBar);
    root.querySelectorAll('[data-fx-steps]').forEach((b) => { if (!b._fxs) { b._fxs = 1; steps(b); } });
    root.querySelectorAll('[data-fx-empty]').forEach(empty);
    root.querySelectorAll('[data-fx-arc]').forEach(arc);
    root.querySelectorAll('[data-fx-hp]').forEach(hp);
    seedSel();
  }
  // 나중에 그려지는 칸(빈 목록·개체값 줄)도 잡는다
  new MutationObserver((ms) => { for (const m of ms) for (const n of m.addedNodes) if (n.nodeType === 1 && (n.matches('[data-fx-empty],input[data-fx-iv],[data-fx-roll]') || n.querySelector('[data-fx-empty],input[data-fx-iv],[data-fx-roll]'))) { init(n.parentElement || D); return; } })
    .observe(D.documentElement, { subtree: true, childList: true });

  window.FX = { params, buzz, burst, stars, pop, ring, fly, toast, recent, stop, tip, init, ver: '2026-11-27' };
  const go = () => { init(); if (/^#s=/.test(location.hash)) restoreShare(); else if (applyParams() || Object.keys(params).some((k) => !/^(utm_|fbclid|gclid|ref$|source$)/.test(k))) setTimeout(applyParams, 250); else restoreLast(); };
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', go); else go();
})();
