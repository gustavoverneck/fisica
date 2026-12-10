/* =====================================================================
   superior.js — catálogo de derivações do ensino superior

   Organização: ÁREA → CAPÍTULO → DERIVAÇÃO.
   Cada derivação mostra, passo a passo e sem pular etapas, como se chega
   a uma equação da física a partir de leis e hipóteses mais básicas.

   Cada área tem cor própria (cor) e a cor do texto sobre ela (tinta).

   Campos de cada derivação  d(id, titulo, resultado, nivel, pre, extra):
     id         identificador único (vira o nome do arquivo)
     titulo     nome da equação ou do resultado
     resultado  a equação final, em LaTeX (aparece no cartão)
     nivel      1 = início da graduação (Física I a IV)
                2 = intermediário (Mecânica, Eletromagnetismo, Termo-Estatística)
                3 = avançado (Mecânica analítica, Quântica, Relatividade geral)
     pre        lista de ids que convém ler antes (pré-requisitos)
     extra      { pagina: "superior/<area>/<id>.html"  -> publicado
                  em: "aulas/<serie>/<aula>.html"       -> ponte com o ensino médio }

   Derivação sem "pagina" aparece como "em breve".
   Ordem dentro de cada capítulo: cada derivação se apoia nas anteriores.
   ===================================================================== */
