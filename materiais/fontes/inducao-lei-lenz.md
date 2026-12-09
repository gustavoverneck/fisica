# Conteúdo de quadro · Quadro 1 · Fluxo magnético e Lei de Faraday

## Indução eletromagnética

**Fluxo magnético ($\Phi$):** mede quantas linhas de campo magnético atravessam uma espira (uma volta de fio).

$$\Phi = B\,A\,\cos\theta$$

- $\Phi$: fluxo, em weber (Wb); $1\ \text{Wb} = 1\ \text{T}\cdot\text{m}^2$
- $B$: campo magnético, em tesla (T)
- $A$: área da espira, em m² (lembre: $1\ \text{cm}^2 = 10^{-4}\ \text{m}^2$)
- $\theta$: ângulo entre o campo e a reta perpendicular à espira

<svg viewBox="0 0 330 120" width="320" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><path d="M20 20V100" stroke="#999" stroke-width="1.2"/><path d="M34 20V100" stroke="#999" stroke-width="1.2"/><path d="M48 20V100" stroke="#999" stroke-width="1.2"/><path d="M62 20V100" stroke="#999" stroke-width="1.2"/><path d="M76 20V100" stroke="#999" stroke-width="1.2"/><path d="M130 20V100" stroke="#999" stroke-width="1.2"/><path d="M144 20V100" stroke="#999" stroke-width="1.2"/><path d="M158 20V100" stroke="#999" stroke-width="1.2"/><path d="M172 20V100" stroke="#999" stroke-width="1.2"/><path d="M186 20V100" stroke="#999" stroke-width="1.2"/><path d="M240 20V100" stroke="#999" stroke-width="1.2"/><path d="M254 20V100" stroke="#999" stroke-width="1.2"/><path d="M268 20V100" stroke="#999" stroke-width="1.2"/><path d="M282 20V100" stroke="#999" stroke-width="1.2"/><path d="M296 20V100" stroke="#999" stroke-width="1.2"/><ellipse cx="48" cy="60" rx="34" ry="10" fill="none" stroke="#111" stroke-width="3"/><ellipse cx="158" cy="60" rx="24" ry="22" fill="none" stroke="#111" stroke-width="3" transform="rotate(-50 158 60)"/><path d="M268 28V92" stroke="#111" stroke-width="4"/><text x="48" y="116" text-anchor="middle">de frente: máximo</text><text x="158" y="116" text-anchor="middle">inclinada</text><text x="268" y="116" text-anchor="middle">de lado: zero</text></svg>

**Lei de Faraday (1831):** aparece tensão (e corrente) numa bobina **somente quando o fluxo através dela varia**.

$$|\varepsilon| = N\,\frac{\Delta\Phi}{\Delta t}$$

- $\varepsilon$: tensão induzida média, em volt (V); $N$: número de voltas; $\Delta t$: tempo da variação, em s
- O fluxo varia se mudar o **campo** (ímã chegando ou saindo), a **área** ou o **ângulo** (espira girando).
- Variação mais **rápida** ou **mais voltas** → tensão maior. Ímã **parado**, mesmo dentro da bobina → tensão zero.


# Conteúdo de quadro · Quadro 2 · Lei de Lenz, exemplo e aplicações

## Lei de Lenz

**A corrente induzida tem sentido que se opõe à variação que a criou.** (O sinal de menos em $\varepsilon = -N\,\Delta\Phi/\Delta t$ indica isso.)

<svg viewBox="0 0 470 140" width="440" style="display:block;margin:4px auto" xmlns="http://www.w3.org/2000/svg" font-family="Archivo,Arial" font-size="12"><rect x="10" y="8" width="44" height="20" fill="none" stroke="#111" stroke-width="2"/><text x="21" y="23">S</text><text x="40" y="23">N</text><ellipse cx="120" cy="18" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="129" cy="18" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="138" cy="18" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="147" cy="18" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="156" cy="18" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><path d="M190 18a14 14 0 0 1 28 0z" fill="none" stroke="#111" stroke-width="2"/><rect x="10" y="56" width="44" height="20" fill="none" stroke="#111" stroke-width="2"/><text x="21" y="71">S</text><text x="40" y="71">N</text><ellipse cx="120" cy="66" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="129" cy="66" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="138" cy="66" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="147" cy="66" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="156" cy="66" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><path d="M190 66a14 14 0 0 1 28 0z" fill="none" stroke="#111" stroke-width="2"/><rect x="10" y="104" width="44" height="20" fill="none" stroke="#111" stroke-width="2"/><text x="21" y="119">S</text><text x="40" y="119">N</text><ellipse cx="120" cy="114" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="129" cy="114" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="138" cy="114" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="147" cy="114" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><ellipse cx="156" cy="114" rx="4" ry="14" fill="none" stroke="#111" stroke-width="2"/><path d="M190 114a14 14 0 0 1 28 0z" fill="none" stroke="#111" stroke-width="2"/><path d="M62 18H84M84 18l-6-4v8z" stroke="#111" stroke-width="2"/><text x="226" y="22">aproxima: ponteiro → · face N repele</text><path d="M204 66V54" stroke="#111" stroke-width="2"/><text x="226" y="70">parado: ponteiro no zero</text><path d="M84 114H62M62 114l6-4v8z" stroke="#111" stroke-width="2"/><text x="226" y="118">afasta: ponteiro ← · face S puxa</text><path d="M204 18l8-10M204 114l-8-10" stroke="#111" stroke-width="2"/></svg>

