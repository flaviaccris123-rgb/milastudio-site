#!/usr/bin/env python3
"""Gera o site da Mila Studio (milastudio.com.br) em português e em inglês.

Uso:  python3 fonte/gerar_site.py
Saída: docs/index.html (pt), docs/en/index.html (en), docs/privacidade/ e docs/en/privacy/,
       docs/404.html, docs/sitemap.xml, docs/robots.txt e docs/CNAME.
A pasta docs/ é o que vai para o GitHub Pages. Textos e jogos ficam todos aqui neste arquivo.
"""
import json, os, html
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(os.path.dirname(AQUI), 'docs')
SITE = 'https://milastudio.com.br'

EMPRESA = {
    'razao': 'MILA STUDIO PRODUCAO E CONTEUDO DIGITAL LTDA',
    'fantasia': 'Mila Studio',
    'cnpj': '70.279.262/0001-12',
    'rua': 'Av. Carlos Gomes, 700, Sala 606, 5º andar',
    'bairro': 'Boa Vista',
    'cidade': 'Porto Alegre',
    'uf': 'RS',
    'cep': '90480-000',
    'email': 'contato@milastudio.com.br',
    'suporte': 'suporte@milastudio.com.br',
}
END = f"{EMPRESA['rua']}, {EMPRESA['bairro']}, {EMPRESA['cidade']}/{EMPRESA['uf']}, CEP {EMPRESA['cep']}"
MAPA = 'https://www.openstreetmap.org/search?query=' + 'Avenida%20Carlos%20Gomes%20700%20Porto%20Alegre'
RECEITA = 'https://solucoes.receita.fazenda.gov.br/servicos/cnpjreva/cnpjreva_solicitacao.asp'
MEP = 'https://milastudio.hotmart.host/master-edit-pro'

PRIV = {
    'calibre': 'https://sites.google.com/view/calibre-privacidade',
    'nebulix': 'https://sites.google.com/view/nebulix-privacidade',
}

REDES_MS = [('Instagram', 'https://www.instagram.com/milastudiobr/'), ('YouTube', 'https://www.youtube.com/@milastudiobr'),
            ('TikTok', 'https://www.tiktok.com/@milastudiobr'), ('X', 'https://x.com/milastudiobr')]
REDES_GAMES = [('Instagram', 'https://www.instagram.com/milagamesstudio/'), ('YouTube', 'https://www.youtube.com/@milagamesstudio'),
               ('TikTok', 'https://www.tiktok.com/@milagamesstudio')]
REDES_MC = [('Instagram', 'https://www.instagram.com/mastercreativebr/'), ('YouTube', 'https://www.youtube.com/@mastercreativebr'),
            ('Facebook', 'https://www.facebook.com/mastercreativebr'), ('Pinterest', 'https://www.pinterest.com/mastercreativebr/')]

# Jogos: (chave, número, status, cor, imagens, ícone, lojas, política)
# status: ar = nas lojas · breve = chegando · prod = em produção
JOGOS = [
    dict(k='calibre', n=1, st='ar', cor='#ff9b42', ic='calibre-icone.png', shots=[f'calibre-{i}.jpg' for i in range(1, 6)],
         lojas=[('apple', 'https://apps.apple.com/br/app/calibre-derrube-gigantes/id6826292330'),
                ('google', 'https://play.google.com/store/apps/details?id=com.mila.calibre')], priv=PRIV['calibre'], grande=True),
    dict(k='nebulix', n=2, st='breve', cor='#b06cff', ic='nebulix-icone.png', shots=[f'nebulix-{i}.jpg' for i in range(1, 6)], priv=PRIV['nebulix']),
    dict(k='robos', n=3, st='prod', cor='#4fb7ff', ic=None, shots=['robos-1.jpg', 'robos-2.jpg', 'robos-3.jpg']),
    dict(k='mare', n=4, st='prod', cor='#2ad4ff', ic='mare-icone.png', shots=[], mar=True),
    dict(k='sobrevive', n=5, st='prod', cor='#ff5ea8', ic=None, shots=['sobrevive-1.jpg', 'sobrevive-2.jpg']),
    dict(k='jogo6', n=6, st='prod', cor='#ffd166', ic=None, shots=['jogo6-1.jpg', 'jogo6-2.jpg']),
]

GALERIA = [
    ('jogo6-personagens.jpg', 'g_personagens'), ('sobrevive-rei.jpg', 'g_rei'), ('nebulix-3.jpg', 'g_mapa'),
    ('calibre-3.jpg', 'g_vulcao'), ('master-edit-pro.jpg', 'g_mascote'), ('robos-3.jpg', 'g_robos'),
    ('nebulix-1.jpg', 'g_dragao'), ('sobrevive-2.jpg', 'g_gosmas'), ('calibre-5.jpg', 'g_sombras'),
]

