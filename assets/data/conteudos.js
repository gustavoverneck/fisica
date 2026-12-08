/* =====================================================================
   conteudos.js — lista de conteúdos e aulas da página inicial

   Trimestres: Orientações Curriculares ES 2026 (SEDU-ES), percurso do
   Ensino Médio Integral. As turmas do técnico seguem a mesma sequência
   de conteúdos, com outra distribuição nos trimestres.
   Ordem dentro de cada unidade: pensada para que cada tópico se apoie
   no anterior (pré-requisitos primeiro).

   ref = capítulo de referência em "Os Fundamentos da Física"
         (Ramalho, Nicolau e Toledo), volumes 1, 2 e 3.

   Para publicar material num tópico, acrescente:
     aula: "aulas/1-serie/arquivo.html"
     materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/arquivo.pdf" },
       { titulo: "Roteiro de experimento", url: "atividades/1-serie/outro.pdf" },
       { titulo: "Vídeo: ...", url: "https://www.youtube.com/..." }
     ]
     questoes: [ { titulo: "...", url: "..." } ]
   Abas do site: Aulas (aula), Materiais (materiais) e Banco de questões (questoes).
   Cada tema pode ter quantos recursos quiser em cada aba.
   Tópico sem o campo aparece como "em breve" naquela aba.
   ===================================================================== */
