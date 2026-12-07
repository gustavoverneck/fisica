"""Plano de figuras da 3ª série (ferramentas/desenhos/ilustrar.py)."""
from figuras_3serie import FIG
PLANO = {
 '3-serie/ondas-sonoras': [('Mais forte também é mais agudo?', FIG['volume_altura']), ('Altura: grave ou agudo?', FIG['grave_agudo']),
                           ('Timbre: a forma também conta', FIG['timbre']), ('Duração: por quanto tempo soa?', FIG['duracao']),
                           ('Frequência, período e comprimento de onda', FIG['lambda'])],
 '3-serie/fenomenos-sonoros-doppler': [('A sirene precisa trocar de nota?', FIG['sirene']), ('Eco: o som vai e volta', FIG['eco']),
                           ('Por que a sala “embola” a fala?', FIG['reverberacao']), ('Interferência e batimentos', FIG['batimentos']),
                           ('Uma frequência pode favorecer a resposta', FIG['ressonancia']), ('Fonte móvel, observador parado', FIG['doppler_frentes'])],
}