T = {
'pt': {
  'lang': 'pt-BR', 'og': 'pt_BR', 'base': '/', 'outra': '/en/', 'priv_url': '/privacidade/',
  'title': 'Mila Studio · Jogos, vídeos e ferramentas criativas',
  'desc': 'A Mila Studio (MILA STUDIO PRODUCAO E CONTEUDO DIGITAL LTDA, CNPJ 70.279.262/0001-12) cria jogos para celular, programas de criação de vídeo e conteúdo digital. Porto Alegre, Brasil.',
  'pular': 'Pular para o conteúdo',
  'm_jogos': 'Jogos', 'm_mep': 'Master Edit Pro', 'm_canal': 'Master Creative', 'm_empresa': 'Empresa', 'm_contato': 'Contato', 'm_menu': 'Abrir o menu',
  'h_kicker': 'Estúdio criativo brasileiro',
  'h1': 'Jogos, vídeos e <span class="grad">ferramentas criativas</span> feitos no Brasil.',
  'h_lead': 'A Mila Studio cria jogos para celular, programas que fazem vídeos e conteúdo digital, tudo produzido em casa, da ideia à loja.',
  'h_cta1': 'Ver nossos jogos', 'h_cta2': 'Fale com a gente', 'h_dica': 'Arraste o logo · toque para dar play',
  'faixa': ['Jogos para celular', 'App Store e Google Play', 'Programas de vídeo', 'Conteúdo digital', 'Porto Alegre · Brasil', 'Feito com carinho e código'],
  'p_kicker': 'O que fazemos', 'p_h2': 'Três frentes, um estúdio.',
  'p_lead': 'Da tela do celular ao seu feed: criamos o produto, a arte e a tecnologia por trás de cada um.',
  'pilares': [('🎮', 'Jogos para celular', 'Jogos de ação para iPhone e Android, com mundos, chefões e muita arte própria. Publicados na App Store e no Google Play.'),
              ('🎬', 'Programas de vídeo', 'O Master Edit Pro cria vídeos curtos narrados, desenhados e em 3D, e edita vídeos gravados, no Windows ou no Mac.'),
              ('📱', 'Conteúdo digital', 'O canal Master Creative publica vídeos curtos todos os dias, feitos com as nossas próprias ferramentas.')],
  'j_kicker': 'Nossos jogos', 'j_h2': 'Seis jogos, um universo.',
  'j_lead': 'Um já está nas lojas, outro chega em breve e quatro estão sendo feitos agora. Passe o dedo nas telas para ver mais.',
  'f_todos': 'Todos', 'f_ar': 'Nas lojas', 'f_breve': 'Em breve', 'f_prod': 'Em produção',
  'st_ar': 'Nas lojas', 'st_breve': 'Em breve', 'st_prod': 'Em produção',
  'loja_apple': ('Baixar na', 'App Store'), 'loja_google': ('Disponível no', 'Google Play'),
  'priv': 'Política de privacidade', 'jogo_n': 'Jogo',
  'jogos': {
    'calibre': ('Calibre: Derrube Gigantes', 'Ação e defesa', 'Uma horda de monstros gigantes marcha pela estrada até a sua barricada. Mire, evolua a arma e atravesse os portais x2 e x3 em 5 mundos com chefões.', ['5 mundos', 'Chefões', 'Joga sem internet', 'Controle de videogame']),
    'nebulix': ('Nebulix: Tiro Espacial', 'Corrida e tiro', 'Corra por uma pista neon no espaço, atire sem parar e vença chefões gigantes pelo mapa da galáxia.', ['Pista neon', 'Chefões', 'Mapa da galáxia']),
    'robos': ('Robôs × Invasores', 'Estratégia de multidão', 'Multiplique a sua tropa de robôs nos portais e defenda cada setor contra a invasão.', ['Setores', 'Portais multiplicadores']),
    'mare': ('Maré: O Submarino Herói', 'Aventura submarina', 'Pilote um pequeno submarino em mergulhos cheios de perigos e enfrente os chefões do fundo do mar.', ['Mergulhos', 'Chefões do mar']),
    'sobrevive': ('Sobrevive', 'Defesa de pista', 'Solte soldados, multiplique a tropa nas placas e segure a multidão de gosmas e os seus líderes. Nome provisório.', ['Gosmas', 'Placas x2 e +10']),
    'jogo6': ('Projeto 6', 'Batalha de multidões', 'Um projeto novo com canhão, portões que multiplicam a tropa e uma base inimiga para derrubar. O nome ainda é segredo.', ['Canhão', 'Portões', 'Chefões']),
  },
  'extras': {'mg_selo': 'Siga', 'mg_gen': 'Nosso selo de jogos', 'mg_txt': 'Todos os jogos do estúdio saem pelo selo Mila Games Studio. Siga para ver os próximos antes de todo mundo.',
             'cb_selo': 'Jogue agora', 'cb_gen': 'Mini-jogo no site', 'cb_h': 'Caça-bugs', 'cb_txt': 'Um joguinho de 30 segundos feito só para este site. Funciona no celular e no computador.', 'cb_btn': 'Jogar aqui'},
  'g_kicker': 'Bastidores', 'g_h2': 'Galeria de criações', 'g_lead': 'Personagens, mundos e telas dos nossos jogos e programas. Toque numa imagem para ampliar.',
  'g_personagens': 'Personagens do Projeto 6', 'g_rei': 'Rei Gosma · Sobrevive', 'g_mapa': 'Mapa da galáxia · Nebulix', 'g_vulcao': 'Mundo do vulcão · Calibre',
  'g_mascote': 'Mascote do Master Edit Pro', 'g_robos': 'Setor 30 · Robôs × Invasores', 'g_dragao': 'Chefão Dragão Estelar · Nebulix', 'g_gosmas': 'Gosmas de perto · Sobrevive', 'g_sombras': 'Reino das Sombras · Calibre',
  'g_fechar': 'Fechar',
  'a_kicker': 'Intervalo', 'a_h2': 'Caça-bugs', 'a_lead': 'Antes de um jogo chegar à loja, a gente caça os bugs. Agora é a sua vez: proteja o estúdio por 30 segundos.',
  'a_dicas': ['Toque nos bugs antes que cheguem ao centro.', 'Acertos seguidos multiplicam os pontos (até ×5).', 'O bug dourado vale 50.'],
  'a_pontos': 'Pontos', 'a_tempo': 'Tempo', 'a_vidas': 'Escudo', 'a_recorde': 'Recorde', 'a_jogar': 'Jogar agora', 'a_capa_h': 'Pronto para caçar?', 'a_capa_p': '30 segundos · 3 escudos',
  'arcade': {'recorde': 'Recorde novo!', 'perdeu': 'Os bugs venceram', 'acabou': 'Tempo esgotado!', 'fez': 'Você fez {n} pontos.', 'denovo': 'Jogar de novo'},
  'mep_kicker': 'Programa', 'mep_h2': 'Master Edit Pro',
  'mep_lead': 'O nosso programa para criar vídeos curtos sem ser editor. Você escolhe o estilo e ele monta o vídeo narrado, desenhado ou em 3D. Também edita os vídeos que você grava.',
  'mep_itens': ['Vídeos curtos prontos para Reels, TikTok e Shorts', 'Estilos desenhados, em 3D e com movimento', 'Edição de vídeo gravado', 'Funciona no Windows e no Mac'],
  'mep_n1': 'estilos de vídeo', 'mep_n2': 'sistemas: Windows e Mac', 'mep_cta': 'Conhecer o Master Edit Pro', 'mep_sup': 'Suporte a clientes:',
  'mep_req': 'Usa uma assinatura do Claude (Pro ou Max). Windows de 64 bits ou Mac com chip Apple.',
  'c_kicker': 'Conteúdo', 'c_h2': 'Master Creative',
  'c_lead': 'O nosso canal de vídeos curtos: as notícias do dia e os bastidores da criação de vídeos com inteligência artificial, todos os dias, feitos com o Master Edit Pro.',
  'c_feed': ['Notícia do dia', 'Por dentro da F1', 'Bastidores 3D', 'Antes e depois', 'Estilo desenhado', 'Em 30 segundos'],
  't_kicker': 'Nossa história', 't_h2': 'De um jogo a um estúdio.',
  'marcos': [('Outubro de 2026', 'O primeiro jogo', 'Começa a produção do Calibre, o primeiro jogo do estúdio.'),
             ('Novembro de 2026', 'Calibre na App Store', 'O Calibre: Derrube Gigantes é aprovado pela Apple e chega à App Store.'),
             ('23 de novembro de 2026', 'Nasce a Mila Studio', 'A empresa é registrada na Junta Comercial do Rio Grande do Sul, com sede em Porto Alegre.'),
             ('Novembro de 2026', 'Calibre no Google Play e Master Edit Pro à venda', 'O Calibre chega aos celulares Android e o Master Edit Pro começa a ser vendido.'),
             ('Próximo capítulo', 'Nebulix nas lojas', 'O segundo jogo do estúdio se prepara para chegar à App Store e ao Google Play.')],
  'e_kicker': 'A empresa', 'e_h2': 'Dados da empresa',
  'e_lead': 'A Mila Studio é uma sociedade limitada unipessoal brasileira, registrada no CNPJ abaixo.',
  'e_razao': 'Razão social', 'e_fantasia': 'Nome fantasia', 'e_cnpj': 'CNPJ', 'e_end': 'Sede', 'e_email': 'E-mail', 'e_pais': 'País',
  'e_pais_v': 'Brasil', 'e_copiar': 'Copiar', 'e_verificar': 'Consultar o CNPJ na Receita Federal', 'e_mapa': 'Ver no mapa', 'e_mapa_t': 'Nossa sede',
  'copiado': 'Copiado!',
  'pr_kicker': 'Privacidade', 'pr_h2': 'Políticas de privacidade',
  'pr_lead': 'Cada jogo tem a sua política. Este site não usa cookies nem rastreamento.',
  'pr_site': ('Este site', 'Sem cookies e sem rastreamento'), 'pr_jogo': 'Política do jogo',
  'ct_kicker': 'Contato', 'ct_h2': 'Vamos conversar?', 'ct_lead': 'Imprensa, parcerias, lojas e jogadores: escreva para a gente.',
  'ct_sup': 'Clientes do Master Edit Pro', 'ct_mapa': 'Endereço da sede',
  'r_sobre': 'Estúdio brasileiro de jogos para celular, programas de vídeo e conteúdo digital.',
  'r_prod': 'Produtos', 'r_empresa': 'Empresa', 'r_redes': 'Redes', 'r_ms': 'Mila Studio', 'r_mg': 'Mila Games Studio', 'r_mc': 'Master Creative',
  'r_dados': 'Dados da empresa', 'r_priv': 'Privacidade deste site', 'r_contato': 'Contato',
  'r_direitos': 'Todos os direitos reservados.',
  'lang_pt': 'PT', 'lang_en': 'EN',
},
'en': {
  'lang': 'en', 'og': 'en_US', 'base': '/en/', 'outra': '/', 'priv_url': '/en/privacy/',
  'title': 'Mila Studio · Games, videos and creative tools',
  'desc': 'Mila Studio (MILA STUDIO PRODUCAO E CONTEUDO DIGITAL LTDA, Brazilian company registration CNPJ 70.279.262/0001-12) makes mobile games, video creation software and digital content. Porto Alegre, Brazil.',
  'pular': 'Skip to content',
  'm_jogos': 'Games', 'm_mep': 'Master Edit Pro', 'm_canal': 'Master Creative', 'm_empresa': 'Company', 'm_contato': 'Contact', 'm_menu': 'Open the menu',
  'h_kicker': 'Creative studio from Brazil',
  'h1': 'Games, videos and <span class="grad">creative tools</span> made in Brazil.',
  'h_lead': 'Mila Studio makes mobile games, software that creates videos and digital content, all built in-house, from the first idea to the store.',
  'h_cta1': 'See our games', 'h_cta2': 'Get in touch', 'h_dica': 'Drag the logo · tap to press play',
  'faixa': ['Mobile games', 'App Store and Google Play', 'Video software', 'Digital content', 'Porto Alegre · Brazil', 'Made with care and code'],
  'p_kicker': 'What we do', 'p_h2': 'Three fronts, one studio.',
  'p_lead': 'From your phone screen to your feed: we build the product, the art and the technology behind each one.',
  'pilares': [('🎮', 'Mobile games', 'Action games for iPhone and Android, with worlds, bosses and lots of original art. Published on the App Store and Google Play.'),
              ('🎬', 'Video software', 'Master Edit Pro creates short narrated, hand-drawn and 3D videos, and edits recorded footage, on Windows or Mac.'),
              ('📱', 'Digital content', 'Our Master Creative channel posts short videos every day, made with our own tools.')],
  'j_kicker': 'Our games', 'j_h2': 'Six games, one universe.',
  'j_lead': 'One is already in the stores, one is coming soon and four are in production right now. Swipe the screens to see more.',
  'f_todos': 'All', 'f_ar': 'In stores', 'f_breve': 'Coming soon', 'f_prod': 'In production',
  'st_ar': 'In stores', 'st_breve': 'Coming soon', 'st_prod': 'In production',
  'loja_apple': ('Download on the', 'App Store'), 'loja_google': ('Get it on', 'Google Play'),
  'priv': 'Privacy policy', 'jogo_n': 'Game',
  'jogos': {
    'calibre': ('Calibre: Giant Takedown', 'Action and defense', 'A horde of giant monsters is marching toward your barricade. Aim, upgrade your gun and shoot through the x2 and x3 gates across 5 worlds with bosses.', ['5 worlds', 'Bosses', 'Plays offline', 'Controller support']),
    'nebulix': ('Nebulix', 'Runner shooter', 'Run along a neon track in space, keep shooting and beat giant bosses across the galaxy map.', ['Neon track', 'Bosses', 'Galaxy map']),
    'robos': ('Robots × Invaders', 'Crowd strategy', 'Multiply your robot squad through the gates and defend every sector from the invasion.', ['Sectors', 'Multiplier gates']),
    'mare': ('Maré: The Hero Submarine', 'Underwater adventure', 'Pilot a small submarine through dangerous dives and face the bosses of the deep sea.', ['Dives', 'Sea bosses']),
    'sobrevive': ('Sobrevive', 'Lane defense', 'Release soldiers, multiply your squad on the boards and hold back the slime horde and its leaders. Working title.', ['Slimes', 'x2 and +10 boards']),
    'jogo6': ('Project 6', 'Crowd battle', 'A new project with a cannon, gates that multiply your squad and an enemy base to bring down. The name is still a secret.', ['Cannon', 'Gates', 'Bosses']),
  },
  'extras': {'mg_selo': 'Follow', 'mg_gen': 'Our games label', 'mg_txt': 'Every studio game is released under the Mila Games Studio label. Follow us to see what is next before anyone else.',
             'cb_selo': 'Play now', 'cb_gen': 'Mini-game on this site', 'cb_h': 'Bug Hunt', 'cb_txt': 'A 30-second mini-game made just for this website. Works on phones and computers.', 'cb_btn': 'Play here'},
  'g_kicker': 'Behind the scenes', 'g_h2': 'Creations gallery', 'g_lead': 'Characters, worlds and screens from our games and software. Tap an image to zoom in.',
  'g_personagens': 'Project 6 characters', 'g_rei': 'Slime King · Sobrevive', 'g_mapa': 'Galaxy map · Nebulix', 'g_vulcao': 'Volcano world · Calibre',
  'g_mascote': 'Master Edit Pro mascot', 'g_robos': 'Sector 30 · Robots × Invaders', 'g_dragao': 'Star Dragon boss · Nebulix', 'g_gosmas': 'Slimes up close · Sobrevive', 'g_sombras': 'Shadow Realm · Calibre',
  'g_fechar': 'Close',
  'a_kicker': 'Break time', 'a_h2': 'Bug Hunt', 'a_lead': 'Before a game reaches the store, we hunt the bugs. Your turn: protect the studio for 30 seconds.',
  'a_dicas': ['Tap the bugs before they reach the center.', 'Hits in a row multiply your points (up to ×5).', 'The golden bug is worth 50.'],
  'a_pontos': 'Score', 'a_tempo': 'Time', 'a_vidas': 'Shield', 'a_recorde': 'Best', 'a_jogar': 'Play now', 'a_capa_h': 'Ready to hunt?', 'a_capa_p': '30 seconds · 3 shields',
  'arcade': {'recorde': 'New record!', 'perdeu': 'The bugs won', 'acabou': 'Time is up!', 'fez': 'You scored {n} points.', 'denovo': 'Play again'},
  'mep_kicker': 'Software', 'mep_h2': 'Master Edit Pro',
  'mep_lead': 'Our software for making short videos without being a video editor. Pick a style and it builds a narrated, hand-drawn or 3D video. It also edits the videos you record.',
  'mep_itens': ['Short videos ready for Reels, TikTok and Shorts', 'Hand-drawn, 3D and motion styles', 'Editing of recorded footage', 'Runs on Windows and Mac'],
  'mep_n1': 'video styles', 'mep_n2': 'systems: Windows and Mac', 'mep_cta': 'Discover Master Edit Pro (Portuguese)', 'mep_sup': 'Customer support:',
  'mep_req': 'Uses a Claude subscription (Pro or Max). 64-bit Windows or a Mac with Apple silicon.',
  'c_kicker': 'Content', 'c_h2': 'Master Creative',
  'c_lead': 'Our short-video channel: the news of the day and behind-the-scenes of AI video creation, every day, made with Master Edit Pro (in Portuguese).',
  'c_feed': ['News of the day', 'Inside F1', '3D behind the scenes', 'Before and after', 'Hand-drawn style', 'In 30 seconds'],
  't_kicker': 'Our story', 't_h2': 'From one game to a studio.',
  'marcos': [('October 2026', 'The first game', 'Production starts on Calibre, the studio’s first game.'),
             ('November 2026', 'Calibre on the App Store', 'Calibre: Giant Takedown is approved by Apple and lands on the App Store.'),
             ('November 23, 2026', 'Mila Studio is founded', 'The company is registered with the Commercial Registry of Rio Grande do Sul, headquartered in Porto Alegre.'),
             ('November 2026', 'Calibre on Google Play, Master Edit Pro on sale', 'Calibre reaches Android phones and Master Edit Pro goes on sale.'),
             ('Next chapter', 'Nebulix in the stores', 'The studio’s second game is getting ready for the App Store and Google Play.')],
  'e_kicker': 'The company', 'e_h2': 'Company information',
  'e_lead': 'Mila Studio is a Brazilian single-member limited liability company (SLU), registered under the CNPJ below.',
  'e_razao': 'Legal name', 'e_fantasia': 'Trade name', 'e_cnpj': 'CNPJ (tax ID)', 'e_end': 'Headquarters', 'e_email': 'Email', 'e_pais': 'Country',
  'e_pais_v': 'Brazil', 'e_copiar': 'Copy', 'e_verificar': 'Look up the CNPJ at Brazil’s Federal Revenue', 'e_mapa': 'View on map', 'e_mapa_t': 'Our headquarters',
  'copiado': 'Copied!',
  'pr_kicker': 'Privacy', 'pr_h2': 'Privacy policies',
  'pr_lead': 'Each game has its own policy. This website uses no cookies and no tracking.',
  'pr_site': ('This website', 'No cookies, no tracking'), 'pr_jogo': 'Game policy',
  'ct_kicker': 'Contact', 'ct_h2': 'Let’s talk?', 'ct_lead': 'Press, partners, stores and players: write to us.',
  'ct_sup': 'Master Edit Pro customers', 'ct_mapa': 'Headquarters address',
  'r_sobre': 'Brazilian studio of mobile games, video software and digital content.',
  'r_prod': 'Products', 'r_empresa': 'Company', 'r_redes': 'Social', 'r_ms': 'Mila Studio', 'r_mg': 'Mila Games Studio', 'r_mc': 'Master Creative',
  'r_dados': 'Company information', 'r_priv': 'Website privacy', 'r_contato': 'Contact',
  'r_direitos': 'All rights reserved.',
  'lang_pt': 'PT', 'lang_en': 'EN',
},
}