window.CONTEUDOS = [
 { serie: "1ª série", id: "1", unidades: [
   { titulo: "História e Filosofia da Ciência", tri: "1º tri", topicos: [
     { titulo: "A ciência como construção humana", aula: "aulas/1-serie/ciencia-construcao-humana.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/ciencia-construcao-humana-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/ciencia-construcao-humana-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/ciencia-construcao-humana-quadro.pdf" },
       { titulo: "Ficha da atividade em grupos", url: "atividades/1-serie/ciencia-construcao-humana-ficha-grupos.pdf" } ] },
     { titulo: "Modelos sobre a origem da Vida, da Terra e do Universo", aula: "aulas/1-serie/origem-vida-terra-universo.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/origem-vida-terra-universo-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/origem-vida-terra-universo-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/origem-vida-terra-universo-quadro.pdf" },
       { titulo: "Ficha da atividade em grupos", url: "atividades/1-serie/origem-vida-terra-universo-ficha-grupos.pdf" } ] },
     { titulo: "Fake news na ciência", aula: "aulas/1-serie/fake-news-ciencia.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/fake-news-ciencia-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/fake-news-ciencia-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/fake-news-ciencia-quadro.pdf" },
       { titulo: "Ficha da atividade em grupos", url: "atividades/1-serie/fake-news-ciencia-ficha-grupos.pdf" } ] } ]},
   { titulo: "Cinemática", tri: "1º tri", topicos: [
     { titulo: "Notação científica e ordem de grandeza", ref: "Vol. 1, cap. 1", aula: "aulas/1-serie/notacao-cientifica.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/notacao-cientifica-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/notacao-cientifica-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/notacao-cientifica-quadro.pdf" } ] },
     { titulo: "Referencial, repouso e movimento", ref: "Vol. 1, cap. 2", aula: "aulas/1-serie/referencial-repouso-movimento.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/referencial-repouso-movimento-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/referencial-repouso-movimento-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/referencial-repouso-movimento-quadro.pdf" } ] },
     { titulo: "Velocidade média", ref: "Vol. 1, cap. 2", aula: "aulas/1-serie/velocidade-media.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/velocidade-media-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/velocidade-media-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/velocidade-media-quadro.pdf" } ] },
     { titulo: "Movimento Uniforme", ref: "Vol. 1, cap. 3", aula: "aulas/1-serie/movimento-uniforme.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/movimento-uniforme-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/movimento-uniforme-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/movimento-uniforme-quadro.pdf" } ] },
     { titulo: "Aceleração e Movimento Uniformemente Variado", ref: "Vol. 1, cap. 4", aula: "aulas/1-serie/aceleracao-muv.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/aceleracao-muv-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/aceleracao-muv-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/aceleracao-muv-quadro.pdf" } ] },
     { titulo: "Queda livre e lançamento vertical", ref: "Vol. 1, cap. 5", aula: "aulas/1-serie/queda-livre.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/queda-livre-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/queda-livre-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/queda-livre-quadro.pdf" } ] },
     { titulo: "Gráficos do MU e do MUV", ref: "Vol. 1, cap. 6", aula: "aulas/1-serie/graficos-mu-muv.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/graficos-mu-muv-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/graficos-mu-muv-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/graficos-mu-muv-quadro.pdf" } ] },
     { titulo: "Vetores", ref: "Vol. 1, cap. 7", aula: "aulas/1-serie/vetores.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/vetores-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/vetores-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/vetores-quadro.pdf" } ] },
     { titulo: "Velocidade e aceleração vetoriais", ref: "Vol. 1, cap. 8", aula: "aulas/1-serie/velocidade-aceleracao-vetoriais.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/velocidade-aceleracao-vetoriais-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/velocidade-aceleracao-vetoriais-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/velocidade-aceleracao-vetoriais-quadro.pdf" } ] },
     { titulo: "Lançamento horizontal e oblíquo", ref: "Vol. 1, cap. 9", aula: "aulas/1-serie/lancamentos.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/lancamentos-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/lancamentos-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/lancamentos-quadro.pdf" } ] } ]},
   { titulo: "Dinâmica", tri: "1º tri", topicos: [
     { titulo: "Força e as Leis de Newton", ref: "Vol. 1, cap. 11", aulas: [
       { titulo: "Parte 1: inércia e 2ª lei", url: "aulas/1-serie/forca-leis-newton-parte-1.html" },
       { titulo: "Parte 2: ação e reação", url: "aulas/1-serie/forca-leis-newton-parte-2.html" } ], materiais: [
       { titulo: "Parte 1 gabarito", url: "atividades/1-serie/forca-leis-newton-parte-1-gabarito.pdf" },
       { titulo: "Parte 1 lista", url: "atividades/1-serie/forca-leis-newton-parte-1-lista.pdf" },
       { titulo: "Parte 1 quadro", url: "atividades/1-serie/forca-leis-newton-parte-1-quadro.pdf" },
       { titulo: "Parte 2 gabarito", url: "atividades/1-serie/forca-leis-newton-parte-2-gabarito.pdf" },
       { titulo: "Parte 2 lista", url: "atividades/1-serie/forca-leis-newton-parte-2-lista.pdf" },
       { titulo: "Parte 2 quadro", url: "atividades/1-serie/forca-leis-newton-parte-2-quadro.pdf" } ] },
     { titulo: "Peso, normal e força elástica", ref: "Vol. 1, cap. 11", aula: "aulas/1-serie/peso-normal-elastica.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/peso-normal-elastica-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/peso-normal-elastica-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/peso-normal-elastica-quadro.pdf" } ] },
     { titulo: "Força de atrito", ref: "Vol. 1, cap. 12", aula: "aulas/1-serie/forca-atrito.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/forca-atrito-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/forca-atrito-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/forca-atrito-quadro.pdf" } ] },
     { titulo: "Aplicações: blocos, polias e Máquina de Atwood", ref: "Vol. 1, cap. 11", aula: "aulas/1-serie/aplicacoes-newton.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/aplicacoes-newton-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/aplicacoes-newton-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/aplicacoes-newton-quadro.pdf" } ] } ]},
   { titulo: "Energia", tri: "2º tri", topicos: [
     { titulo: "Trabalho de uma força", ref: "Vol. 1, cap. 14", aula: "aulas/1-serie/trabalho.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/trabalho-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/trabalho-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/trabalho-quadro.pdf" } ] },
     { titulo: "Energia cinética e energia potencial", ref: "Vol. 1, cap. 15", aula: "aulas/1-serie/energia-cinetica-potencial.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/energia-cinetica-potencial-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/energia-cinetica-potencial-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/energia-cinetica-potencial-quadro.pdf" } ] },
     { titulo: "Conservação da energia mecânica", ref: "Vol. 1, cap. 15", aula: "aulas/1-serie/conservacao-energia.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/conservacao-energia-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/conservacao-energia-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/conservacao-energia-quadro.pdf" } ] },
     { titulo: "Impulso, quantidade de movimento e colisões", ref: "Vol. 1, cap. 16", aulas: [
       { titulo: "Parte 1: Impulso e quantidade de movimento", url: "aulas/1-serie/impulso-colisoes-parte-1.html" },
       { titulo: "Parte 2: Quantidade de movimento e colisões", url: "aulas/1-serie/impulso-colisoes-parte-2.html" } ], materiais: [
       { titulo: "Parte 1 gabarito", url: "atividades/1-serie/impulso-colisoes-parte-1-gabarito.pdf" },
       { titulo: "Parte 1 lista", url: "atividades/1-serie/impulso-colisoes-parte-1-lista.pdf" },
       { titulo: "Parte 1 quadro", url: "atividades/1-serie/impulso-colisoes-parte-1-quadro.pdf" },
       { titulo: "Parte 2 gabarito", url: "atividades/1-serie/impulso-colisoes-parte-2-gabarito.pdf" },
       { titulo: "Parte 2 lista", url: "atividades/1-serie/impulso-colisoes-parte-2-lista.pdf" },
       { titulo: "Parte 2 quadro", url: "atividades/1-serie/impulso-colisoes-parte-2-quadro.pdf" } ] },
     { titulo: "Potência e rendimento", ref: "Vol. 1, cap. 14", aula: "aulas/1-serie/potencia-rendimento.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/potencia-rendimento-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/potencia-rendimento-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/potencia-rendimento-quadro.pdf" } ] },
     { titulo: "Matriz energética e usinas", aula: "aulas/1-serie/matriz-energetica.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/1-serie/matriz-energetica-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/1-serie/matriz-energetica-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/1-serie/matriz-energetica-quadro.pdf" },
       { titulo: "Ficha da atividade em grupos", url: "atividades/1-serie/matriz-energetica-ficha-grupos.pdf" } ] } ]}
 ]},
 { serie: "2ª série", id: "2", unidades: [
   { titulo: "Gravitação", tri: "1º tri", topicos: [
     { titulo: "Modelos planetários ao longo da história", ref: "Vol. 1, cap. 17", aula: "aulas/2-serie/modelos-planetarios.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/modelos-planetarios-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/modelos-planetarios-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/modelos-planetarios-quadro.pdf" } ] },
     { titulo: "Movimento circular e força centrípeta", ref: "Vol. 1, caps. 10 e 13", aula: "aulas/2-serie/movimento-circular.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/movimento-circular-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/movimento-circular-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/movimento-circular-quadro.pdf" } ] },
     { titulo: "Leis de Kepler", ref: "Vol. 1, cap. 17", aula: "aulas/2-serie/leis-kepler.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/leis-kepler-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/leis-kepler-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/leis-kepler-quadro.pdf" } ] },
     { titulo: "Lei da Gravitação Universal", ref: "Vol. 1, cap. 17", aula: "aulas/2-serie/gravitacao-universal.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/gravitacao-universal-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/gravitacao-universal-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/gravitacao-universal-quadro.pdf" } ] },
     { titulo: "Satélites, órbitas e velocidade de escape", ref: "Vol. 1, cap. 17", aula: "aulas/2-serie/satelites.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/satelites-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/satelites-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/satelites-quadro.pdf" } ] },
     { titulo: "Sistema Solar, eclipses e marés", aula: "aulas/2-serie/sistema-solar-mares.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/sistema-solar-mares-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/sistema-solar-mares-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/sistema-solar-mares-quadro.pdf" } ] } ]},
   { titulo: "Astronomia e Cosmologia", tri: "1º tri", topicos: [
     { titulo: "Evolução estelar", aula: "aulas/2-serie/evolucao-estelar.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/evolucao-estelar-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/evolucao-estelar-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/evolucao-estelar-quadro.pdf" } ] },
     { titulo: "Fusão e fissão nuclear", ref: "Vol. 3, cap. 20", aula: "aulas/2-serie/fusao-fissao.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/fusao-fissao-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/fusao-fissao-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/fusao-fissao-quadro.pdf" } ] },
     { titulo: "Matéria e energia escura", aula: "aulas/2-serie/materia-energia-escura.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/materia-energia-escura-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/materia-energia-escura-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/materia-energia-escura-quadro.pdf" } ] },
     { titulo: "Modelos cosmológicos", aula: "aulas/2-serie/modelos-cosmologicos.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/modelos-cosmologicos-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/modelos-cosmologicos-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/modelos-cosmologicos-quadro.pdf" } ] } ]},
   { titulo: "Termologia e Termodinâmica", tri: "2º tri", topicos: [
     { titulo: "Temperatura e escalas termométricas", ref: "Vol. 2, caps. 1 e 2", aula: "aulas/2-serie/temperatura-escalas.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/temperatura-escalas-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/temperatura-escalas-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/temperatura-escalas-quadro.pdf" } ] },
     { titulo: "Dilatação térmica", ref: "Vol. 2, cap. 3", aula: "aulas/2-serie/dilatacao-termica.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/dilatacao-termica-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/dilatacao-termica-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/dilatacao-termica-quadro.pdf" } ] },
     { titulo: "Calor sensível", ref: "Vol. 2, cap. 4", aula: "aulas/2-serie/calor-sensivel.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/calor-sensivel-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/calor-sensivel-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/calor-sensivel-quadro.pdf" } ] },
     { titulo: "Calor latente e mudanças de fase", ref: "Vol. 2, cap. 5", aula: "aulas/2-serie/calor-latente-fases.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/calor-latente-fases-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/calor-latente-fases-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/calor-latente-fases-quadro.pdf" } ] },
     { titulo: "Propagação do calor", ref: "Vol. 2, cap. 7", aula: "aulas/2-serie/propagacao-calor.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/propagacao-calor-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/propagacao-calor-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/propagacao-calor-quadro.pdf" } ] },
     { titulo: "Estudo dos gases", ref: "Vol. 2, cap. 8", aula: "aulas/2-serie/estudo-gases.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/estudo-gases-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/estudo-gases-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/estudo-gases-quadro.pdf" } ] },
     { titulo: "Leis da Termodinâmica, máquinas térmicas e entropia", ref: "Vol. 2, cap. 9", aula: "aulas/2-serie/termodinamica.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/termodinamica-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/termodinamica-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/termodinamica-quadro.pdf" } ] } ]},
   { titulo: "Ondas e Óptica", tri: "3º tri", topicos: [
     { titulo: "Elementos e classificação das ondas", ref: "Vol. 2, cap. 17", aula: "aulas/2-serie/elementos-ondas.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/elementos-ondas-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/elementos-ondas-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/elementos-ondas-quadro.pdf" } ] },
     { titulo: "Fenômenos ondulatórios", ref: "Vol. 2, caps. 17 e 18", aula: "aulas/2-serie/fenomenos-ondulatorios.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/fenomenos-ondulatorios-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/fenomenos-ondulatorios-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/fenomenos-ondulatorios-quadro.pdf" } ] },
     { titulo: "Espectro eletromagnético", ref: "Vol. 3, cap. 17", aula: "aulas/2-serie/espectro-eletromagnetico.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/espectro-eletromagnetico-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/espectro-eletromagnetico-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/espectro-eletromagnetico-quadro.pdf" } ] },
     { titulo: "Introdução à óptica: luz, sombra e cor", ref: "Vol. 2, cap. 10", aula: "aulas/2-serie/luz-sombra-cor.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/luz-sombra-cor-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/luz-sombra-cor-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/luz-sombra-cor-quadro.pdf" } ] },
     { titulo: "Reflexão e espelhos planos", ref: "Vol. 2, cap. 11", aula: "aulas/2-serie/espelhos-planos.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/espelhos-planos-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/espelhos-planos-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/espelhos-planos-quadro.pdf" } ] },
     { titulo: "Espelhos esféricos", ref: "Vol. 2, cap. 12", aula: "aulas/2-serie/espelhos-esfericos.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/espelhos-esfericos-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/espelhos-esfericos-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/espelhos-esfericos-quadro.pdf" } ] },
     { titulo: "Refração e Lei de Snell", ref: "Vol. 2, cap. 13", aula: "aulas/2-serie/refracao-snell.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/refracao-snell-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/refracao-snell-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/refracao-snell-quadro.pdf" } ] },
     { titulo: "Lentes esféricas", ref: "Vol. 2, cap. 14", aula: "aulas/2-serie/lentes-esfericas.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/lentes-esfericas-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/lentes-esfericas-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/lentes-esfericas-quadro.pdf" } ] },
     { titulo: "O olho humano e os defeitos da visão", ref: "Vol. 2, cap. 15", aula: "aulas/2-serie/olho-defeitos-visao.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/2-serie/olho-defeitos-visao-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/2-serie/olho-defeitos-visao-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/2-serie/olho-defeitos-visao-quadro.pdf" } ] } ]}
 ]},
 { serie: "3ª série", id: "3", unidades: [
   { titulo: "Acústica", tri: "1º tri", topicos: [
     { titulo: "Ondas sonoras e qualidades do som", ref: "Vol. 2, cap. 19", aula: "aulas/3-serie/ondas-sonoras.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/ondas-sonoras-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/ondas-sonoras-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/ondas-sonoras-quadro.pdf" } ] },
     { titulo: "Fenômenos sonoros e efeito Doppler", ref: "Vol. 2, cap. 19", aula: "aulas/3-serie/fenomenos-sonoros-doppler.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/fenomenos-sonoros-doppler-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/fenomenos-sonoros-doppler-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/fenomenos-sonoros-doppler-quadro.pdf" } ] } ]},
   { titulo: "Eletrostática", tri: "1º tri", topicos: [
     { titulo: "Carga elétrica, condutores e isolantes", ref: "Vol. 3, cap. 1", aula: "aulas/3-serie/carga-condutores-isolantes.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/carga-condutores-isolantes-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/carga-condutores-isolantes-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/carga-condutores-isolantes-quadro.pdf" } ] },
     { titulo: "Processos de eletrização", ref: "Vol. 3, cap. 1", aula: "aulas/3-serie/processos-eletrizacao.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/processos-eletrizacao-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/processos-eletrizacao-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/processos-eletrizacao-quadro.pdf" } ] },
     { titulo: "Lei de Coulomb", ref: "Vol. 3, cap. 1", aula: "aulas/3-serie/lei-coulomb.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/lei-coulomb-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/lei-coulomb-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/lei-coulomb-quadro.pdf" } ] },
     { titulo: "Campo elétrico", ref: "Vol. 3, cap. 2", aula: "aulas/3-serie/campo-eletrico.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/campo-eletrico-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/campo-eletrico-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/campo-eletrico-quadro.pdf" } ] } ]},
   { titulo: "Eletrodinâmica", tri: "2º tri", topicos: [
     { titulo: "Potencial elétrico e descargas atmosféricas", ref: "Vol. 3, cap. 3", aula: "aulas/3-serie/potencial-descargas-atmosfericas.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/potencial-descargas-atmosfericas-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/potencial-descargas-atmosfericas-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/potencial-descargas-atmosfericas-quadro.pdf" } ] },
     { titulo: "Corrente elétrica", ref: "Vol. 3, cap. 5", aula: "aulas/3-serie/corrente-eletrica.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/corrente-eletrica-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/corrente-eletrica-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/corrente-eletrica-quadro.pdf" } ] },
     { titulo: "Resistores e Lei de Ohm", ref: "Vol. 3, cap. 6", aula: "aulas/3-serie/resistores-lei-ohm.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/resistores-lei-ohm-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/resistores-lei-ohm-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/resistores-lei-ohm-quadro.pdf" } ] },
     { titulo: "Potência e energia elétrica", ref: "Vol. 3, cap. 6", aula: "aulas/3-serie/potencia-energia-eletrica.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/potencia-energia-eletrica-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/potencia-energia-eletrica-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/potencia-energia-eletrica-quadro.pdf" } ] },
     { titulo: "Circuitos em série, paralelo e misto", ref: "Vol. 3, cap. 7", aula: "aulas/3-serie/circuitos-serie-paralelo.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/circuitos-serie-paralelo-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/circuitos-serie-paralelo-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/circuitos-serie-paralelo-quadro.pdf" } ] },
     { titulo: "Pilhas, baterias e geradores elétricos", ref: "Vol. 3, cap. 9", aula: "aulas/3-serie/pilhas-baterias-geradores.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/pilhas-baterias-geradores-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/pilhas-baterias-geradores-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/pilhas-baterias-geradores-quadro.pdf" } ] },
     { titulo: "Matriz energética do ES e do Brasil", aula: "aulas/3-serie/matriz-energetica-es-brasil.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/matriz-energetica-es-brasil-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/matriz-energetica-es-brasil-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/matriz-energetica-es-brasil-quadro.pdf" } ] } ]},
   { titulo: "Magnetismo", tri: "3º tri", topicos: [
     { titulo: "Ímãs, bússola e campo magnético da Terra", ref: "Vol. 3, cap. 13", aula: "aulas/3-serie/imas-bussola-campo-terra.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/imas-bussola-campo-terra-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/imas-bussola-campo-terra-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/imas-bussola-campo-terra-quadro.pdf" } ] },
     { titulo: "Campo magnético de correntes: Oersted, espira e solenoide", ref: "Vol. 3, cap. 13", aula: "aulas/3-serie/campo-magnetico-correntes.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/campo-magnetico-correntes-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/campo-magnetico-correntes-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/campo-magnetico-correntes-quadro.pdf" } ] },
     { titulo: "Força magnética", ref: "Vol. 3, cap. 14", aula: "aulas/3-serie/forca-magnetica.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/forca-magnetica-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/forca-magnetica-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/forca-magnetica-quadro.pdf" } ] },
     { titulo: "Indução eletromagnética e Lei de Lenz", ref: "Vol. 3, cap. 15", aula: "aulas/3-serie/inducao-lei-lenz.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/inducao-lei-lenz-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/inducao-lei-lenz-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/inducao-lei-lenz-quadro.pdf" } ] },
     { titulo: "Geradores, transformadores e corrente alternada", ref: "Vol. 3, caps. 15 e 16", aula: "aulas/3-serie/geradores-transformadores-ca.html", materiais: [
       { titulo: "Lista de exercícios", url: "atividades/3-serie/geradores-transformadores-ca-lista.pdf" },
       { titulo: "Gabarito com resolução (professor)", url: "atividades/3-serie/geradores-transformadores-ca-gabarito.pdf" },
       { titulo: "Conteúdo de quadro", url: "atividades/3-serie/geradores-transformadores-ca-quadro.pdf" } ] } ]}
 ]}
];
