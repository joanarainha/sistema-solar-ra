/* Componentes A-Frame próprios */

// Rotação contínua no eixo Y (pode ser pausada com o atributo "paused")
AFRAME.registerComponent('spin', {
  schema: { speed: { default: 20 }, paused: { default: false } },  // graus por segundo
  tick(t, dt) {
    if (this.data.paused || !dt) return;
    this.el.object3D.rotation.y += THREE.MathUtils.degToRad(this.data.speed) * (dt / 1000);
  }
});

// Animação de "aparecer" (escala de 0 até ao tamanho final) quando o cartão é encontrado
AFRAME.registerComponent('pop-in', {
  init() { this.t = 1; },
  start() {
    const s = this.el.getAttribute('scale');  // escala atual (normal ou de comparação)
    this.final = new THREE.Vector3(s.x, s.y, s.z);
    this.t = 0;
    this.el.object3D.scale.set(0.001, 0.001, 0.001);
  },
  tick(_, dt) {
    if (this.t >= 1 || !dt) return;
    this.t = Math.min(1, this.t + dt / 600);
    // easeOutBack: passa um pouco do tamanho e volta (efeito elástico)
    const c = 1.7, x = this.t - 1;
    const k = 1 + (c + 1) * x * x * x + c * x * x;
    this.el.object3D.scale.copy(this.final).multiplyScalar(Math.max(0.001, k));
  }
});

// Liga cada alvo do MindAR à interface (app.js)
AFRAME.registerComponent('planet-target', {
  schema: { id: { type: 'string' } },
  init() {
    this.el.addEventListener('targetFound', () => {
      this.el.querySelector('[pop-in]').components['pop-in'].start();
      window.App && window.App.onFound(this.data.id, this.el);
    });
    this.el.addEventListener('targetLost', () => {
      window.App && window.App.onLost(this.data.id);
    });
  }
});