ICON_DOWN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v11m0 0l-4-4m4 4l4-4M5 19h14" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_ESCUDO = '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z" fill="none" stroke="currentColor" stroke-width="2"/></svg>'


def e(s):
    return html.escape(s, quote=True)


def cabeca(t, caminho, alt):
    """<head> comum. caminho = endereço desta página; alt = endereço da mesma página na outra língua."""
    pt_url, en_url = (caminho, alt) if t['lang'] == 'pt-BR' else (alt, caminho)
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<meta name="theme-color" content="#0a1430">
<meta name="facebook-domain-verification" content="qlglx41zpyw5dbtslpqgcjngxm5rmy">
<link rel="canonical" href="{SITE}{caminho}">
<link rel="alternate" hreflang="pt-BR" href="{SITE}{pt_url}">
<link rel="alternate" hreflang="en" href="{SITE}{en_url}">
<link rel="alternate" hreflang="x-default" href="{SITE}{pt_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mila Studio">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{SITE}{caminho}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg">
<meta property="og:locale" content="{t['og']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/assets/img/favicon-64.png">
<link rel="apple-touch-icon" href="/assets/img/favicon-180.png">
<link rel="preload" href="/assets/fonts/russo-one-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
'''


def nav(t, ancora=''):
    a = ancora  # nas páginas de texto, os links voltam para a página principal
    return f'''<a class="sr" href="#conteudo">{t['pular']}</a>
