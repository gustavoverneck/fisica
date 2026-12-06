# 04 · Pipeline de uma aula

Passo a passo para criar uma aula completa (slides + materiais) e publicar. Marque cada item antes de seguir.

## 1. Localizar o tema

- [ ] Ache o tópico em `assets/data/conteudos.js` (série, unidade, trimestre).
- [ ] Leia a linha do tópico em `planejamento-por-topico.md`: abordagem, erros comuns e visual planejados.
- [ ] Pegue os códigos de habilidade da série e do trimestre em `06-curriculo.md`. Use só códigos que estão lá. A turma do técnico e a do integral podem ter códigos diferentes para o mesmo conteúdo: cite os dois quando for o caso.
- [ ] Defina o `slug` do arquivo: minúsculas, sem acentos, palavras com hífen (`velocidade-media`).

## 2. Planejar (antes de escrever HTML)

Escreva em poucas linhas:

- [ ] Objetivos e duração estimada do tópico em períodos de 50 min; escolha justificada entre sequência longa com pausas e partes identificadas.
- [ ] Fenômeno ou pergunta de abertura, de preferência com aposta da turma.
- [ ] Duas concepções alternativas a enfrentar.
- [ ] Simulação ou ilustração principal.
- [ ] Exemplo resolvido e pergunta conceitual.

## 3. Escrever os slides

- [ ] `cp aulas/modelo-de-aula.html aulas/<serie>/<slug>.html` e ajuste os caminhos para `../../`.
- [ ] Use o roteiro de `01-didatica.md` por período. Um tópico pode exceder 50 min e 13 slides; indique partes, duração, pausas e retomadas, mantendo um conceito por slide.
- [ ] Use os componentes de `03-componentes.md`. Não invente classes CSS se já existe uma; se precisar de estilo novo e reutilizável, acrescente em `assets/css/aula.css`, na seção certa, com comentário.
- [ ] Título da página (`<title>`), barra inferior (`.tag`) e capa com o nome do tema.
- [ ] Todas as contas conferidas rodando o cálculo.

## 4. Ilustrar

- [ ] Pelo menos uma figura ou ícone que ajude a entender (não decorativa).
- [ ] SVG no estilo do site (`02-identidade-visual.md`). Ícones reutilizáveis vão para `assets/img/ilustracoes/`.

## 5. Materiais

- [ ] Crie `materiais/fontes/<slug_com_underline>.py` copiando um existente (`notacao_cientifica.py`).
- [ ] 10 questões em ordem crescente (7 objetivas, 3 discursivas), gabarito com resolução e critérios, conteúdo de quadro por bloco (campo opcional `QUADROS`) e, se houver atividade em grupo, `FICHA`.
- [ ] `python3 ferramentas/gerar_materiais.py materiais/fontes/<arquivo>.py`
- [ ] Abra os PDFs gerados e confira: cabeçalho, quebras de página e fórmulas.

## 6. Testar

- [ ] `python3 ferramentas/testar_aula.py aulas/<serie>/<slug>.html --fotos /tmp/fotos`
- [ ] Resultado precisa ser "tudo certo": sem erro de JavaScript, sem erro de LaTeX, sem pedido à internet e nenhum slide rolando no projetor.
- [ ] Olhe as capturas de cada slide (projetor e celular): nada cortado, sobreposto ou pequeno demais.

## 7. Revisar

- [ ] Passe pela lista de `08-checklist-revisao.md`.

## 8. Publicar

- [ ] Ligue a aula e os PDFs ao tópico: `python3 ferramentas/registrar_topico.py "<título exato do tópico>" <slug> <serie>`.
- [ ] Aumente o `?v=` dos arquivos comuns que você mudou (`07-publicacao.md`).
- [ ] Commit com mensagem em português descrevendo a aula e os materiais.

## Ferramentas

Instalação, uma vez só:

```
pip install playwright markdown
python3 -m playwright install chromium
```

| Comando | Para quê |
| --- | --- |
| `python3 ferramentas/testar_aula.py --todas` | Testa todas as aulas |
| `python3 ferramentas/testar_aula.py <aula.html> --fotos <pasta>` | Testa uma aula e salva capturas de cada slide |
| `python3 ferramentas/gerar_materiais.py <fonte.py>` | Gera lista, gabarito, quadro, ficha e a versão em Markdown |
| `python3 ferramentas/registrar_topico.py "<tópico>" <slug> <serie>` | Liga aula e PDFs ao tópico na página inicial |
| `python3 ferramentas/atualizar_versao.py` | Aumenta o `?v=` de todos os links |