(function(){
const R = String.raw;
const d = (id, titulo, resultado, nivel, pre, extra) => Object.assign({id, titulo, resultado, nivel, pre: pre || []}, extra || {});
const P = (area, id) => ({pagina: `superior/${area}/${id}.html`});
const EM = aula => ({em: `aulas/${aula}.html`});

window.SUPERIOR = [

{ id: "matematica", titulo: "Matemática para a física", cor: "#ffcc00", tinta: "#111",
  descricao: "As ferramentas usadas em todas as outras áreas: vetores, cálculo, equações diferenciais e cálculo vetorial.",
  capitulos: [
  { titulo: "Vetores e análise dimensional", itens: [
    d("produto-escalar", "Produto escalar em componentes", R`\vec A\cdot\vec B = AB\cos\theta \qquad \vec A\cdot\vec B = A_xB_x + A_yB_y + A_zB_z`, 1, [], P("matematica", "produto-escalar")),
    d("produto-vetorial", "Produto vetorial em componentes", R`\vec A\times\vec B = \begin{vmatrix}\hat\imath&\hat\jmath&\hat k\\A_x&A_y&A_z\\B_x&B_y&B_z\end{vmatrix}`, 1, ["produto-escalar"], P("matematica", "produto-vetorial")),
    d("analise-dimensional", "Análise dimensional: pêndulo e onda na corda", R`T = C\sqrt{L/g} \qquad v = C\sqrt{F/\mu}`, 1, [], P("matematica", "analise-dimensional")),
  ]},
  { titulo: "Cálculo", itens: [
    d("derivada-taxa", "Derivada como taxa de variação instantânea", R`f'(x) = \lim_{\Delta x\to 0}\frac{f(x+\Delta x)-f(x)}{\Delta x}`, 1),
    d("regras-derivacao", "Regras de derivação (potência, produto, cadeia)", R`\frac{d}{dx}f(g(x)) = f'(g(x))\,g'(x)`, 1, ["derivada-taxa"]),
    d("integral-acumulo", "Integral como acúmulo e teorema fundamental", R`\int_a^b f'(x)\,dx = f(b)-f(a)`, 1, ["derivada-taxa"]),
    d("serie-taylor", "Série de Taylor e aproximações pequenas", R`f(x)\approx f(a)+f'(a)(x-a)+\tfrac{1}{2}f''(a)(x-a)^2`, 1, ["regras-derivacao"]),
    d("euler", "Fórmula de Euler", R`e^{i\theta} = \cos\theta + i\,\text{sen}\,\theta`, 1, ["serie-taylor"]),
  ]},
  { titulo: "Equações diferenciais", itens: [
    d("edo-primeira-ordem", "EDO de 1ª ordem: decaimento exponencial", R`\frac{dN}{dt} = -\lambda N \;\Rightarrow\; N = N_0e^{-\lambda t}`, 1, ["integral-acumulo"]),
    d("edo-oscilador", "EDO do oscilador harmônico", R`\ddot x + \omega^2x = 0 \;\Rightarrow\; x = A\cos(\omega t+\varphi)`, 1, ["regras-derivacao", "euler"]),
    d("edo-amortecido", "Oscilador amortecido e forçado", R`\ddot x + 2\gamma\dot x + \omega_0^2x = \tfrac{F_0}{m}\cos\omega t`, 2, ["edo-oscilador"]),
  ]},
  { titulo: "Cálculo vetorial", itens: [
    d("gradiente", "Gradiente e derivada direcional", R`dV = \nabla V\cdot d\vec r`, 2, ["produto-escalar", "regras-derivacao"]),
    d("divergencia-gauss", "Divergência e teorema de Gauss", R`\oint_S \vec F\cdot d\vec A = \int_V \nabla\cdot\vec F\,dV`, 2, ["gradiente"]),
    d("rotacional-stokes", "Rotacional e teorema de Stokes", R`\oint_C \vec F\cdot d\vec\ell = \int_S (\nabla\times\vec F)\cdot d\vec A`, 2, ["divergencia-gauss", "produto-vetorial"]),
    d("laplaciano", "Laplaciano em coordenadas esféricas", R`\nabla^2 f = \frac{1}{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial f}{\partial r}\right)+\dots`, 2, ["divergencia-gauss"]),
  ]},
]},

{ id: "mecanica", titulo: "Mecânica clássica", cor: "#ff4f3a", tinta: "#fff",
  descricao: "Do movimento com aceleração constante às formulações de Lagrange e Hamilton.",
  capitulos: [
  { titulo: "Cinemática", itens: [
    d("equacoes-muv", "Equações do MUV por integração", R`v = v_0 + at \qquad x = x_0 + v_0t + \tfrac{1}{2}at^2`, 1, ["integral-acumulo"], {...P("mecanica", "equacoes-muv"), ...EM("1-serie/aceleracao-muv")}),
    d("torricelli", "Equação de Torricelli", R`v^2 = v_0^2 + 2a\,\Delta x`, 1, ["equacoes-muv", "regras-derivacao"], {...P("mecanica", "torricelli"), ...EM("1-serie/aceleracao-muv")}),
    d("trajetoria-parabolica", "Trajetória e alcance do projétil", R`y = x\tan\theta - \frac{g\,x^2}{2v_0^2\cos^2\theta} \qquad A = \frac{v_0^2\,\text{sen}\,2\theta}{g}`, 1, ["equacoes-muv"], EM("1-serie/lancamentos")),
    d("aceleracao-centripeta", "Aceleração centrípeta", R`a_c = \frac{v^2}{r} = \omega^2 r`, 1, ["regras-derivacao"], EM("2-serie/movimento-circular")),
    d("coordenadas-polares", "Velocidade e aceleração em coordenadas polares", R`\vec a = (\ddot r - r\dot\theta^2)\,\hat r + (r\ddot\theta + 2\dot r\dot\theta)\,\hat\theta`, 2, ["aceleracao-centripeta"]),
  ]},
  { titulo: "Dinâmica", itens: [
    d("segunda-lei-momento", "Segunda lei na forma de momento", R`\vec F = \frac{d\vec p}{dt}`, 1, ["regras-derivacao"], EM("1-serie/forca-leis-newton-parte-1")),
    d("plano-inclinado", "Plano inclinado com atrito", R`a = g(\text{sen}\,\theta - \mu\cos\theta)`, 1, ["segunda-lei-momento"], EM("1-serie/forca-atrito")),
    d("atwood", "Máquina de Atwood", R`a = \frac{(m_2-m_1)\,g}{m_1+m_2} \qquad T = \frac{2m_1m_2\,g}{m_1+m_2}`, 1, ["segunda-lei-momento"], EM("1-serie/aplicacoes-newton")),
    d("velocidade-terminal", "Queda com resistência do ar e velocidade terminal", R`v(t) = v_T\left(1 - e^{-t/\tau}\right) \qquad v_T = \frac{mg}{b}`, 1, ["edo-primeira-ordem"], EM("1-serie/queda-livre")),
    d("foguete", "Equação do foguete (Tsiolkovsky)", R`\Delta v = u\,\ln\frac{m_0}{m_f}`, 2, ["segunda-lei-momento", "integral-acumulo"]),
  ]},
  { titulo: "Trabalho e energia", itens: [
    d("teorema-trabalho-energia", "Teorema trabalho–energia cinética", R`W = \int \vec F\cdot d\vec r = \tfrac{1}{2}mv_f^2 - \tfrac{1}{2}mv_i^2`, 1, ["integral-acumulo", "produto-escalar"], EM("1-serie/energia-cinetica-potencial")),
    d("energia-potencial-forca", "Energia potencial e força conservativa", R`\vec F = -\nabla U`, 1, ["teorema-trabalho-energia", "gradiente"]),
    d("energia-elastica", "Energia potencial elástica", R`U = \tfrac{1}{2}kx^2`, 1, ["teorema-trabalho-energia"], EM("1-serie/energia-cinetica-potencial")),
    d("conservacao-energia", "Conservação da energia mecânica", R`E = K + U = \text{constante}`, 1, ["energia-potencial-forca"], EM("1-serie/conservacao-energia")),
    d("potencia-forca", "Potência de uma força", R`P = \vec F\cdot\vec v`, 1, ["teorema-trabalho-energia"], EM("1-serie/potencia-rendimento")),
  ]},
  { titulo: "Momento linear e colisões", itens: [
    d("teorema-impulso", "Teorema do impulso", R`\vec J = \int \vec F\,dt = \Delta\vec p`, 1, ["segunda-lei-momento"], EM("1-serie/impulso-colisoes-parte-1")),
    d("centro-de-massa", "Centro de massa e sua equação de movimento", R`M\vec a_{cm} = \vec F_{ext}`, 1, ["segunda-lei-momento"]),
    d("colisao-elastica-1d", "Colisão elástica unidimensional", R`v_1' = \frac{m_1-m_2}{m_1+m_2}v_1 \qquad v_2' = \frac{2m_1}{m_1+m_2}v_1`, 1, ["teorema-impulso", "conservacao-energia"], EM("1-serie/impulso-colisoes-parte-2")),
    d("colisao-inelastica", "Perda de energia na colisão perfeitamente inelástica", R`\frac{\Delta K}{K} = -\frac{m_2}{m_1+m_2}`, 1, ["teorema-impulso"], EM("1-serie/impulso-colisoes-parte-2")),
  ]},
  { titulo: "Rotação e corpo rígido", itens: [
    d("momento-inercia", "Momentos de inércia (barra, disco, esfera)", R`I = \int r^2\,dm \qquad I_{esfera} = \tfrac{2}{5}MR^2`, 1, ["integral-acumulo"]),
    d("eixos-paralelos", "Teorema dos eixos paralelos", R`I = I_{cm} + Md^2`, 1, ["momento-inercia", "centro-de-massa"]),
    d("torque-momento-angular", "Torque e momento angular", R`\vec\tau = \frac{d\vec L}{dt} \qquad \vec L = \vec r\times\vec p`, 1, ["produto-vetorial", "segunda-lei-momento"]),
    d("rolamento", "Rolamento sem deslizar num plano inclinado", R`a = \frac{g\,\text{sen}\,\theta}{1 + I/(MR^2)}`, 1, ["momento-inercia", "torque-momento-angular"]),
    d("giroscopio", "Precessão do giroscópio", R`\Omega = \frac{Mgr}{I\omega}`, 2, ["torque-momento-angular"]),
  ]},
  { titulo: "Gravitação", itens: [
    d("campo-casca-esferica", "Campo de uma casca esférica (teorema das cascas)", R`g = \frac{GM}{r^2}\ (r>R) \qquad g = 0\ (r<R)`, 2, ["integral-acumulo"], EM("2-serie/gravitacao-universal")),
    d("energia-potencial-gravitacional", "Energia potencial gravitacional", R`U = -\frac{GMm}{r}`, 1, ["energia-potencial-forca"], EM("2-serie/satelites")),
    d("velocidade-escape", "Velocidade de escape e velocidade orbital", R`v_{esc} = \sqrt{\frac{2GM}{R}} \qquad v_{orb} = \sqrt{\frac{GM}{r}}`, 1, ["energia-potencial-gravitacional", "aceleracao-centripeta"], EM("2-serie/satelites")),
    d("terceira-lei-kepler", "Terceira lei de Kepler (órbita circular)", R`T^2 = \frac{4\pi^2}{GM}\,r^3`, 1, ["aceleracao-centripeta"], EM("2-serie/leis-kepler")),
    d("segunda-lei-kepler", "Lei das áreas como conservação do momento angular", R`\frac{dA}{dt} = \frac{L}{2m}`, 1, ["torque-momento-angular"], EM("2-serie/leis-kepler")),
    d("orbitas-conicas", "Órbitas são cônicas (problema de Kepler)", R`r(\theta) = \frac{p}{1 + e\cos\theta}`, 2, ["coordenadas-polares", "segunda-lei-kepler"]),
    d("forca-mare", "Força de maré", R`\Delta g \approx \frac{2GM\,\Delta r}{r^3}`, 2, ["serie-taylor"], EM("2-serie/sistema-solar-mares")),
  ]},
  { titulo: "Oscilações", itens: [
    d("massa-mola", "Sistema massa–mola", R`\omega = \sqrt{k/m} \qquad T = 2\pi\sqrt{m/k}`, 1, ["edo-oscilador"]),
    d("pendulo-simples", "Pêndulo simples (pequenas oscilações)", R`T = 2\pi\sqrt{\frac{L}{g}}`, 1, ["edo-oscilador", "serie-taylor", "segunda-lei-momento"], P("mecanica", "pendulo-simples")),
    d("pendulo-fisico", "Pêndulo físico", R`T = 2\pi\sqrt{\frac{I}{Mgd}}`, 1, ["pendulo-simples", "eixos-paralelos"]),
    d("ressonancia", "Ressonância no oscilador forçado", R`A(\omega) = \frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2 + 4\gamma^2\omega^2}}`, 2, ["edo-amortecido"]),
  ]},
  { titulo: "Mecânica analítica", itens: [
    d("euler-lagrange", "Equações de Euler–Lagrange (princípio da mínima ação)", R`\frac{d}{dt}\frac{\partial L}{\partial\dot q} - \frac{\partial L}{\partial q} = 0`, 3, ["conservacao-energia", "regras-derivacao"]),
    d("hamilton", "Equações de Hamilton", R`\dot q = \frac{\partial H}{\partial p} \qquad \dot p = -\frac{\partial H}{\partial q}`, 3, ["euler-lagrange"]),
    d("noether", "Teorema de Noether: simetrias e conservação", R`\frac{\partial L}{\partial q} = 0 \;\Rightarrow\; p = \frac{\partial L}{\partial\dot q} = \text{const.}`, 3, ["euler-lagrange"]),
    d("forcas-inerciais", "Forças em referenciais girantes (Coriolis e centrífuga)", R`m\vec a' = \vec F - 2m\,\vec\omega\times\vec v' - m\,\vec\omega\times(\vec\omega\times\vec r)`, 2, ["produto-vetorial", "coordenadas-polares"]),
  ]},
]},

{ id: "ondas-fluidos", titulo: "Fluidos e ondas", cor: "#00a3b4", tinta: "#fff",
  descricao: "Pressão, escoamento, a equação de onda e o som.",
  capitulos: [
  { titulo: "Fluidos", itens: [
    d("lei-stevin", "Pressão hidrostática (Stevin)", R`p = p_0 + \rho g h`, 1, ["integral-acumulo"]),
    d("empuxo", "Princípio de Arquimedes", R`E = \rho_{fluido}\,V_{sub}\,g`, 1, ["lei-stevin"]),
    d("continuidade", "Equação da continuidade", R`A_1v_1 = A_2v_2`, 1),
    d("bernoulli", "Equação de Bernoulli", R`p + \tfrac{1}{2}\rho v^2 + \rho g h = \text{constante}`, 1, ["continuidade", "teorema-trabalho-energia"]),
    d("torricelli-escoamento", "Velocidade de escoamento por um orifício", R`v = \sqrt{2gh}`, 1, ["bernoulli"]),
    d("poiseuille", "Lei de Poiseuille", R`Q = \frac{\pi R^4\,\Delta p}{8\eta L}`, 2, ["integral-acumulo"]),
  ]},
  { titulo: "Ondas mecânicas", itens: [
    d("equacao-onda", "Equação de onda na corda", R`\frac{\partial^2y}{\partial t^2} = v^2\frac{\partial^2 y}{\partial x^2} \qquad v = \sqrt{T/\mu}`, 2, ["segunda-lei-momento", "serie-taylor"], EM("2-serie/elementos-ondas")),
    d("onda-harmonica", "Onda harmônica e relação fundamental", R`y = A\,\text{sen}(kx - \omega t) \qquad v = \lambda f`, 1, ["equacao-onda"], EM("2-serie/elementos-ondas")),
    d("potencia-onda", "Energia e potência transportadas por uma onda", R`P = \tfrac{1}{2}\mu\,\omega^2A^2v`, 2, ["onda-harmonica"]),
    d("ondas-estacionarias", "Ondas estacionárias e harmônicos", R`f_n = \frac{n\,v}{2L}`, 1, ["onda-harmonica"], EM("3-serie/ondas-sonoras")),
    d("batimento", "Batimentos", R`f_{bat} = |f_1 - f_2|`, 1, ["onda-harmonica"]),
  ]},
  { titulo: "Som", itens: [
    d("velocidade-som-gas", "Velocidade do som num gás", R`v = \sqrt{\frac{\gamma R T}{M}}`, 2, ["equacao-onda", "adiabatica"], EM("3-serie/ondas-sonoras")),
    d("nivel-sonoro", "Intensidade e nível sonoro em decibéis", R`I = \frac{P}{4\pi r^2} \qquad \beta = 10\log\frac{I}{I_0}`, 1, [], EM("3-serie/ondas-sonoras")),
    d("doppler", "Efeito Doppler", R`f' = f\,\frac{v \pm v_o}{v \mp v_f}`, 1, ["onda-harmonica"], EM("3-serie/fenomenos-sonoros-doppler")),
  ]},
]},

{ id: "termodinamica", titulo: "Termodinâmica e física estatística", cor: "#ff8a1f", tinta: "#111",
  descricao: "Do gás ideal às distribuições de Boltzmann e à radiação de corpo negro.",
  capitulos: [
  { titulo: "Teoria cinética", itens: [
    d("pressao-cinetica", "Pressão de um gás pela teoria cinética", R`pV = \tfrac{1}{3}Nm\overline{v^2}`, 1, ["teorema-impulso"], EM("2-serie/estudo-gases")),
    d("temperatura-energia", "Temperatura e energia cinética média", R`\tfrac{1}{2}m\overline{v^2} = \tfrac{3}{2}k_BT`, 1, ["pressao-cinetica"], EM("2-serie/estudo-gases")),
    d("equiparticao", "Teorema da equipartição e calores específicos", R`C_V = \tfrac{f}{2}R \qquad C_p - C_V = R`, 2, ["temperatura-energia", "primeira-lei"]),
  ]},
  { titulo: "Leis da termodinâmica", itens: [
    d("dilatacao-volumetrica", "Por que o coeficiente volumétrico é 3α", R`\gamma \approx 3\alpha`, 1, ["serie-taylor"], EM("2-serie/dilatacao-termica")),
    d("primeira-lei", "Primeira lei e trabalho de um gás", R`dU = \delta Q - p\,dV \qquad W = \int p\,dV`, 1, ["integral-acumulo"], EM("2-serie/termodinamica")),
    d("isotermica", "Trabalho na expansão isotérmica", R`W = nRT\ln\frac{V_f}{V_i}`, 1, ["primeira-lei"]),
    d("adiabatica", "Transformação adiabática", R`pV^\gamma = \text{constante}`, 2, ["primeira-lei", "equiparticao"]),
    d("carnot", "Rendimento da máquina de Carnot", R`\eta = 1 - \frac{T_f}{T_q}`, 1, ["isotermica", "adiabatica"], EM("2-serie/termodinamica")),
    d("entropia", "Entropia como função de estado", R`\Delta S = \int \frac{\delta Q_{rev}}{T}`, 2, ["carnot"]),
    d("conducao-fourier", "Lei de Fourier e condução numa parede", R`P = -kA\frac{dT}{dx} = \frac{kA\,\Delta T}{L}`, 1, ["integral-acumulo"], EM("2-serie/propagacao-calor")),
    d("lei-resfriamento", "Lei do resfriamento de Newton", R`T(t) = T_a + (T_0 - T_a)\,e^{-t/\tau}`, 1, ["edo-primeira-ordem"]),
  ]},
  { titulo: "Física estatística", itens: [
    d("boltzmann", "Fator de Boltzmann", R`P(E) \propto e^{-E/k_BT}`, 2, ["entropia"]),
    d("atmosfera-isotermica", "Atmosfera isotérmica (fórmula barométrica)", R`p(h) = p_0\,e^{-Mgh/RT}`, 2, ["lei-stevin", "edo-primeira-ordem"]),
    d("maxwell-boltzmann", "Distribuição de velocidades de Maxwell–Boltzmann", R`f(v) = 4\pi\left(\frac{m}{2\pi k_BT}\right)^{3/2}v^2e^{-mv^2/2k_BT}`, 2, ["boltzmann"]),
    d("entropia-boltzmann", "Entropia de Boltzmann", R`S = k_B\ln\Omega`, 2, ["entropia"]),
    d("stefan-boltzmann", "Lei de Stefan–Boltzmann", R`\frac{P}{A} = \sigma T^4`, 3, ["planck"]),
    d("wien", "Lei do deslocamento de Wien", R`\lambda_{max}T = b \approx 2{,}898\times10^{-3}\ \text{m·K}`, 2, ["planck"], EM("2-serie/evolucao-estelar")),
  ]},
]},

{ id: "eletromagnetismo", titulo: "Eletromagnetismo", cor: "#2d5bff", tinta: "#fff",
  descricao: "Das leis de Coulomb e Ampère às equações de Maxwell e às ondas eletromagnéticas.",
  capitulos: [
  { titulo: "Eletrostática", itens: [
    d("campo-carga-pontual", "Campo de uma carga pontual e superposição", R`\vec E = \frac{1}{4\pi\varepsilon_0}\frac{q}{r^2}\,\hat r`, 1, [], EM("3-serie/campo-eletrico")),
    d("campo-fio-anel", "Campo de um fio infinito e de um anel", R`E_{fio} = \frac{\lambda}{2\pi\varepsilon_0 r}`, 1, ["campo-carga-pontual", "integral-acumulo"]),
    d("lei-gauss", "Lei de Gauss", R`\oint \vec E\cdot d\vec A = \frac{Q_{int}}{\varepsilon_0}`, 1, ["campo-carga-pontual", "divergencia-gauss"]),
    d("plano-infinito", "Campo de um plano infinito e do capacitor plano", R`E = \frac{\sigma}{2\varepsilon_0} \qquad E_{cap} = \frac{\sigma}{\varepsilon_0}`, 1, ["lei-gauss"]),
    d("potencial-eletrico", "Potencial elétrico e sua relação com o campo", R`V = \frac{1}{4\pi\varepsilon_0}\frac{q}{r} \qquad \vec E = -\nabla V`, 1, ["energia-potencial-forca", "campo-carga-pontual"], EM("3-serie/potencial-descargas-atmosfericas")),
    d("capacitor-plano", "Capacitância do capacitor plano", R`C = \frac{\varepsilon_0A}{d}`, 1, ["plano-infinito", "potencial-eletrico"]),
    d("energia-capacitor", "Energia no capacitor e densidade de energia do campo", R`U = \tfrac{1}{2}CV^2 \qquad u = \tfrac{1}{2}\varepsilon_0E^2`, 1, ["capacitor-plano", "integral-acumulo"]),
    d("equacao-poisson", "Equações de Poisson e Laplace", R`\nabla^2 V = -\frac{\rho}{\varepsilon_0}`, 2, ["lei-gauss", "laplaciano"]),
  ]},
  { titulo: "Corrente e circuitos", itens: [
    d("ohm-microscopica", "Lei de Ohm microscópica (modelo de Drude)", R`\vec J = \sigma\vec E \qquad \sigma = \frac{nq^2\tau}{m}`, 2, ["segunda-lei-momento"], EM("3-serie/resistores-lei-ohm")),
    d("resistencia-geometria", "Resistência e geometria (2ª lei de Ohm)", R`R = \rho\frac{L}{A}`, 1, ["ohm-microscopica"], EM("3-serie/resistores-lei-ohm")),
    d("associacao-resistores", "Associações de resistores a partir de Kirchhoff", R`R_s = \sum R_i \qquad \frac{1}{R_p} = \sum\frac{1}{R_i}`, 1, [], EM("3-serie/circuitos-serie-paralelo")),
    d("potencia-joule", "Potência dissipada (efeito Joule)", R`P = Vi = Ri^2 = \frac{V^2}{R}`, 1, [], EM("3-serie/potencia-energia-eletrica")),
    d("gerador-maxima-potencia", "Gerador real e máxima transferência de potência", R`P_{max}\ \text{quando}\ R = r`, 1, ["potencia-joule", "regras-derivacao"], EM("3-serie/pilhas-baterias-geradores")),
    d("circuito-rc", "Carga e descarga do circuito RC", R`q(t) = C\varepsilon\left(1 - e^{-t/RC}\right)`, 1, ["edo-primeira-ordem", "capacitor-plano"]),
  ]},
  { titulo: "Magnetostática", itens: [
    d("forca-lorentz", "Força de Lorentz e movimento ciclotrônico", R`\vec F = q\vec v\times\vec B \qquad r = \frac{mv}{|q|B}`, 1, ["produto-vetorial", "aceleracao-centripeta"], EM("3-serie/forca-magnetica")),
    d("forca-fio", "Força sobre um fio com corrente", R`\vec F = i\,\vec L\times\vec B`, 1, ["forca-lorentz"], EM("3-serie/forca-magnetica")),
    d("biot-savart-fio", "Biot–Savart: fio retilíneo e centro da espira", R`B_{fio} = \frac{\mu_0 i}{2\pi r} \qquad B_{espira} = \frac{\mu_0 i}{2R}`, 1, ["produto-vetorial", "integral-acumulo"], EM("3-serie/campo-magnetico-correntes")),
    d("lei-ampere", "Lei de Ampère e o solenoide", R`\oint\vec B\cdot d\vec\ell = \mu_0 i_{int} \qquad B = \mu_0 n i`, 1, ["biot-savart-fio", "rotacional-stokes"], EM("3-serie/campo-magnetico-correntes")),
    d("forca-entre-fios", "Força entre fios paralelos", R`\frac{F}{L} = \frac{\mu_0 i_1 i_2}{2\pi d}`, 1, ["biot-savart-fio", "forca-fio"]),
    d("torque-espira", "Torque sobre uma espira e momento magnético", R`\vec\tau = \vec\mu\times\vec B \qquad \mu = iA`, 1, ["forca-fio", "torque-momento-angular"]),
  ]},
  { titulo: "Indução", itens: [
    d("lei-faraday", "Lei de Faraday e Lenz", R`\varepsilon = -\frac{d\Phi_B}{dt}`, 1, ["regras-derivacao"], EM("3-serie/inducao-lei-lenz")),
    d("fem-movimento", "Fem de movimento (barra no trilho)", R`\varepsilon = B\ell v`, 1, ["lei-faraday", "forca-lorentz"], EM("3-serie/inducao-lei-lenz")),
    d("gerador-ca", "Gerador de corrente alternada", R`\varepsilon(t) = NBA\omega\,\text{sen}\,\omega t`, 1, ["lei-faraday"], EM("3-serie/geradores-transformadores-ca")),
    d("transformador", "Transformador ideal", R`\frac{V_s}{V_p} = \frac{N_s}{N_p} = \frac{i_p}{i_s}`, 1, ["lei-faraday"], EM("3-serie/geradores-transformadores-ca")),
    d("indutancia-solenoide", "Indutância do solenoide e energia magnética", R`L = \mu_0n^2A\ell \qquad U = \tfrac{1}{2}Li^2`, 1, ["lei-ampere", "lei-faraday"]),
    d("circuito-rl-lc", "Circuitos RL e LC", R`i(t) = \frac{\varepsilon}{R}\left(1 - e^{-Rt/L}\right) \qquad \omega = \frac{1}{\sqrt{LC}}`, 1, ["indutancia-solenoide", "edo-oscilador", "circuito-rc"]),
    d("valor-eficaz", "Valor eficaz de uma tensão senoidal", R`V_{ef} = \frac{V_{max}}{\sqrt 2}`, 1, ["integral-acumulo", "gerador-ca"]),
  ]},
  { titulo: "Equações de Maxwell", itens: [
    d("corrente-deslocamento", "Corrente de deslocamento", R`i_d = \varepsilon_0\frac{d\Phi_E}{dt}`, 2, ["lei-ampere", "capacitor-plano"]),
    d("maxwell-diferencial", "Equações de Maxwell na forma diferencial", R`\nabla\cdot\vec E = \frac{\rho}{\varepsilon_0},\ \nabla\times\vec E = -\frac{\partial\vec B}{\partial t},\ \dots`, 2, ["lei-gauss", "lei-faraday", "corrente-deslocamento", "rotacional-stokes"]),
    d("onda-eletromagnetica", "Ondas eletromagnéticas e a velocidade da luz", R`c = \frac{1}{\sqrt{\mu_0\varepsilon_0}}`, 2, ["maxwell-diferencial", "equacao-onda"], EM("2-serie/espectro-eletromagnetico")),
    d("poynting", "Vetor de Poynting e intensidade da luz", R`\vec S = \frac{1}{\mu_0}\vec E\times\vec B \qquad I = \tfrac{1}{2}c\,\varepsilon_0E_0^2`, 2, ["onda-eletromagnetica", "energia-capacitor"]),
  ]},
]},

{ id: "optica", titulo: "Óptica", cor: "#11a36a", tinta: "#fff",
  descricao: "Óptica geométrica a partir do princípio de Fermat e óptica física com interferência e difração.",
  capitulos: [
  { titulo: "Óptica geométrica", itens: [
    d("fermat-reflexao", "Princípio de Fermat e lei da reflexão", R`\theta_i = \theta_r`, 1, ["regras-derivacao"], EM("2-serie/espelhos-planos")),
    d("fermat-snell", "Lei de Snell pelo princípio de Fermat", R`n_1\,\text{sen}\,\theta_1 = n_2\,\text{sen}\,\theta_2`, 1, ["fermat-reflexao"], EM("2-serie/refracao-snell")),
    d("reflexao-total", "Ângulo limite e reflexão total", R`\text{sen}\,\theta_L = \frac{n_2}{n_1}`, 1, ["fermat-snell"], EM("2-serie/refracao-snell")),
    d("equacao-espelho", "Equação dos espelhos esféricos (Gauss)", R`\frac{1}{f} = \frac{1}{p} + \frac{1}{p'} \qquad f = \frac{R}{2}`, 1, ["serie-taylor"], EM("2-serie/espelhos-esfericos")),
    d("fabricante-lentes", "Equação dos fabricantes de lentes", R`\frac{1}{f} = (n-1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)`, 2, ["fermat-snell", "serie-taylor"], EM("2-serie/lentes-esfericas")),
  ]},
  { titulo: "Óptica física", itens: [
    d("fenda-dupla", "Interferência na fenda dupla (Young)", R`d\,\text{sen}\,\theta = m\lambda \qquad y_m \approx \frac{m\lambda D}{d}`, 1, ["onda-harmonica"], EM("2-serie/fenomenos-ondulatorios")),
    d("filme-fino", "Interferência em filmes finos", R`2nt = \left(m + \tfrac{1}{2}\right)\lambda`, 1, ["fenda-dupla"]),
    d("fenda-simples", "Difração em fenda simples", R`a\,\text{sen}\,\theta = m\lambda \quad (m \ne 0)`, 2, ["fenda-dupla", "euler"]),
    d("criterio-rayleigh", "Critério de Rayleigh e resolução angular", R`\theta_{min} \approx 1{,}22\frac{\lambda}{D}`, 2, ["fenda-simples"], EM("2-serie/olho-defeitos-visao")),
    d("malus-brewster", "Polarização: leis de Malus e de Brewster", R`I = I_0\cos^2\theta \qquad \tan\theta_B = \frac{n_2}{n_1}`, 1, ["poynting"]),
  ]},
]},

{ id: "relatividade", titulo: "Relatividade", cor: "#7c4dff", tinta: "#fff",
  descricao: "Os dois postulados de Einstein e suas consequências; primeiros resultados da relatividade geral.",
  capitulos: [
  { titulo: "Relatividade restrita", itens: [
    d("dilatacao-tempo", "Dilatação do tempo (relógio de luz)", R`\Delta t = \gamma\,\Delta t_0 \qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}`, 1, []),
    d("contracao-comprimento", "Contração do comprimento", R`L = \frac{L_0}{\gamma}`, 1, ["dilatacao-tempo"]),
    d("transformacao-lorentz", "Transformações de Lorentz", R`x' = \gamma(x - vt) \qquad t' = \gamma\left(t - \frac{vx}{c^2}\right)`, 2, ["dilatacao-tempo", "contracao-comprimento"]),
    d("adicao-velocidades", "Adição relativística de velocidades", R`u' = \frac{u - v}{1 - uv/c^2}`, 2, ["transformacao-lorentz"]),
    d("energia-relativistica", "Energia relativística e E = mc²", R`E = \gamma mc^2 \qquad E^2 = (pc)^2 + (mc^2)^2`, 2, ["teorema-trabalho-energia", "dilatacao-tempo"], EM("2-serie/fusao-fissao")),
    d("doppler-relativistico", "Efeito Doppler relativístico", R`f' = f\sqrt{\frac{1 - \beta}{1 + \beta}}`, 2, ["transformacao-lorentz"]),
  ]},
  { titulo: "Relatividade geral (primeiros passos)", itens: [
    d("redshift-gravitacional", "Desvio para o vermelho gravitacional", R`\frac{\Delta f}{f} \approx -\frac{GM}{Rc^2}`, 2, ["energia-potencial-gravitacional", "energia-relativistica"]),
    d("raio-schwarzschild", "Raio de Schwarzschild", R`r_s = \frac{2GM}{c^2}`, 2, ["velocidade-escape"]),
    d("schwarzschild-metrica", "Métrica de Schwarzschild", R`ds^2 = -\left(1 - \frac{r_s}{r}\right)c^2dt^2 + \frac{dr^2}{1 - r_s/r} + r^2d\Omega^2`, 3, ["raio-schwarzschild", "euler-lagrange"]),
  ]},
]},

{ id: "quantica", titulo: "Física quântica e moderna", cor: "#d6338a", tinta: "#fff",
  descricao: "Da radiação de corpo negro à equação de Schrödinger, aos átomos e aos núcleos.",
  capitulos: [
  { titulo: "Origens da física quântica", itens: [
    d("planck", "Lei de Planck da radiação de corpo negro", R`u(\nu, T) = \frac{8\pi h\nu^3}{c^3}\frac{1}{e^{h\nu/k_BT} - 1}`, 3, ["boltzmann", "onda-eletromagnetica"]),
    d("fotoeletrico", "Efeito fotoelétrico", R`K_{max} = hf - \phi`, 1, []),
    d("compton", "Espalhamento Compton", R`\lambda' - \lambda = \frac{h}{m_ec}(1 - \cos\theta)`, 2, ["energia-relativistica"]),
    d("de-broglie", "Comprimento de onda de de Broglie", R`\lambda = \frac{h}{p}`, 1, ["energia-relativistica"]),
    d("bohr", "Átomo de Bohr: raios e níveis de energia", R`E_n = -\frac{13{,}6\ \text{eV}}{n^2} \qquad r_n = n^2a_0`, 1, ["campo-carga-pontual", "aceleracao-centripeta"]),
    d("incerteza", "Princípio da incerteza e energia de confinamento", R`\Delta x\,\Delta p \ge \frac{\hbar}{2}`, 2, ["de-broglie"]),
  ]},
  { titulo: "Equação de Schrödinger", itens: [
    d("schrodinger", "Equação de Schrödinger a partir da onda plana", R`i\hbar\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2\psi}{\partial x^2} + V\psi`, 2, ["de-broglie", "euler", "equacao-onda"]),
    d("poco-infinito", "Partícula numa caixa (poço infinito)", R`E_n = \frac{n^2\pi^2\hbar^2}{2mL^2}`, 2, ["schrodinger"]),
    d("tunelamento", "Tunelamento por uma barreira", R`T \approx e^{-2\kappa a} \qquad \kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}`, 2, ["schrodinger"]),
    d("oscilador-quantico", "Oscilador harmônico quântico", R`E_n = \left(n + \tfrac{1}{2}\right)\hbar\omega`, 3, ["schrodinger", "edo-oscilador"]),
    d("hidrogenio", "Átomo de hidrogênio pela equação de Schrödinger", R`E_n = -\frac{m_ee^4}{2(4\pi\varepsilon_0)^2\hbar^2n^2}`, 3, ["schrodinger", "laplaciano", "bohr"]),
  ]},
  { titulo: "Núcleos e partículas", itens: [
    d("decaimento-radioativo", "Lei do decaimento radioativo e meia-vida", R`N = N_0e^{-\lambda t} \qquad t_{1/2} = \frac{\ln 2}{\lambda}`, 1, ["edo-primeira-ordem"], EM("2-serie/fusao-fissao")),
    d("energia-ligacao", "Energia de ligação e valor Q de uma reação", R`E_L = \left(Zm_p + Nm_n - M\right)c^2`, 1, ["energia-relativistica"], EM("2-serie/fusao-fissao")),
    d("raio-nuclear", "Raio nuclear e densidade da matéria nuclear", R`R = r_0A^{1/3}`, 1, []),
  ]},
]},

{ id: "astrofisica", titulo: "Astrofísica e cosmologia", cor: "#1b2a6b", tinta: "#fff",
  descricao: "Estrelas, objetos compactos e a expansão do Universo.",
  capitulos: [
  { titulo: "Estrelas", itens: [
    d("temperatura-planeta", "Temperatura de equilíbrio de um planeta", R`T = T_\odot\sqrt{\frac{R_\odot}{2d}}\,(1 - A)^{1/4}`, 1, ["stefan-boltzmann"]),
    d("equilibrio-hidrostatico", "Equilíbrio hidrostático estelar", R`\frac{dp}{dr} = -\frac{G\,m(r)\,\rho(r)}{r^2}`, 2, ["lei-stevin", "campo-casca-esferica"], EM("2-serie/evolucao-estelar")),
    d("virial", "Teorema do virial", R`2\langle K\rangle + \langle U\rangle = 0`, 2, ["energia-potencial-gravitacional"]),
    d("massa-jeans", "Massa de Jeans (colapso de nuvens)", R`M_J \sim \left(\frac{k_BT}{Gm}\right)^{3/2}\rho^{-1/2}`, 2, ["virial", "temperatura-energia"], EM("2-serie/evolucao-estelar")),
    d("luminosidade-eddington", "Luminosidade de Eddington", R`L_{Edd} = \frac{4\pi GMm_pc}{\sigma_T}`, 3, ["poynting", "campo-casca-esferica"]),
  ]},
  { titulo: "Objetos compactos", itens: [
    d("pressao-degenerescencia", "Pressão de degenerescência de elétrons", R`p \propto \frac{\hbar^2}{m_e}n^{5/3}`, 3, ["poco-infinito", "incerteza"]),
    d("limite-chandrasekhar", "Limite de Chandrasekhar (estimativa)", R`M_{Ch} \sim \left(\frac{\hbar c}{G}\right)^{3/2}\frac{1}{m_p^2}`, 3, ["pressao-degenerescencia", "equilibrio-hidrostatico"]),
    d("tov", "Equação de Tolman–Oppenheimer–Volkoff", R`\frac{dp}{dr} = -\frac{G\left(\rho + p/c^2\right)\left(m + 4\pi r^3p/c^2\right)}{r^2\left(1 - 2Gm/rc^2\right)}`, 3, ["equilibrio-hidrostatico", "schwarzschild-metrica"]),
  ]},
  { titulo: "Cosmologia", itens: [
    d("lei-hubble", "Lei de Hubble–Lemaître e idade de Hubble", R`v = H_0\,d \qquad t_H \approx \frac{1}{H_0}`, 1, [], EM("2-serie/modelos-cosmologicos")),
    d("friedmann", "Equação de Friedmann (dedução newtoniana)", R`\left(\frac{\dot a}{a}\right)^2 = \frac{8\pi G}{3}\rho - \frac{kc^2}{a^2}`, 2, ["energia-potencial-gravitacional", "campo-casca-esferica"], EM("2-serie/modelos-cosmologicos")),
    d("densidade-critica", "Densidade crítica do Universo", R`\rho_c = \frac{3H_0^2}{8\pi G}`, 2, ["friedmann"], EM("2-serie/materia-energia-escura")),
    d("redshift-cosmologico", "Desvio cosmológico para o vermelho", R`1 + z = \frac{a_0}{a}`, 2, ["friedmann"]),
    d("curva-rotacao", "Curvas de rotação de galáxias e matéria escura", R`v(r) = \sqrt{\frac{G\,M(r)}{r}}`, 1, ["aceleracao-centripeta", "campo-casca-esferica"], EM("2-serie/materia-energia-escura")),
  ]},
]},

];
})();