<div id="progress" aria-hidden="true"></div>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="{t['base']}"><img src="/assets/img/favicon-180.png" alt="" width="38" height="38">Mila Studio</a>
    <nav class="menu" id="menu" aria-label="Menu">
      <a href="{a}#jogos">{t['m_jogos']}</a>
      <a href="{a}#master-edit-pro">{t['m_mep']}</a>
      <a href="{a}#master-creative">{t['m_canal']}</a>
      <a href="{a}#empresa">{t['m_empresa']}</a>
      <a href="{a}#contato">{t['m_contato']}</a>
    </nav>
    <div class="lang" role="group" aria-label="Idioma / Language">
      <a href="{'/' if t['lang']=='pt-BR' else t['outra_pag']}" hreflang="pt" {'aria-current="true"' if t['lang']=='pt-BR' else ''}>{t['lang_pt']}</a>
      <a href="{t['outra_pag'] if t['lang']=='pt-BR' else '/en/'}" hreflang="en" {'aria-current="true"' if t['lang']=='en' else ''}>{t['lang_en']}</a>
    </div>
    <button class="burger" aria-controls="menu" aria-expanded="false" aria-label="{t['m_menu']}">☰</button>
  </div>
</header>
'''


def rodape(t):
    j = t['jogos']
    redes = lambda lista: ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in lista)
    ano = date.today().year
    return f'''<footer>
  <div class="wrap">
    <div class="cols">
      <div>
        <a class="brand" href="{t['base']}"><img src="/assets/img/favicon-180.png" alt="" width="38" height="38">Mila Studio</a>
        <p style="margin-top:14px;max-width:320px">{t['r_sobre']}</p>
        <p><a href="mailto:{EMPRESA['email']}">{EMPRESA['email']}</a></p>
      </div>
      <div><h4>{t['r_prod']}</h4><ul>
        <li><a href="{t['base']}#jogo-calibre">{e(j['calibre'][0])}</a></li>
        <li><a href="{t['base']}#jogo-nebulix">{e(j['nebulix'][0])}</a></li>
        <li><a href="{t['base']}#master-edit-pro">Master Edit Pro</a></li>
        <li><a href="{t['base']}#master-creative">Master Creative</a></li></ul></div>
      <div><h4>{t['r_empresa']}</h4><ul>
        <li><a href="{t['base']}#empresa">{t['r_dados']}</a></li>
        <li><a href="{t['base']}#privacidade">{t['pr_h2']}</a></li>
        <li><a href="{t['priv_url']}">{t['r_priv']}</a></li>
        <li><a href="{t['base']}#contato">{t['r_contato']}</a></li></ul></div>
      <div><h4>{t['r_redes']}</h4><ul>
        <li><b style="color:#cfdaf7">{t['r_ms']}</b></li>{redes(REDES_MS[:2])}
        <li style="margin-top:6px"><b style="color:#cfdaf7">{t['r_mg']}</b></li>{redes(REDES_GAMES[:2])}</ul></div>
    </div>
    <div class="legal">
      <span>© {ano} {EMPRESA['razao']} · CNPJ {EMPRESA['cnpj']} · {t['r_direitos']}</span>
      <span>{e(END)}</span>
    </div>
  </div>
