"""Figuras inseridas nas aulas da 1ª série escritas à mão (rode da raiz). Idempotente: não repete slides já ilustrados."""
import sys,pathlib
sys.path.insert(0,'ferramentas'); sys.path.insert(0,'aulas/fontes')
from inserir_figura import inserir
from figuras_1serie import FIG
plano={'notacao-cientifica':[('Conceito','nc_passos','esq'),('Operações','nc_soma','esq'),('Ordem de grandeza','og_escala','esq')],

'fake-news-ciencia':[('Exemplo: a Muralha da China vista da Lua','terra_lua','esq','p')],
'referencial-repouso-movimento':[('Trajetória','trem_bola','esq','p'),('Ponto material e corpo extenso',('ponto_mapa','corpo_garagem'),'cartoes')],
'velocidade-media':[('Previsão','viagem','lado'),('Unidades','kmh_ms','esq')],
'movimento-uniforme':[('Previsão da turma','mu_volta','lado','p larga'),('Conceito de MU','mu_marcas','lado'),('Função horária','mu_s0','esq')],
'aceleracao-muv':[('Previsão da turma','muv_previsao','lado'),('Relação de Torricelli','torricelli','lado')]}
for aula,itens in plano.items():
    p=pathlib.Path(f'aulas/1-serie/{aula}.html'); h=p.read_text()
    for it in itens:
        rot,k,modo=it[:3]; cl=it[3] if len(it)>3 else ''
        svg=[FIG[x] for x in k] if isinstance(k,tuple) else FIG[k]
        h=inserir(h,rot,svg,modo,cl)
    p.write_text(h); print('ok',aula)
