# Portuguese texts of the Tapkasa landing pages, European Portuguese like the app itself (telemóvel, ecrã).
# Facts follow tapkasa/README.md and the app texts (version 1.0.8). No prices, Tapkasa is not certified invoicing
# software and issues no invoices. No long dashes.

T = dict(
    html_lang='pt-PT', hreflang='pt', og_locale='pt_PT', name='Português', currency='EUR',
    gp_badge='badge-googleplay-en.png', as_alt='Descarregar na App Store', gp_alt='Disponível no Google Play',
    brand_sub='A caixa de bolso', menu='Idioma',
    try_btn='Experimentar no navegador',
    qr_alt='Código QR para descarregar a app Tapkasa',
    qr_text='Aponte a câmara do telemóvel para o código e descarregue a Tapkasa.',
    note='Grátis até 10 contas pagas por dia. Sem registo.',
    sticky='A caixa de bolso',
    ld_desc='Uma caixa simples no telemóvel para bancas de feira, mercados de Natal, festas da escola e '
            'associações. Calcula o troco, numera os pedidos, gere cauções de copos e funciona sem internet e '
            'sem conta.',
    offer='Grátis até 10 contas pagas por dia. A Tapkasa Pro é uma subscrição na app (mensal ou anual).',
    h_how='Como funciona',
    how=[
        ('Escreva o menu', 'Cada artigo tem nome, preço e cor. São uns minutos em casa, ou comece pelo menu de '
                           'exemplo.'),
        ('Toque nos cartões', 'Um toque junta uma unidade, um toque longo retira-a. Em baixo vê sempre quanto o '
                              'cliente tem de pagar.'),
        ('Dinheiro ou cartão', 'Em dinheiro, a Tapkasa calcula o troco. O cartão passa no seu próprio terminal e na '
                               'Tapkasa apenas assinala o pagamento.'),
    ],
    h_feat='O que a Tapkasa faz',
    feats=[
        ('Troco sem contas de cabeça', 'Toca na nota que recebeu e vê quanto devolver.'),
        ('Fila de pedidos numerados', 'Cada conta paga recebe um número e espera na fila até a marcar como '
                                      'entregue.'),
        ('Caixa e balcão em dois telemóveis', 'O segundo dispositivo mostra os pedidos e pode lê-los em voz alta. A '
                                              'ligação entre dispositivos faz parte da Tapkasa Pro.'),
        ('Funciona sem rede', 'Tudo corre no telemóvel. Dois iPhones ou dois telemóveis Android ligam-se mesmo sem '
                              'internet.'),
        ('Cauções', 'A caução do copo ou da caneca e a sua devolução são artigos à parte, separados das vendas no '
                    'resumo.'),
        ('Os dados ficam consigo', 'Não precisa de conta. Guarda uma cópia de segurança num ficheiro, onde quiser, '
                                   'ou inicia sessão e os seus dispositivos ficam sincronizados.'),
    ],
    h_shots='Como é a Tapkasa',
    shot_alts=['Ecrã de venda da Tapkasa: cartões coloridos dos artigos com os preços e o valor a pagar',
               'Fila de pedidos numerados no segundo telemóvel',
               'Cálculo do troco e, por trás, o resumo de vendas do dia'],
    h_not='O que a Tapkasa não é',
    nots=[
        'Não é um programa de faturação certificado pela Autoridade Tributária e não comunica nada às Finanças. O '
        'resumo de vendas não é uma fatura nem um talão.',
        'Não processa pagamentos com cartão. O cartão passa no seu próprio terminal e a Tapkasa só regista a venda.',
        'Não imprime talões nem senhas.',
    ],
    not_p='Serve onde não há obrigação de usar um programa de faturação certificado, ou como ajuda ao lado dele. '
          'Confirme as suas obrigações com o seu contabilista.',
    h_price='Quanto custa',
    price=[
        'Grátis: todo o menu, os resumos, as cauções e a cópia de segurança num dispositivo, com 10 contas pagas por '
        'dia. Uma conta que só devolve uma caução não conta para o limite.',
        'Tapkasa Pro: contas ilimitadas e ligação entre a caixa e o balcão. É uma subscrição mensal ou anual através '
        'da App Store ou do Google Play, com 14 dias de experiência grátis para novos subscritores. O preço na sua '
        'moeda aparece na app antes da compra e pode cancelar quando quiser nas definições da loja.',
        'Para uma banca basta uma subscrição: o segundo telemóvel liga-se gratuitamente ao dispositivo com a '
        'Tapkasa Pro.',
    ],
    h_faq='Perguntas frequentes',
    faq=[
        ('A Tapkasa é grátis?',
         'Sim, até 10 contas pagas por dia num dispositivo. As contas ilimitadas e a ligação de dois dispositivos '
         'pedem a subscrição Tapkasa Pro, que os novos subscritores podem experimentar grátis durante 14 dias.'),
        ('É uma caixa registadora certificada?',
         'Não. A Tapkasa conta e regista as vendas, mas não é um programa de faturação certificado, não comunica '
         'dados às Finanças e não emite faturas nem talões.'),
        ('Onde ficam os meus dados?',
         'No seu dispositivo. A Tapkasa funciona sem conta: pode guardar uma cópia de segurança num ficheiro e '
         'carregá-la num telemóvel novo. Se iniciar sessão, o que é opcional, os dados ficam também guardados nos '
         'nossos servidores na UE, para que os seus dispositivos fiquem sincronizados.'),
        ('Em que línguas e moedas funciona?',
         'Em nove línguas (português, inglês, espanhol, francês, alemão, italiano, polaco, checo e eslovaco) e em '
         '33 moedas, incluindo o euro e o real.'),
    ],
    cta_h='Experimente a Tapkasa antes do evento',
    h_more='Mais guias',
    f_support='Apoio', f_privacy='Privacidade', f_terms='Termos', f_app='Abrir a Tapkasa no navegador',
    f_langs='Idiomas', f_operator='Operador',
    pages=dict(
        stall=dict(
            path='pt/', card='Caixa para banca de feira',
            title='Caixa para banca de feira no telemóvel, sem rede | Tapkasa',
            desc='Uma caixa simples para a sua banca, no telemóvel: cartões coloridos, troco calculado, pedidos '
                 'numerados num segundo telemóvel e cauções de copos. Funciona sem internet e sem registo.',
            h1='A caixa da sua banca cabe no bolso',
            eyebrow='Para iPhone, Android e navegador',
            lede='Escreve o menu, toca nos cartões coloridos e a Tapkasa faz as contas: quanto cobrar, quanto dar '
                 'de troco e quanto vendeu hoje. Sem registo, sem equipamento e sem internet.',
            sections=[
                ('Como é na banca',
                 '<p>Um cliente pede duas bifanas e uma sopa. Toca duas vezes na bifana, uma vez na sopa e o valor '
                 'aparece em baixo. Ele entrega uma nota de 20, toca em 20 e a Tapkasa mostra o troco. São uns '
                 'segundos e ninguém faz contas de cabeça, nem quem está na banca pela primeira vez.</p>'),
                ('Dois telemóveis: caixa e balcão',
                 '<p>Quando se forma fila, um telemóvel cobra e o outro mostra os pedidos com o número. No balcão '
                 'assinala o que está pronto e os pedidos novos podem ser lidos em voz alta, sem olhar para o ecrã '
                 'com as mãos ocupadas. Dois iPhones ou dois telemóveis Android ligam-se diretamente, sem internet. '
                 'Um iPhone com um Android precisa de ligação.</p>'),
                ('A caução do copo',
                 '<p>O botão «+ Adicionar caução» cria dois artigos: Caução e Devolução caução. O copo devolvido é '
                 'descontado da conta e no resumo as cauções recebidas e devolvidas aparecem à parte, sem se '
                 'misturarem com as vendas.</p>'),
                ('À noite sabe quanto fez',
                 '<p>O resumo mostra o total vendido, dinheiro e cartão em separado e as unidades vendidas de cada '
                 'artigo. Pode guardar o resumo de vendas em PDF, por exemplo para o contabilista.</p>'),
            ],
            faq=[
                ('É preciso ligação à internet?',
                 'Não. A venda, os resumos e a cópia de segurança funcionam no telemóvel. A internet só é precisa '
                 'para descarregar a app, comprar a Tapkasa Pro e ligar um iPhone a um Android.'),
                ('Um ajudante ou voluntário consegue usá-la?',
                 'Sim. Uma venda é um toque num cartão colorido e a escolha Dinheiro ou Cartão. Um artigo '
                 'adicionado por engano sai com um toque longo.'),
            ],
        ),
        xmas=dict(
            path='pt/mercado-de-natal/', card='Caixa para mercado de Natal',
            title='Caixa para mercado de Natal: caução do copo e troco | Tapkasa',
            desc='Uma caixa no telemóvel para o mercado de Natal: cada artigo com um toque, caução do copo ou da '
                 'caneca, troco calculado. Funciona sem rede e sem registo, 10 contas por dia grátis.',
            h1='Uma caixa para o mercado de Natal: bebidas quentes, doces e caução do copo',
            eyebrow='Mercados de Natal e feiras de artesanato',
            lede='A praça está cheia, a rede não aguenta e há fila à frente da banca. A Tapkasa funciona no '
                 'telemóvel sem internet, calcula o troco e controla as cauções dos copos. Fica pronta em poucos '
                 'minutos.',
            sections=[
                ('A caução do copo sem confusões',
                 '<p>No Menu toque em «+ Adicionar caução» e escreva o valor, por exemplo 1 €. A Tapkasa cria dois '
                 'artigos: Caução e Devolução caução. Com a bebida junta a caução, quando o copo volta toca na '
                 'devolução e o valor é descontado da conta. Se o cliente só devolve o copo, a Tapkasa mostra '
                 'quanto lhe entregar.</p>'
                 '<p>No resumo, as cauções recebidas e devolvidas ficam à parte. À noite sabe quantos copos ainda '
                 'andam fora e qual foi a venda real.</p>'),
                ('Quando a rede cai na praça',
                 '<p>A venda, o troco e o resumo correm no próprio telemóvel. A Tapkasa não inicia sessão em lado '
                 'nenhum nem verifica nada online: uma rede saturada ou os dados esgotados não o param em plena '
                 'hora de ponta.</p>'),
                ('Artesanato e preços avulsos',
                 '<p>Guarde os artigos habituais como cartões coloridos. Para uma peça única que não está no menu, '
                 'toque em «+ Outro valor», escreva o preço e continue. No fim do dia o resumo mostra o que se '
                 'vendeu e quantas unidades.</p>'),
                ('Dicas para os dias frios',
                 '<ul><li>Arredonde os preços para dar o troco com facilidade: 3, 4, 5 €.</li>'
                 '<li>Prepare o menu em casa e ponha em cima o que mais se vende.</li>'
                 '<li>Leve uma powerbank. O ecrã fica ligado durante a venda e com o frio a bateria dura '
                 'menos.</li>'
                 '<li>Guarde uma cópia de segurança num ficheiro antes do primeiro dia de mercado.</li></ul>'),
            ],
            faq=[
                ('A devolução da caução conta para o limite gratuito diário?',
                 'Não. Uma conta que só devolve uma caução não conta para as 10 contas pagas por dia.'),
                ('A versão gratuita chega para um mercado de Natal?',
                 'Para uma banca pequena com poucas vendas por dia, sim. Para um mercado com muito movimento '
                 'compensa a Tapkasa Pro: os novos subscritores têm 14 dias grátis, o que cobre dois fins de '
                 'semana. A Tapkasa avisa com antecedência quando o limite se aproxima.'),
            ],
        ),
        club=dict(
            path='pt/festa-da-escola/', card='Caixa para festa da escola e associação',
            title='Caixa para festa da escola, arraial e associação | Tapkasa',
            desc='Uma caixa no telemóvel para a festa da escola, o arraial ou o bar da associação: os voluntários '
                 'tocam nos artigos, o troco é calculado e o tesoureiro recebe o total em PDF. Sem registo.',
            h1='Uma caixa para a festa da escola e o bar da associação',
            eyebrow='Festas da escola, arraiais, coletividades, quermesses',
            lede='Os voluntários revezam-se no bar e à noite o tesoureiro quer saber quanto entrou. A Tapkasa '
                 'guarda os preços, calcula o troco e soma a receita num telemóvel. Sem registo e sem formação.',
            sections=[
                ('Qualquer voluntário sabe usar',
                 '<p>Os artigos são cartões grandes e coloridos: ninguém procura numa lista nem faz contas de '
                 'cabeça. Toca-se no que o cliente pede, escolhe-se Dinheiro ou Cartão e, em dinheiro, o ecrã '
                 'mostra o troco. Para trocar de turno basta passar o telemóvel.</p>'),
                ('À noite, um total exato para o tesoureiro',
                 '<p>O resumo mostra o total vendido, dinheiro e cartão em separado e quantas unidades se venderam. '
                 'Envie-o em PDF ao tesoureiro ou à direção. Depois da festa escolha «Fechar evento»: a receita '
                 'passa para o arquivo e da próxima vez começa do zero.</p>'),
                ('Sem registo, sem verificação, sem comissões',
                 '<p>A Tapkasa não pede registo, NIF nem conta bancária e não fica com nada da receita. O dinheiro '
                 'vai para a vossa caixa. Sem iniciar sessão, os dados ficam no telemóvel usado no bar.</p>'),
                ('Festas maiores: bar e cozinha separados',
                 '<p>Num arraial ou numa festa da aldeia, um telemóvel pode cobrar no bar enquanto outro mostra os '
                 'pedidos na cozinha. Basta uma subscrição Tapkasa Pro, com 14 dias de experiência grátis para '
                 'novos subscritores.</p>'),
            ],
            faq=[
                ('A versão gratuita chega para a festa da escola?',
                 'Para uma festa pequena, sim: 10 contas pagas por dia são grátis. Se esperam mais gente, ativem '
                 'antes a Tapkasa Pro; os novos subscritores têm 14 dias de experiência grátis.'),
                ('A associação tem de se registar?',
                 'Não. Descarrega-se a Tapkasa e abre-se. Não é preciso criar conta e nada é verificado.'),
            ],
        ),
        # Rifa (raffle) from app version 1.4.0, see the note in texts_cs.py. Terms as in RF_I18N.pt (pt-PT).
        raffle=dict(
            path='pt/rifa/', card='Rifa para festas e associações',
            title='App para rifas: bilhetes numerados, sorteio e lista de vencedores | Tapkasa',
            desc='Uma rifa na festa da escola, no arraial ou no jantar da associação: os bilhetes vendem-se como um '
                 'artigo, a Tapkasa numera-os, sorteia os vencedores e acompanha a entrega dos prémios.',
            h1='Uma app para rifas: bilhetes numerados, sorteio e lista de vencedores',
            eyebrow='Festas da escola, arraiais, coletividades, jantares solidários',
            lede='Os bilhetes vendem-se na mesma caixa que o bar. A Tapkasa dá um número a cada bilhete vendido, '
                 'sorteia os vencedores prémio a prémio, mostra o número em grande para toda a sala e acompanha os '
                 'prémios já entregues.',
            avail='%AVAIL%',
            shot=('%RAFFLE_SHOT%', 'A rifa na Tapkasa: bilhetes vendidos, prémios e sorteio'),
            sections=[
                ('Para que serve a rifa da Tapkasa',
                 '<p>Na festa da escola, no arraial, no jantar da coletividade ou numa gala solidária, a rifa '
                 'funciona sempre da mesma maneira: os patrocinadores oferecem prémios, à entrada ou no bar vendem-se '
                 'bilhetes de papel e mais tarde faz-se o sorteio. A Tapkasa põe ordem nisto. Sabe quantos bilhetes '
                 'se venderam e com que números, que prémios faltam sortear e quem já levantou o seu.</p>'
                 '<p>Na Tapkasa o bilhete é um artigo normal do menu. Vende-se como uma bebida ou uma fatia de bolo, '
                 'por isso aparece na receita, no resumo e no relatório de vendas. Os bilhetes de papel numerados '
                 'são seus: a Tapkasa não os imprime.</p>'),
                ('Uma rifa com a Tapkasa, passo a passo',
                 '<ol><li>No Menu toque em Rifa e em Ativar rifa. No menu aparece o artigo Bilhete de rifa. O nome, '
                 'o preço do bilhete e o primeiro número mudam-se nas Definições da rifa.</li>'
                 '<li>Introduza os prémios: nome, quantidade e, se quiser, quem ofereceu. Com Colar lista de prémios '
                 'entra a lista inteira de uma vez. Um prémio por linha, a quantidade no início e quem ofereceu '
                 'depois de um ponto e vírgula, por exemplo «3x Vale de café; Café Central». A estrela marca o '
                 'prémio principal, sorteado no fim.</li>'
                 '<li>Venda os bilhetes. Depois do pagamento a Tapkasa mostra os números dos bilhetes vendidos, por '
                 'exemplo n.º 1 a 3, e entrega os bilhetes de papel com os mesmos números. Os números seguem por '
                 'ordem a partir do primeiro número, que acerta de acordo com o seu bloco de bilhetes.</li>'
                 '<li>Sorteie. Toque em Sortear e a Tapkasa tira um número para o prémio seguinte. Os prémios seguem '
                 'a ordem da lista com o principal no fim, e com Sortear outro prémio pode mudar a ordem. Cada '
                 'bilhete ganha no máximo uma vez.</li>'
                 '<li>Se o vencedor não aparecer, toque em O vencedor não está, sortear de novo. O número fica nos '
                 'resultados como ausente e não volta a sair.</li>'
                 '<li>Mostrar número grande põe o número sorteado em ecrã inteiro, para toda a sala o ver.</li>'
                 '<li>Verificar bilhete: escreva o número e a Tapkasa diz se ganhou, o que ganhou e se o prémio já '
                 'foi entregue.</li>'
                 '<li>Na entrega dos prémios toque em Entregar junto ao vencedor. Na lista de vencedores vê quantos '
                 'prémios já foram entregues.</li>'
                 '<li>No fim partilhe a lista de vencedores como texto ou guarde-a como PDF para imprimir, para o '
                 'placard ou para a direção.</li></ol>'),
                ('Prémio imediato: o bilhete verifica-se na hora',
                 '<p>Em vez do sorteio no fim da noite pode escolher Prémio imediato nas Definições da rifa. '
                 'Introduza o primeiro e o último número e toque em Definir números vencedores. A Tapkasa sorteia de '
                 'antemão um número vencedor para cada prémio, em todo o intervalo, incluindo bilhetes ainda por '
                 'vender. Quando é a Tapkasa a numerar os bilhetes, logo depois do pagamento mostra se algum dos '
                 'bilhetes vendidos ganhou, e quem comprou leva o prémio logo. Qualquer outro bilhete verifica-se '
                 'pelo número.</p>'
                 '<p>Os números vencedores só podem ser definidos de novo depois de uma confirmação, e só faz sentido '
                 'antes de publicar a lista de vencedores. Depois de definidos os vencedores, o tipo de rifa já não '
                 'pode mudar.</p>'),
                ('Blocos já impressos ou várias caixas',
                 '<p>Os números são atribuídos por um só dispositivo: aquele onde corre a rifa. Se vender blocos já '
                 'impressos, ou se uma segunda caixa também vender bilhetes, desative a numeração nas Definições da '
                 'rifa. Antes do sorteio introduza os intervalos vendidos, por exemplo de 1 a 150 e de 301 a 342. Sem '
                 'intervalos, a Tapkasa sorteia a partir do primeiro número de acordo com os bilhetes que estão nas '
                 'contas.</p>'),
                ('O que é grátis',
                 '<p>Uma rifa com até 10 prémios é grátis. Os prémios contam-se à unidade, por isso «3x Vale» são '
                 'três. Com a Tapkasa Pro ou com um passe de evento ativo pode adicionar todos os prémios que quiser. '
                 'A Tapkasa nunca bloqueia o sorteio, a verificação de bilhetes nem a entrega de prémios: o limite só '
                 'se aplica a adicionar prémios.</p>'
                 '<p>Vender bilhetes é um pagamento normal, por isso na versão gratuita conta para as 10 contas pagas '
                 'por dia. Uma conta pode ter quantos bilhetes quiser. Para uma noite inteira de venda costuma '
                 'compensar a Tapkasa Pro, ou o passe de evento: uma compra única na app que desbloqueia a Pro neste '
                 'dispositivo durante 72 horas.</p>'),
                ('O que a rifa da Tapkasa não faz',
                 '<ul><li>Os números são atribuídos por um só dispositivo. Um segundo dispositivo vende bilhetes mas '
                 'não os numera, e o ecrã da rifa lembra isso.</li>'
                 '<li>A rifa fica guardada só neste dispositivo. Não é sincronizada nem passa para um telemóvel '
                 'emparelhado, mas faz parte da cópia de segurança dos dados.</li>'
                 '<li>É uma ajuda para rifas com bilhetes de papel no local. A Tapkasa não vende bilhetes online, não '
                 'os imprime, não organiza a sua rifa nem explora lotarias e não paga nada. Sorteiam-se os prémios '
                 'que a organização entrega no local.</li>'
                 '<li>As regras das rifas variam conforme o país e o município. A organização é responsável por '
                 'qualquer comunicação ou licença.</li></ul>'),
            ],
            faq=[
                ('A partir de que versão a Tapkasa tem a rifa?',
                 '%AVAIL% Vem desativada e ativa-se no Menu.'),
                ('O sorteio é justo?',
                 'A Tapkasa sorteia com o gerador criptográfico de números aleatórios do dispositivo, sem favorecer '
                 'nenhum número. Sorteia entre todos os bilhetes vendidos que ainda não ganharam nem ficaram de fora. '
                 'Cada bilhete ganha no máximo uma vez e o bilhete de um vencedor ausente não volta a sair.'),
                ('E se for preciso anular uma venda de bilhetes?',
                 'Se reabrir para editar ou apagar uma conta com bilhetes, os números da última venda voltam e são '
                 'atribuídos de novo. Os números de uma venda anterior são anulados e saem do sorteio.'),
                ('A rifa termina quando se fecha o evento?',
                 'Não. O fecho não termina a rifa; números, prémios e vencedores mantêm-se. Quando tudo estiver '
                 'entregue, toque em Terminar a rifa. A Tapkasa mostra os prémios ainda por sortear ou por entregar '
                 'e, depois de confirmar, apaga a rifa e o artigo do bilhete do menu. As contas e a receita '
                 'mantêm-se.'),
                ('É preciso uma licença para a rifa?',
                 'A Tapkasa não avalia isso. As regras das rifas variam conforme o país e o município, e a '
                 'organização é responsável por qualquer comunicação ou licença. Informe-se a tempo junto da sua '
                 'câmara municipal ou junta de freguesia.'),
            ],
        ),
    ),
)