</footer>
<div class="toast" role="status" aria-live="polite"></div>
'''


def card_jogo(t, j):
    nome, genero, texto, tags = t['jogos'][j['k']]
    st = j['st']
    st_txt = t['st_' + st]
    grande = ' grande' if j.get('grande') else ''
    if j['shots']:
        imgs = ''.join(f'<img src="/assets/img/{s}" alt="{e(nome)} – {i+1}" loading="lazy" decoding="async"{" class=on" if i == 0 else ""}>' for i, s in enumerate(j['shots']))
        pontos = ''.join(f'<button aria-label="{i+1}"{" class=on" if i == 0 else ""}></button>' for i in range(len(j['shots']))) if len(j['shots']) > 1 else ''
        palco = f'<div class="celular"><div class="tela">{imgs}</div></div><div class="pontos">{pontos}</div>'
    else:
        palco = f'<img class="arte-ic" src="/assets/img/{j["ic"]}" alt="{e(nome)}" loading="lazy">'
    topo_ic = f'<img src="/assets/img/{j["ic"]}" alt="" loading="lazy" width="54" height="54">' if j.get('ic') else ''
    lojas = ''
    for qual, url in j.get('lojas', []):
        a, b = t['loja_' + qual]
        lojas += f'<a class="loja" href="{url}" target="_blank" rel="noopener">{ICON_DOWN}<span><small>{a}</small>{b}</span></a>'
    priv = f'<a class="priv" href="{j["priv"]}" target="_blank" rel="noopener">{ICON_ESCUDO}{t["priv"]}</a>' if j.get('priv') else ''
    acoes = f'<div class="acoes">{lojas}{priv}</div>' if (lojas or priv) else ''
    tg = ''.join(f'<span>{e(x)}</span>' for x in tags)
    return f'''<article class="jogo{grande} rv" id="jogo-{j['k']}" data-st="{st}" style="--c:{j['cor']}">
  <div class="palco{' mar' if j.get('mar') else ''}">
    <span class="selo {'ar' if st == 'ar' else ''}"><i></i>{st_txt}</span><span class="numjogo">{t['jogo_n']} {j['n']:02d}</span>
    {palco}
  </div>
  <div class="info">
    <div class="topo">{topo_ic}<div><div class="gen">{e(genero)}</div><h3>{e(nome)}</h3></div></div>
    <p>{e(texto)}</p>
    <div class="tags">{tg}</div>
    {acoes}
  </div>
