/* Conteúdos de cada planeta (texto + valores usados nas interações) */
window.PLANETS = {
  terra: {
    nome: 'Terra',
    numero: '03',
    gravidade: 1,          // em relação à Terra
    raio: 1,               // em raios terrestres
    compararCom: 'marte',  // na Terra comparamos com Marte
    cor: '#4da6ff',
    textura: 'assets/textures/terra.png',
    som: 'a-terra',
    factos: [
      ['Diâmetro', '12 742 km'],
      ['Distância ao Sol', '150 milhões km'],
      ['Duração do dia', '24 h'],
      ['Duração do ano', '365 dias'],
      ['Temperatura média', '15 °C'],
      ['Luas', '1']
    ],
    curiosidade: 'É o único planeta conhecido com água líquida à superfície e com vida. Cerca de 71% da superfície é oceano.'
  },
  marte: {
    nome: 'Marte',
    numero: '04',
    gravidade: 0.38,
    raio: 0.53,
    compararCom: 'terra',
    cor: '#ff7340',
    textura: 'assets/textures/marte.png',
    som: 'a-marte',
    factos: [
      ['Diâmetro', '6 779 km'],
      ['Distância ao Sol', '228 milhões km'],
      ['Duração do dia', '24 h 37 min'],
      ['Duração do ano', '687 dias'],
      ['Temperatura média', '−63 °C'],
      ['Luas', '2 (Fobos e Deimos)']
    ],
    curiosidade: 'É vermelho por causa do óxido de ferro (ferrugem) no solo. Tem o maior vulcão do Sistema Solar, o Monte Olimpo, com cerca de 22 km de altura.'
  },
  saturno: {
    nome: 'Saturno',
    numero: '06',
    gravidade: 1.07,
    raio: 9.45,
    compararCom: 'terra',
    cor: '#ffd173',
    textura: 'assets/textures/saturno.png',
    som: 'a-saturno',
    factos: [
      ['Diâmetro', '116 460 km'],
      ['Distância ao Sol', '1,4 mil milhões km'],
      ['Duração do dia', '10 h 33 min'],
      ['Duração do ano', '29 anos'],
      ['Temperatura média', '−140 °C'],
      ['Luas', '146 conhecidas']
    ],
    curiosidade: 'É tão pouco denso que, se existisse uma banheira gigante, flutuaria na água. Os anéis são feitos de gelo e rocha.'
  }
};
