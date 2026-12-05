/* =====================================================================
   conteudos.js — lista de conteúdos e aulas da página inicial
   Ordem baseada nas Orientações Curriculares ES 2026 (SEDU-ES),
   percurso do Ensino Médio Integral. As turmas do técnico seguem
   a mesma sequência de conteúdos, com outra distribuição nos trimestres.

   Para publicar uma aula: no tópico, coloque  aula: "aulas/1-serie/arquivo.html"
   Tópico sem "aula" aparece como "em breve".
   Também aceita: atividade (PDF), questoes e video, com o endereço do material.
   ===================================================================== */
window.CONTEUDOS = [
 { serie: "1ª série", id: "1", cor: "azul", unidades: [
   { titulo: "História e Filosofia da Ciência", tri: "1º tri", topicos: [
     { titulo: "A ciência como construção humana" },
     { titulo: "Modelos sobre a origem da Vida, da Terra e do Universo" },
     { titulo: "Fake news na ciência" } ]},
   { titulo: "Cinemática", tri: "1º tri", topicos: [
     { titulo: "Referencial, repouso e movimento" },
     { titulo: "Notação científica" },
     { titulo: "Vetores" },
     { titulo: "Velocidade média" },
     { titulo: "Movimento Uniforme", aula: "aulas/1-serie/movimento-uniforme.html" },
     { titulo: "Aceleração e Movimento Uniformemente Variado" },
     { titulo: "Queda livre e lançamento vertical" },
     { titulo: "Lançamento horizontal e oblíquo" } ]},
   { titulo: "Dinâmica", tri: "1º tri", topicos: [
     { titulo: "Leis de Newton" },
     { titulo: "Forças: peso, normal, elástica e atrito" },
     { titulo: "Máquina de Atwood" } ]},
   { titulo: "Energia", tri: "2º tri", topicos: [
     { titulo: "Matriz energética e usinas" },
     { titulo: "Energia cinética e potencial" },
     { titulo: "Conservação da energia mecânica" },
     { titulo: "Trabalho, potência e rendimento" } ]},
   { titulo: "Termologia e Termodinâmica", tri: "3º tri", topicos: [
     { titulo: "Temperatura, calor e escalas termométricas" },
     { titulo: "Dilatação térmica" },
     { titulo: "Calor sensível, latente e mudança de fase" },
     { titulo: "Gases e máquinas térmicas" },
     { titulo: "Leis da Termodinâmica e entropia" } ]}
 ]},
 { serie: "2ª série", id: "2", cor: "vermelho", unidades: [
   { titulo: "Gravitação", tri: "1º tri", topicos: [
     { titulo: "Modelos planetários ao longo da história" },
     { titulo: "Leis de Kepler" },
     { titulo: "Força gravitacional e satélites" },
     { titulo: "Sistema Solar, eclipses e marés" } ]},
   { titulo: "Astronomia e Cosmologia", tri: "1º tri", topicos: [
     { titulo: "Evolução estelar" },
     { titulo: "Fusão e fissão nuclear" },
     { titulo: "Matéria e energia escura" },
     { titulo: "Modelos cosmológicos" } ]},
   { titulo: "Termodinâmica", tri: "2º tri", topicos: [
     { titulo: "Calor e trocas de calor" },
     { titulo: "Gases e Leis da Termodinâmica" } ]},
   { titulo: "Ondas e Óptica", tri: "3º tri", topicos: [
     { titulo: "Elementos e classificação das ondas" },
     { titulo: "Espectro eletromagnético" },
     { titulo: "Fenômenos ondulatórios" },
     { titulo: "Reflexão e espelhos" },
     { titulo: "Refração e lentes" },
     { titulo: "Defeitos da visão" } ]}
 ]},
 { serie: "3ª série", id: "3", cor: "amarelo", unidades: [
   { titulo: "Acústica", tri: "1º tri", topicos: [
     { titulo: "Ondas sonoras e qualidades do som" },
     { titulo: "Fenômenos sonoros e efeito Doppler" } ]},
   { titulo: "Eletrostática", tri: "1º tri", topicos: [
     { titulo: "Condutores e isolantes" },
     { titulo: "Processos de eletrização" },
     { titulo: "Lei de Coulomb e campo elétrico" } ]},
   { titulo: "Eletrodinâmica", tri: "2º tri", topicos: [
     { titulo: "Corrente elétrica e Lei de Ohm" },
     { titulo: "Potência e energia elétrica" },
     { titulo: "Circuitos em série, paralelo e misto" },
     { titulo: "Geradores e transformadores" },
     { titulo: "Matriz energética do ES e do Brasil" } ]},
   { titulo: "Magnetismo", tri: "3º tri", topicos: [
     { titulo: "Ímãs, bússola e campo magnético" },
     { titulo: "Força magnética" },
     { titulo: "Experimento de Oersted e solenoides" },
     { titulo: "Indução eletromagnética e Lei de Lenz" } ]}
 ]}
];