</article>'''


def cards_extras(t):
    """Cards que completam a grade: o selo Mila Games Studio e o atalho para o mini-jogo."""
    x = t['extras']
    redes = ''.join(f'<a class="priv" href="{u}" target="_blank" rel="noopener">{n} ↗</a>' for n, u in REDES_GAMES)
    return f'''<article class="jogo rv" data-st="extra" style="--c:#19f5c1">
  <div class="palco"><span class="selo"><i></i>{x['mg_selo']}</span>
    <img class="arte-ic" src="/assets/img/logo-mila-games.png" alt="Mila Games Studio" loading="lazy" style="width:52%"></div>
  <div class="info"><div class="topo"><div><div class="gen">{x['mg_gen']}</div><h3>Mila Games Studio</h3></div></div>
    <p>{x['mg_txt']}</p><div class="acoes">{redes}</div></div>
</article>
<article class="jogo rv" data-st="extra" style="--c:#ff6b5b">
  <a class="palco" href="#fliperama" aria-label="{x['cb_h']}" style="text-decoration:none">
    <span class="selo ar"><i></i>{x['cb_selo']}</span>
    <span class="bugzinhos" aria-hidden="true"><b>🐞</b><b>🐛</b><b>🪲</b><b>🐞</b><em>▶</em></span></a>
  <div class="info"><div class="topo"><div><div class="gen">{x['cb_gen']}</div><h3>{x['cb_h']}</h3></div></div>
    <p>{x['cb_txt']}</p><div class="acoes"><a class="btn sm coral" href="#fliperama">{x['cb_btn']}</a></div></div>
</article>'''


def pagina_principal(t):
    caminho, alt = t['base'], t['outra']
    t = dict(t, outra_pag=alt)
    j = t['jogos']
    faixa = ''.join(f'<span>{e(x)}</span>' for x in t['faixa'])
    pilares = ''.join(f'<div class="pilar rv d{i}"><span class="num">0{i+1}</span><div class="ic">{ic}</div><h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, (ic, h, p) in enumerate(t['pilares']))
    cards = '\n'.join(card_jogo(t, x) for x in JOGOS) + '\n' + cards_extras(t)
    galeria = ''.join(f'<figure class="rv" data-src="/assets/img/{f}" tabindex="0"><img src="/assets/img/{f}" alt="{e(t[k])}" loading="lazy" decoding="async"><figcaption>{e(t[k])}</figcaption></figure>' for f, k in GALERIA)
    dicas = ''.join(f'<li>{e(x)}</li>' for x in t['a_dicas'])
    mep_itens = ''.join(f'<li>{e(x)}</li>' for x in t['mep_itens'])
    cores_feed = ['linear-gradient(160deg,#ff6b5b,#7a1f4d)', 'linear-gradient(160deg,#19f5c1,#0b4a6b)', 'linear-gradient(160deg,#9b7bff,#24125e)',
                  'linear-gradient(160deg,#ffd166,#c2410c)', 'linear-gradient(160deg,#7cf7ff,#1d3a8a)', 'linear-gradient(160deg,#ff8fd1,#3b0d5c)']
    feed = ''.join(f'<div style="background:{c}"><span>{e(x)}</span></div>' for c, x in zip(cores_feed, t['c_feed']))
    redes_mc = ''.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in REDES_MC)
    marcos = ''.join(f'<div class="marco rv"><time>{e(a)}</time><h3>{e(b)}</h3><p>{e(c)}</p></div>' for a, b, c in t['marcos'])
    politicas = (f'<a class="politica rv" href="{PRIV["calibre"]}" target="_blank" rel="noopener"><img src="/assets/img/calibre-icone.png" alt=""><span><b>{e(j["calibre"][0])}</b><small>{t["pr_jogo"]}</small></span></a>'
                 f'<a class="politica rv d1" href="{PRIV["nebulix"]}" target="_blank" rel="noopener"><img src="/assets/img/nebulix-icone.png" alt=""><span><b>{e(j["nebulix"][0])}</b><small>{t["pr_jogo"]}</small></span></a>'
                 f'<a class="politica rv d2" href="{t["priv_url"]}"><span class="ico">🛡️</span><span><b>{t["pr_site"][0]}</b><small>{t["pr_site"][1]}</small></span></a>')
    txt = json.dumps({'arcade': t['arcade'], 'copiado': t['copiado']}, ensure_ascii=False)
    ld = json.dumps({
        '@context': 'https://schema.org', '@type': 'Organization', 'name': EMPRESA['fantasia'], 'legalName': EMPRESA['razao'],
        'url': SITE + '/', 'logo': SITE + '/assets/img/logo-mila-studio-512.png', 'email': EMPRESA['email'],
        'taxID': EMPRESA['cnpj'], 'foundingDate': '2026-11-23',
        'address': {'@type': 'PostalAddress', 'streetAddress': EMPRESA['rua'], 'addressLocality': EMPRESA['cidade'], 'addressRegion': EMPRESA['uf'],
                    'postalCode': EMPRESA['cep'], 'addressCountry': 'BR'},
        'sameAs': [u for _, u in REDES_MS + REDES_GAMES]}, ensure_ascii=False)
    return cabeca(t, caminho, alt) + f'''<script type="application/ld+json">{ld}</script>
</head>
<body>
{nav(t)}
<main id="conteudo">
<section class="hero" aria-labelledby="h1">
  <canvas id="cena" aria-hidden="true"></canvas>
  <div class="wrap">
    <div>
      <div class="kicker">{t['h_kicker']}</div>
      <h1 id="h1">{t['h1']}</h1>
      <p class="lead">{t['h_lead']}</p>
      <div class="ctas"><a class="btn" href="#jogos">{t['h_cta1']}</a><a class="btn ghost" href="#contato">{t['h_cta2']}</a></div>
    </div>
    <img class="fallback" src="/assets/img/logo-mila-studio-512.png" alt="Mila Studio" width="420" height="420">
  </div>
  <div class="dica3d" aria-hidden="true"><i></i>{t['h_dica']}</div>
  <a class="rolar" href="#o-que-fazemos" aria-label="{t['p_kicker']}"></a>
</section>

<div class="faixa" aria-hidden="true"><div>{faixa}{faixa}</div></div>

<section id="o-que-fazemos">
  <div class="wrap">
    <div class="secao-topo rv"><div><div class="kicker">{t['p_kicker']}</div><h2>{t['p_h2']}</h2></div><p class="lead">{t['p_lead']}</p></div>
    <div class="pilares">{pilares}</div>
  </div>
</section>