**Por quê?** Conservação da energia: se a corrente ajudasse o ímã, ele aceleraria sozinho e teríamos energia de graça. Para gerar corrente, é preciso fazer trabalho.

**Exemplo resolvido.** Bobina de 200 voltas, área 15 cm². O campo dentro dela vai de 0 a 0,20 T em 0,10 s. Tensão média?

1. Área: $A = 15 \times 10^{-4}\ \text{m}^2$
2. $\Delta\Phi = 0{,}20 \cdot 15 \times 10^{-4} = 3{,}0 \times 10^{-4}\ \text{Wb}$
3. $|\varepsilon| = 200 \cdot \dfrac{3{,}0 \times 10^{-4}}{0{,}10} = 0{,}60\ \text{V}$

**Atenção:** ímã parado não gera corrente · weber (fluxo) não é tesla (campo) · converta cm² para m².

**Onde aparece:** usinas (geradores), carregador sem fio, fogão de indução, freio magnético, transformador.


---
```
EEEFM Jesus Cristo Rei
Disciplina: Física  Turma: ________  Data: ___/___/____
Professor(a): Gustavo  Aluno(a): ________________________
```

# Lista de exercícios · Indução eletromagnética e Lei de Lenz

Habilidades: EM13CNT103FIS/ES · EM13CNT107 · EM13CNT309FIS/ES (3ª série · Integral · 3º tri)

**1.** Há corrente induzida numa bobina quando:

A) um ímã fica parado dentro dela.  
B) o fluxo magnético através dela varia.  
C) ela é de cobre.  
D) está perto de um ímã.  
E) está no escuro.  

**2.** A unidade de fluxo magnético no SI é:

A) tesla.  
B) weber.  
C) volt.  
D) ampère.  
E) ohm.  

**3.** O fluxo numa espira é zero quando:

A) ela está de frente para o campo.  
B) ela está de lado (paralela às linhas).  
C) o campo é forte.  
D) a área é grande.  
E) a espira é de cobre.  

**4.** Segundo a Lei de Lenz, a corrente induzida:

A) ajuda a variação do fluxo.  
B) se opõe à variação do fluxo.  
C) não tem sentido definido.  
D) é sempre nula.  
E) só existe em ímãs.  

**5.** Aproximar o polo norte de um ímã de uma bobina faz a face próxima da bobina virar:

A) polo norte, repelindo o ímã.  
B) polo sul, atraindo o ímã.  
C) neutra.  
D) polo norte, atraindo o ímã.  
E) carregada positivamente.  

**6.** Um ímã cai mais devagar num cano de alumínio porque:

A) o alumínio é atraído pelo ímã.  
B) correntes induzidas no cano freiam o ímã.  
C) o ar dentro do cano é mais denso.  
D) o cano é muito estreito.  
E) o ímã perde magnetismo.  

**7.** Qual equipamento NÃO depende de indução eletromagnética?

A) gerador de usina hidrelétrica.  
B) carregador de celular por indução.  
C) fogão de indução.  
D) lanterna de pilha com LED.  
E) transformador.  

**8.** Uma bobina de 200 voltas e área de 15 cm² tem o campo dentro dela variando de 0 a 0,20 T em 0,10 s. Calcule a tensão média induzida.

_Espaço para a resolução._

**9.** Uma bobina de 500 voltas e área de 20 cm² está num campo que cai de 0,40 T para 0,10 T em 0,05 s.

a) Calcule a tensão média induzida.

b) Se a queda durasse 0,10 s, o que aconteceria com a tensão?

_Espaço para a resolução._

**10.** Um colega diz: "se a corrente induzida ajudasse o ímã a entrar na bobina, teríamos energia de graça". Ele está certo? Explique com a Lei de Lenz.

_Espaço para a resolução._

---

# Gabarito e resolução · Indução eletromagnética e Lei de Lenz

**1.** **B.** Faraday.

**2.** **B.** Wb = T·m².

**3.** **B.** cos 90° = 0.

**4.** **B.** Conservação da energia.

**5.** **A.** Opõe-se à aproximação.

**6.** **B.** Lenz.

**7.** **D.** A pilha gera tensão por reação química.

**8.** $\Delta\Phi = 0{,}20 \cdot 15 \times 10^{-4} = 3{,}0 \times 10^{-4}$ Wb; $|\varepsilon| = 200 \cdot 3{,}0 \times 10^{-4}/0{,}10 = 0{,}60$ V.

**Critérios:** fluxo (40%); Faraday (40%); resultado (20%).

**9.** a) $\Delta\Phi = (0{,}40 - 0{,}10) \cdot 20 \times 10^{-4} = 6{,}0 \times 10^{-4}$ Wb; $|\varepsilon| = 500 \cdot 6{,}0 \times 10^{-4}/0{,}05 = 6{,}0$ V.

b) Cairia pela metade: 3,0 V.

**Critérios:** a) 70%; b) 30%.

**10.** Sim. Se a corrente ajudasse o movimento, o ímã aceleraria sozinho, gerando cada vez mais corrente sem gasto de energia, o que viola a conservação da energia. Por isso a corrente se opõe à variação, e é preciso fazer trabalho para gerar energia elétrica.

**Critérios:** oposição (50%); conservação da energia (50%).
