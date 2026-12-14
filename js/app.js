/* Lógica da interface: ecrã inicial, painel de botões e interações */
(function () {
  const $ = (s) => document.querySelector(s);
  const scene = $('a-scene');

  const ui = {
    intro: $('#intro'),
    hint: $('#scan-hint'),
    hud: $('#hud'),
    hudNum: $('#hud-num'),
    hudTitle: $('#hud-title'),
    info: $('#panel-info'),
    weight: $('#panel-weight'),
    kg: $('#kg'),
    weightOut: $('#weight-out'),
    weightNote: $('#weight-note')
  };

  const state = {
    current: null,      // id do planeta visível (terra, marte, saturno)
    targetEl: null,     // entidade do alvo atual
    rotating: true,
    playing: false,
    comparing: false
  };

  const show = (el) => el.classList.remove('hidden');
  const hide = (el) => el.classList.add('hidden');
  const btn = (action) => ui.hud.querySelector(`[data-action="${action}"]`);

  /* ---------- 1. Começar (o toque do utilizador desbloqueia câmara e som) ---------- */
  const hintText = ui.hint.querySelector('p');

  function showError(msg) {
    show(ui.intro);
    hide(ui.hint);
    let box = document.getElementById('start-error');
    if (!box) {
      box = document.createElement('p');
      box.id = 'start-error';
      box.style.cssText = 'margin-top:16px;padding:12px 14px;border-radius:12px;background:rgba(255,80,80,.18);color:#ffd6d6;line-height:1.45;font-size:14px';
      $('#btn-start').after(box);
    }
    box.innerHTML = msg;
  }

  // Avisos do MindAR: câmara pronta ou erro
  scene.addEventListener('arReady', () => { hintText.textContent = 'Aponta para um cartão'; });
  scene.addEventListener('arError', () => {
    showError('<strong>A câmara não abriu.</strong><br>' +
      '• Abre o link no <b>Safari</b> (não dentro do WhatsApp/Instagram).<br>' +
      '• No Safari, toca em <b>aA</b> (barra do endereço) → <b>Definições do site</b> → <b>Câmara: Permitir</b>.<br>' +
      '• Fecha o separador, abre de novo e carrega em Começar.');
  });

  $('#btn-start').addEventListener('click', async () => {
    // Sem acesso à câmara neste browser (ex.: browser dentro de outra app) ou sem https
    if (!window.isSecureContext || !navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      showError('<strong>Este browser não deixa usar a câmara.</strong><br>' +
        'Copia o link e abre-o diretamente no <b>Safari</b> (ou no Chrome), com <b>https://</b> no início.');
      return;
    }
    hide(ui.intro);
    show(ui.hint);
    hintText.textContent = 'A carregar…';
    try {
      // espera que a cena (modelos 3D) acabe de carregar antes de ligar a câmara
      if (!scene.hasLoaded) await new Promise((r) => scene.addEventListener('loaded', r, { once: true }));
      hintText.textContent = 'A abrir a câmara…';
      scene.systems['mindar-image-system'].start();
    } catch (e) {
      console.error(e);
      showError('<strong>Ocorreu um erro ao iniciar.</strong><br>Recarrega a página e tenta outra vez.<br><small>' + (e && e.message) + '</small>');
    }
  });

  /* ---------- 2. Cartão encontrado / perdido ---------- */
  function onFound(id, el) {
    const p = PLANETS[id];
    state.current = id;
    state.targetEl = el;
    ui.hudNum.textContent = p.numero;
    ui.hudTitle.textContent = p.nome;
    ui.hud.style.setProperty('--accent', p.cor);
    ui.info.style.setProperty('--accent', p.cor);
    ui.weight.style.setProperty('--accent', p.cor);
    applyRotation();
    applyCompare();
    hide(ui.hint);
    show(ui.hud);
  }

  function onLost(id) {
    if (state.current !== id) return;
    stopSound();
    hide(ui.hud);
    hide(ui.info);
    hide(ui.weight);
    show(ui.hint);
    state.current = null;
  }

  /* ---------- 3. Interações ---------- */

  // a) Rodar / parar rotação (controlo de animação)
  function applyRotation() {
    if (!state.targetEl) return;
    state.targetEl.querySelectorAll('[spin]').forEach((e) => e.setAttribute('spin', 'paused', !state.rotating));
    btn('rotate').innerHTML = state.rotating ? '<span>⏸</span>Parar' : '<span>▶️</span>Rodar';
    btn('rotate').classList.toggle('is-on', !state.rotating);
  }

  // b) Ficha informativa (texto + imagem)
  function openInfo() {
    const p = PLANETS[state.current];
    $('#info-title').textContent = p.nome;
    $('#info-img').src = p.textura;
    $('#info-facts').innerHTML = p.factos.map(([k, v]) => `<li><span>${k}</span><strong>${v}</strong></li>`).join('');
    $('#info-curio').textContent = '💡 ' + p.curiosidade;
    hide(ui.weight);
    show(ui.info);
  }

  // c) Som do planeta (áudio)
  function currentAudio() {
    return state.current ? document.getElementById(PLANETS[state.current].som) : null;
  }
  function stopSound() {
    document.querySelectorAll('audio.planet-sound').forEach((a) => { a.pause(); });
    state.playing = false;
    btn('sound').innerHTML = '<span>🔊</span>Som';
    btn('sound').classList.remove('is-on');
  }
  function toggleSound() {
    const a = currentAudio();
    if (!a) return;
    if (state.playing) return stopSound();
    stopSound();
    a.currentTime = 0;
    a.play().catch(console.error);
    state.playing = true;
    btn('sound').innerHTML = '<span>🔇</span>Parar';
    btn('sound').classList.add('is-on');
  }

  // d) Calculadora "Quanto pesavas lá?"
  function updateWeight() {
    const p = PLANETS[state.current];
    if (!p) return;
    const kg = parseFloat(ui.kg.value);
    if (!kg || kg <= 0) { ui.weightOut.textContent = '—'; return; }
    const res = kg * p.gravidade;
    ui.weightOut.textContent = `${res.toFixed(1).replace('.', ',')} kg`;
    ui.weightNote.textContent = p.gravidade === 1
      ? 'Na Terra pesas exatamente isto! Experimenta noutro cartão.'
      : `A gravidade em ${p.nome} é ${String(p.gravidade).replace('.', ',')}× a da Terra.`;
  }
  function openWeight() {
    hide(ui.info);
    show(ui.weight);
    updateWeight();
  }
  ui.kg.addEventListener('input', updateWeight);

  // e) Comparar tamanho: põe outro planeta ao lado, os dois à escala real entre si
  function applyCompare() {
    if (!state.targetEl) return;
    const id = state.current;
    const p = PLANETS[id];
    const other = PLANETS[p.compararCom];
    const holder = state.targetEl.querySelector('.planet-holder');
    const box = state.targetEl.querySelector('.compare');

    // guarda tamanho/posição originais (só na 1.ª vez)
    if (!holder.dataset.orig) {
      const s = holder.getAttribute('scale'), pos = holder.getAttribute('position');
      holder.dataset.orig = JSON.stringify({ s: s.x, x: pos.x, y: pos.y, z: pos.z });
    }
    const o = JSON.parse(holder.dataset.orig);

    if (state.comparing) {
      const R = 0.2;                                   // raio do maior dos dois
      const max = Math.max(p.raio, other.raio);
      const rMain = R * p.raio / max;
      const rOther = Math.max(R * other.raio / max, 0.012);
      const xMain = id === 'saturno' ? -0.12 : -0.2;
      const xOther = id === 'saturno' ? 0.42 : 0.28;
      holder.setAttribute('scale', `${rMain} ${rMain} ${rMain}`);
      holder.setAttribute('position', `${xMain} ${o.y} ${o.z}`);

      if (!box.dataset.built) {
        const m = document.createElement('a-entity');
        m.setAttribute('gltf-model', '#m-' + p.compararCom);
        m.setAttribute('scale', `${rOther} ${rOther} ${rOther}`);
        m.setAttribute('spin', 'speed: 20');
        const label = document.createElement('a-text');
        label.setAttribute('value', other.nome + (id === 'saturno' ? '\n(cabe ~9x no diametro)' : ''));
        label.setAttribute('align', 'center');
        label.setAttribute('color', '#ffffff');
        label.setAttribute('width', '0.9');
        label.setAttribute('position', `0 ${-rOther - 0.07} 0`);
        box.appendChild(m);
        box.appendChild(label);
        box.dataset.built = '1';
      }
      box.setAttribute('position', `${xOther} ${o.y} ${o.z}`);
    } else {
      holder.setAttribute('scale', `${o.s} ${o.s} ${o.s}`);
      holder.setAttribute('position', `${o.x} ${o.y} ${o.z}`);
    }
    box.setAttribute('visible', state.comparing);
    btn('compare').classList.toggle('is-on', state.comparing);
  }

  ui.hud.addEventListener('click', (e) => {
    const b = e.target.closest('[data-action]');
    if (!b || !state.current) return;
    switch (b.dataset.action) {
      case 'rotate': state.rotating = !state.rotating; applyRotation(); break;
      case 'info': openInfo(); break;
      case 'sound': toggleSound(); break;
      case 'weight': openWeight(); break;
      case 'compare': state.comparing = !state.comparing; applyCompare(); break;
    }
  });

  document.querySelectorAll('[data-close]').forEach((b) =>
    b.addEventListener('click', () => hide(b.closest('.panel'))));

  window.App = { onFound, onLost };
})();