<section id="jogos">
  <div class="wrap">
    <div class="secao-topo rv">
      <div><div class="kicker">{t['j_kicker']}</div><h2>{t['j_h2']}</h2><p class="lead">{t['j_lead']}</p></div>
      <div class="filtros" role="group">
        <button data-f="todos" aria-pressed="true">{t['f_todos']}</button><button data-f="ar" aria-pressed="false">{t['f_ar']}</button>
        <button data-f="breve" aria-pressed="false">{t['f_breve']}</button><button data-f="prod" aria-pressed="false">{t['f_prod']}</button>
      </div>
    </div>
    <div class="jogos">
{cards}
    </div>
  </div>
</section>

<section id="galeria" style="padding-top:20px">
  <div class="wrap">
    <div class="secao-topo rv"><div><div class="kicker">{t['g_kicker']}</div><h2>{t['g_h2']}</h2></div><p class="lead">{t['g_lead']}</p></div>
    <div class="galeria">{galeria}</div>
  </div>
  <div class="lightbox" role="dialog" aria-modal="true"><button aria-label="{t['g_fechar']}">✕</button><img alt=""></div>
</section>

<section id="fliperama">
  <div class="wrap fliper">
    <div class="rv">
      <div class="kicker">{t['a_kicker']}</div><h2>{t['a_h2']}</h2>
      <p class="lead">{t['a_lead']}</p>
      <ul style="color:var(--muted);padding-left:20px">{dicas}</ul>
    </div>
    <div class="maquina rv d1">
      <div class="placar"><span>{t['a_pontos']}<b id="a-pontos">0</b></span><span>{t['a_tempo']}<b id="a-tempo">30</b></span><span>{t['a_vidas']}<b id="a-vidas">♥♥♥</b></span><span>{t['a_recorde']}<b id="a-recorde">0</b></span></div>
      <canvas id="arcade" width="800" height="600" tabindex="0" aria-label="{t['a_h2']}"></canvas>
      <div class="sobre-jogo" id="arcade-capa"><div><h3>{t['a_capa_h']}</h3><p>{t['a_capa_p']}</p><button class="btn coral" id="a-jogar">{t['a_jogar']}</button></div></div>
    </div>
  </div>
</section>

<section id="master-edit-pro">
  <div class="wrap">
    <div class="mep rv">
      <img class="mascote" src="/assets/img/master-edit-pro.jpg" alt="Master Edit Pro" width="330" height="330" loading="lazy">
      <div>
        <div class="kicker" style="color:#ffb35c">{t['mep_kicker']}</div>
        <h2>{t['mep_h2']}</h2>
        <p class="lead">{t['mep_lead']}</p>
        <div class="contador"><div><b data-n="28">28</b>{t['mep_n1']}</div><div><b data-n="2">2</b>{t['mep_n2']}</div></div>
        <ul>{mep_itens}</ul>
        <a class="btn" style="background:#ffb35c;box-shadow:0 10px 30px -10px rgba(255,179,92,.8)" href="{MEP}" target="_blank" rel="noopener">{t['mep_cta']} →</a>
        <p style="margin-top:20px;font-size:14px;color:var(--muted)">{t['mep_sup']} <a href="mailto:{EMPRESA['suporte']}">{EMPRESA['suporte']}</a><br><small>{t['mep_req']}</small></p>
      </div>
    </div>
  </div>
</section>

<section id="master-creative">
  <div class="wrap canal">
    <div class="rv">
      <div class="kicker" style="color:var(--violet)">{t['c_kicker']}</div><h2>{t['c_h2']}</h2>
      <p class="lead">{t['c_lead']}</p>
      <div class="redes">{redes_mc}</div>
    </div>
    <div class="feed rv d1" aria-hidden="true">{feed}</div>
  </div>
</section>

<section id="historia">
  <div class="wrap">
    <div class="secao-topo rv"><div><div class="kicker">{t['t_kicker']}</div><h2>{t['t_h2']}</h2></div></div>
    <div class="tempo">{marcos}</div>
  </div>
</section>

<section id="empresa">
  <div class="wrap">
    <div class="secao-topo rv"><div><div class="kicker">{t['e_kicker']}</div><h2>{t['e_h2']}</h2></div><p class="lead">{t['e_lead']}</p></div>
    <div class="empresa">
      <div class="ficha rv"><dl>
        <div class="l"><dt>{t['e_razao']}</dt><dd>{EMPRESA['razao']}</dd><button class="copiar" data-copiar="{EMPRESA['razao']}">{t['e_copiar']}</button></div>
        <div class="l"><dt>{t['e_fantasia']}</dt><dd>{EMPRESA['fantasia']}</dd><span></span></div>
        <div class="l"><dt>{t['e_cnpj']}</dt><dd>{EMPRESA['cnpj']}<br><a href="{RECEITA}" target="_blank" rel="noopener" style="font-size:13px">{t['e_verificar']} ↗</a></dd><button class="copiar" data-copiar="{EMPRESA['cnpj']}">{t['e_copiar']}</button></div>
        <div class="l"><dt>{t['e_end']}</dt><dd>{e(END)}</dd><button class="copiar" data-copiar="{e(END)}">{t['e_copiar']}</button></div>
        <div class="l"><dt>{t['e_email']}</dt><dd><a href="mailto:{EMPRESA['email']}">{EMPRESA['email']}</a></dd><button class="copiar" data-copiar="{EMPRESA['email']}">{t['e_copiar']}</button></div>
        <div class="l"><dt>{t['e_pais']}</dt><dd>{t['e_pais_v']}</dd><span></span></div>
      </dl></div>
      <div class="mapa rv d1">
        <svg class="ruas" viewBox="0 0 400 320" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
          <g stroke="#2a3f7d" stroke-width="10" fill="none" stroke-linecap="round"><path d="M-20 90 L420 150"/><path d="M60 -20 L230 340"/><path d="M-20 250 L420 210"/><path d="M330 -20 L300 340"/></g>
          <g stroke="#1d2f62" stroke-width="5" fill="none"><path d="M-20 40 L420 70"/><path d="M140 -20 L110 340"/><path d="M-20 190 L420 180"/><path d="M260 -20 L380 340"/></g>
          <path d="M150 60 Q200 120 250 110 T330 160" stroke="#19f5c1" stroke-width="3" fill="none" stroke-dasharray="6 8" opacity=".7"/>
        </svg>
        <span class="onda" aria-hidden="true"></span><span class="pino" aria-hidden="true"></span>
        <div class="end"><p><b>{t['e_mapa_t']}</b><br>{e(END)}</p><a class="btn sm ghost" href="{MAPA}" target="_blank" rel="noopener">{t['e_mapa']} ↗</a></div>
      </div>
    </div>
  </div>
</section>

