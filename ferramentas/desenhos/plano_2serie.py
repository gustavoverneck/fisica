"""Plano de figuras da 2ª série (ferramentas/desenhos/ilustrar.py)."""
from figuras_2serie import FIG
PLANO = {
 '2-serie/temperatura-escalas': [('Previsão: metal e madeira', FIG['metal_madeira']), ('Temperatura não é quantidade de energia', FIG['copo_piscina']), ('Três números para o mesmo estado', FIG['tres_escalas'])],
 '2-serie/dilatacao-termica': [('Uma folga pode ser necessária', FIG['trilho_folga']), ('A água tem uma exceção importante', FIG['lago_4c'])],
 '2-serie/propagacao-calor': [('Uma garrafa pode frear trocas de energia?', FIG['garrafa']), ('Três mecanismos podem atuar juntos', FIG['tres_mecanismos'])],
 '2-serie/calor-sensivel': [('Mesma energia, mesma temperatura?', FIG['areia_agua']), ('Calor específico e capacidade térmica', FIG['duas_panelas'])],
 '2-serie/calor-latente-fases': [('Aquecer sempre aumenta a temperatura?', FIG['gelo_patamar']), ('A mesma substância, organizações diferentes', FIG['estados']),
                                 ('Ebulição depende da pressão', FIG['pressao_ebulicao']), ('Evaporar e ferver não são a mesma cena', FIG['evaporar_ferver'])],
 '2-serie/estudo-gases': [('Um gás quente sempre ocupa mais volume?', FIG['balao_sol']),
                          ('O que significa pressão?', FIG['pressao_choques']), ('Compare os três caminhos', FIG['tres_caminhos'])],
 '2-serie/termodinamica': [('Rendimento mede uma fração da entrada', FIG['maquina']), ('Expansão livre: Q = 0 não implica ΔS = 0', FIG['expansao_livre']), ('Receber calor sempre aumenta U?', FIG['gas_q_w'])],
 '2-serie/modelos-planetarios': [('Copérnico e Tycho: onde fica a Terra?', FIG['tres_modelos']), ('O telescópio mudou as perguntas', FIG['telescopio_jupiter'])],
}