# Página do gerador de bilhetes de rifa (tapkasa/raffle-tickets.js). Palavras segundo as sugestões do Google de
# 7 de dezembro de 2026, ver RAFFLE-KEYWORDS.md. Mesma estrutura de texts_en.py. Português europeu, como as outras
# páginas; «talão» serve em Portugal e no Brasil (onde também se diz «canhoto»).
T['tickets'] = dict(
    path='pt/bilhetes-de-rifa-para-imprimir/', card='Bilhetes de rifa para imprimir',
    title='Bilhetes de rifa para imprimir grátis: numerados, com talão, PDF | Tapkasa',
    desc='Rifa para imprimir grátis: escreva o nome do evento, escolha os números e imprima bilhetes numerados com '
         'talão, ou guarde-os em PDF. A4 ou Letter, no navegador.',
    h1='Rifa para imprimir: bilhetes numerados com talão destacável',
    lede='Escreva o nome da rifa, escolha o primeiro e o último número e imprima. Cada bilhete tem o seu número e o '
         'talão repete-o para o sorteio. Grátis, sem registo, e nada sai do seu navegador.',
    rules='Antes de vender bilhetes, informe-se sobre as regras locais para rifas.',
    form=dict(
        g_text='Texto do bilhete', ev='Nome do evento ou da rifa', org='Organizador (opcional)',
        when='Data e local (opcional)', price='Preço do bilhete (opcional)', g_no='Números',
        **{'from': 'Primeiro número'}, to='Último número', prefix='Prefixo ou letra de série (opcional)',
        pad='Todos os números com a mesma largura (001, 002, 003)', g_layout='Disposição',
        layout='Bilhetes por página',
        layouts={5: '5 bilhetes grandes por página', 10: '10 bilhetes por página',
                 20: '20 bilhetes pequenos por página'},
        stub='Talão destacável com o mesmo número', lines='Linhas para nome e telefone no talão',
        blanks='Bilhetes sem prémio',
        blanks_help='Para rifas em que cada bilhete tem prémio ou não: os números acima são os bilhetes premiados e '
                    'os sem prémio imprimem-se a seguir. Para um sorteio normal, deixe 0.',
        print='Imprimir ou guardar em PDF', reset='Voltar ao exemplo',
        noscript='O gerador precisa de JavaScript. Ative-o para criar os bilhetes.',
        preview='Pré-visualização da primeira página',
        preview_note='Serve para A4 e US Letter. Na janela de impressão mantenha a escala a 100%.'),
    ex=dict(ev='Rifa do arraial da escola', org='Associação de Pais', when='19 de junho de 2027, recreio da escola',
            price='1 bilhete 1 €'),
    ui=dict(no='N.º', name='Nome', phone='Telefone', blank='Sem prémio', status='Bilhetes: {n} · Páginas: {p}',
            err_num='Introduza números inteiros de 0 a 999999.',
            err_range='O último número não pode ser menor do que o primeiro.',
            err_cap='No máximo 2000 bilhetes de cada vez, incluindo os sem prémio. Imprima o resto noutra vez, por '
                    'exemplo a partir do 2001.'),
    sections=[
        ('Como imprimir e recortar os bilhetes',
         '<ul><li>Clique em Imprimir ou guardar em PDF. O navegador imprime no papel escolhido na janela de '
         'impressão, A4 ou US Letter. Mantenha a escala a 100% e desative Ajustar à página.</li>'
         '<li>Para ter um ficheiro, escolha Guardar como PDF como impressora. Pode imprimi-lo mais tarde ou levá-lo '
         'a uma reprografia.</li>'
         '<li>Recorte pelas linhas tracejadas. A linha pontilhada separa o talão: dobre-a algumas vezes antes do '
         'evento e destaca-se bem.</li>'
         '<li>Papel mais grosso (120 a 160 g/m²) é mais fácil de manusear, e uma cor de papel diferente para cada dia '
         'ou preço evita trocas.</li>'
         '<li>Mais de 2000 bilhetes? Imprima por partes: de 1 a 2000 e depois de 2001 a 4000.</li></ul>'),
        ('Bilhetes de rifa com e sem prémio',
         '<p>Algumas rifas não têm sorteio: quem compra abre o bilhete e vê logo se ganhou. Para isso, introduza os '
         'bilhetes premiados como intervalo de números, por exemplo de 1 a 60 para 60 prémios, e o número de '
         'bilhetes sem prémio, por exemplo 440. Os bilhetes sem prémio levam o nome do evento e «Sem prémio» no lugar '
         'do número, sem talão. Recorte, dobre e misture bem todos os bilhetes numa caixa ou numa tômbola.</p>'),
    ],
    app=('Bilhetes impressos e a rifa na Tapkasa',
         '<p>A Tapkasa é a nossa app de caixa para bancas, festas da escola e associações. Também trata da rifa: os '
         'bilhetes vendem-se na caixa como qualquer outro artigo, a Tapkasa sorteia os números vencedores prémio a '
         'prémio e acompanha a entrega dos prémios. A Tapkasa não imprime bilhetes; os de papel saem desta '
         'página.</p>'
         '<p>Venda numa só caixa: nas Definições da rifa, acerte o primeiro número pelo primeiro número dos bilhetes '
         'impressos. Depois de cada pagamento a Tapkasa mostra os números dos bilhetes vendidos e entrega os bilhetes '
         'com os mesmos números. Venda antecipada ou em várias caixas: desative a numeração nas Definições da rifa e, '
         'antes do sorteio, introduza os intervalos vendidos, por exemplo de 1 a 150 e de 301 a 342. Deixe o prefixo '
         'vazio se os bilhetes devem ter exatamente os números com que a Tapkasa trabalha.</p>'
         '<p>%AVAIL% <a href="%RAFFLE%">Como funciona a rifa na Tapkasa</a></p>'),
    faq=[
        ('O gerador de bilhetes de rifa é grátis?',
         'Sim. Sem registo e sem marca de água. Os bilhetes são criados no seu navegador e nada é enviado. O '
         'formulário fica guardado apenas neste navegador, para poder voltar e imprimir mais.'),
        ('Como guardo os bilhetes de rifa em PDF?',
         'Clique em Imprimir ou guardar em PDF e, na janela de impressão, escolha Guardar como PDF como impressora '
         '(no Windows também funciona Microsoft Print to PDF).'),
        ('Os bilhetes cabem em A4 e em US Letter?',
         'Sim. Cada página de bilhetes mede 186 × 250 mm, por isso cabe em A4 e no formato americano Letter. Escolha '
         'o papel na janela de impressão e mantenha a escala a 100%. Nenhum bilhete fica dividido entre duas '
         'páginas.'),
        ('Quantos bilhetes posso imprimir de cada vez?',
         'Até 2000 bilhetes de cada vez, com números até 999999. Para uma rifa maior, comece a vez seguinte no '
         'número seguinte. Com 20 bilhetes pequenos por página, de 1 a 1000 ocupa 50 páginas.'),
        ('O comprador pode escrever o nome no talão?',
         'Sim. Ative as linhas para nome e telefone e o talão fica com duas linhas para preencher. Guarde os talões '
         'numa caixa e fica a saber a quem ligar se um vencedor já tiver ido embora.'),
    ],
)