<section id="privacidade" style="padding-top:20px">
  <div class="wrap">
    <div class="secao-topo rv"><div><div class="kicker">{t['pr_kicker']}</div><h2>{t['pr_h2']}</h2></div><p class="lead">{t['pr_lead']}</p></div>
    <div class="politicas">{politicas}</div>
  </div>
</section>

<section id="contato">
  <div class="wrap">
    <div class="contato rv">
      <div class="kicker">{t['ct_kicker']}</div>
      <h2>{t['ct_h2']}</h2>
      <p class="lead" style="margin-inline:auto">{t['ct_lead']}</p>
      <a class="email" href="mailto:{EMPRESA['email']}">{EMPRESA['email']}</a>
      <div class="linhas">
        <button class="btn" data-copiar="{EMPRESA['email']}">{t['e_copiar']} e-mail</button>
        <a class="btn ghost" href="mailto:{EMPRESA['suporte']}">{t['ct_sup']}: {EMPRESA['suporte']}</a>
      </div>
      <p style="margin-top:28px;color:var(--muted);font-size:15px">{t['ct_mapa']}: {e(END)}</p>
    </div>
  </div>
</section>
</main>
{rodape(t)}
<script id="txt" type="application/json">{txt}</script>
<script src="/assets/site.js" defer></script>
<script src="/assets/arcade.js" defer></script>
<script type="module" src="/assets/hero3d.js"></script>
</body>
</html>
'''


PRIV_TXT = {
    'pt': ('Privacidade deste site', 'Última atualização: 7 de dezembro de 2026', [
        ('Quem somos', f'Este site é da {EMPRESA["razao"]} (Mila Studio), CNPJ {EMPRESA["cnpj"]}, com sede em {END}.'),
        ('O que coletamos', 'Nada. Este site não tem cadastro, formulário, cookies, publicidade, ferramentas de análise nem rastreamento. Não pedimos e não guardamos dados pessoais.'),
        ('O que fica no seu aparelho', 'O site guarda só duas coisas no seu próprio navegador (armazenamento local): a língua escolhida e o seu recorde no mini-jogo Caça-bugs. Isso nunca sai do seu aparelho e você pode apagar limpando os dados do site no navegador.'),
        ('Hospedagem', 'O site é hospedado pelo GitHub Pages. Como qualquer servidor da internet, ele pode registrar dados técnicos de acesso (como o endereço IP) para segurança e funcionamento, conforme a política de privacidade do GitHub.'),
        ('Links para outros sites', 'Os links para a App Store, o Google Play, a página de vendas do Master Edit Pro e as nossas redes sociais levam a sites com as suas próprias políticas.'),
        ('Nossos jogos', f'Cada jogo tem a sua política: Calibre ({PRIV["calibre"]}) e Nebulix ({PRIV["nebulix"]}).'),
        ('Seus direitos (LGPD)', f'Qualquer dúvida ou pedido sobre dados pessoais: {EMPRESA["email"]}.'),
    ]),
    'en': ('Website privacy', 'Last updated: December 7, 2026', [
        ('Who we are', f'This website belongs to {EMPRESA["razao"]} (Mila Studio), Brazilian company registration (CNPJ) {EMPRESA["cnpj"]}, headquartered at {END}, Brazil.'),
        ('What we collect', 'Nothing. This website has no sign-up, forms, cookies, ads, analytics or tracking. We do not ask for or store personal data.'),
        ('What stays on your device', 'The website stores only two things in your own browser (local storage): your language choice and your best score in the Bug Hunt mini-game. This never leaves your device and you can delete it by clearing the site data in your browser.'),
        ('Hosting', 'The website is hosted on GitHub Pages. Like any web server, it may log technical access data (such as IP addresses) for security and operation, under GitHub’s privacy statement.'),
        ('Links to other sites', 'Links to the App Store, Google Play, the Master Edit Pro sales page and our social networks lead to sites with their own policies.'),
        ('Our games', f'Each game has its own policy: Calibre ({PRIV["calibre"]}) and Nebulix ({PRIV["nebulix"]}).'),
        ('Your rights (LGPD / GDPR)', f'Any question or request about personal data: {EMPRESA["email"]}.'),
    ]),
}


def pagina_privacidade(lang):
    t = dict(T[lang])
    caminho = '/privacidade/' if lang == 'pt' else '/en/privacy/'
    alt = '/en/privacy/' if lang == 'pt' else '/privacidade/'
    t['outra_pag'] = alt
    titulo, data, blocos = PRIV_TXT[lang]
    t['title'] = f'{titulo} · Mila Studio'
    corpo = ''.join(f'<h2>{e(h)}</h2><p>{e(p)}</p>' for h, p in blocos)
    return cabeca(t, caminho, alt) + f'''</head>
<body>
{nav(t, t['base'])}
<main id="conteudo" class="doc"><div class="wrap">
<div class="kicker">Mila Studio</div><h1>{titulo}</h1><p style="color:var(--muted)">{data}</p>
{corpo}
<p style="margin-top:40px"><a class="btn ghost" href="{t['base']}">← Mila Studio</a></p>
</div></main>
{rodape(t)}
<script src="/assets/site.js" defer></script>
</body></html>
'''


def pagina_404():
    t = dict(T['pt'], outra_pag='/en/', title='Página não encontrada · Mila Studio')
    return cabeca(t, '/404.html', '/en/') + f'''<meta name="robots" content="noindex"></head>
<body>{nav(t, '/')}
<main id="conteudo" class="doc" style="text-align:center"><div class="wrap">
<h1 style="font-size:120px" class="grad">404</h1><h2>Página não encontrada · Page not found</h2>
<p style="margin-top:30px"><a class="btn" href="/">Voltar ao início</a> <a class="btn ghost" href="/en/">Back to home</a></p>
</div></main>{rodape(t)}<script src="/assets/site.js" defer></script></body></html>
'''


def grava(rel, txt):
    p = os.path.join(DOCS, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(txt)
    print('ok', rel)


if __name__ == '__main__':
    grava('index.html', pagina_principal(T['pt']))
    grava('en/index.html', pagina_principal(T['en']))
    grava('privacidade/index.html', pagina_privacidade('pt'))
    grava('en/privacy/index.html', pagina_privacidade('en'))
    grava('404.html', pagina_404())
    grava('CNAME', 'milastudio.com.br\n')
    grava('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    hoje = date.today().isoformat()
    urls = ''.join(f'<url><loc>{SITE}{u}</loc><lastmod>{hoje}</lastmod></url>' for u in ['/', '/en/', '/privacidade/', '/en/privacy/'])
    grava('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    grava('.nojekyll', '')
