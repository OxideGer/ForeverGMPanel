<div align="center">

# ForeverGM Panel

**Explore um lugar. Monte um encontro. Dê aos jogadores uma história para contar.**

![ForeverGM Panel – Um Mestre de Jogo invoca um dragão sobre o mapa do mundo](../../assets/forever-gm-panel.png)

<!-- languages:start -->
🌐 [English](../../README.md) · [Deutsch](README.de.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Español](README.es.md)<br>
[Italiano](README.it.md) · **Português (Brasil)** · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)
<!-- languages:end -->

**WoW Forever** · **ForeverCore** · **11 páginas de GM** · **12 idiomas e variantes regionais**

[**Baixar Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-stable.zip) · [**Baixar Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/archive/refs/heads/ForeverGMPanel-dev.zip)

[**📖 Wiki**](https://github.com/OxideGer/ForeverGMPanel/wiki/PT-BR-Home) · [Instalação](#doc-installation) · [Monte um encontro](#doc-build-an-encounter) · [Suporte aos jogadores](#doc-player-support) · [Gerenciamento do servidor](#doc-server-management) · [Referência de comandos](#doc-command-reference) · [Histórico de alterações](../../ForeverGMPanel/CHANGELOG.txt)

</div>

Imagine seus jogadores chegando a uma encruzilhada conhecida. Hoje à noite há uma barricada fechando a estrada, um guarda gritando um alerta e um dragão à espera do outro lado.

Com o **ForeverGM Panel**, você explora a encruzilhada, visualiza a barricada em tamanho real e dá vida ao guarda em uma só janela dentro do jogo. Se alguém precisar de ajuda no meio do evento, o personagem, os equipamentos e os feitiços estão a poucos cliques.

O painel oferece aos Mestres de Jogo do **ForeverCore** uma interface visual para os comandos do servidor. Pesquise por nome, examine modelos 3D e passe o mouse nos controles para ver os comandos correspondentes.

<a name="doc-choose-your-build"></a>
## Escolha sua versão

| Versão | Conteúdo |
| --- | --- |
| [**Stable 1.3.0**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-stable) | Versão incluída no pacote do inicializador do ForeverCore. Traz as 11 páginas, exploradores 3D, ferramentas de profissão e eventos mundiais. |
| [**Dev 1.3.2**](https://github.com/OxideGer/ForeverGMPanel/tree/ForeverGMPanel-dev) | Compilação mais recente desta branch. Traz confirmações mais claras, dados de população de bots fornecidos pelo servidor e uma correção para comandos enquanto estiver morto ou em forma de fantasma. |

> [!IMPORTANT]
> **Seu servidor controla as permissões de GM.** O addon envia os mesmos comandos que você poderia digitar. É preciso um servidor ForeverCore compatível e uma conta autorizada para as ações desejadas. A página de bots usa PlayerbotV2.

<a name="doc-installation"></a>
## Instalação

1. Feche o WoW e baixe **Stable** ou **Dev** acima.
2. Extraia o ZIP. Abra a pasta do repositório e copie a pasta **interna** `ForeverGMPanel` para `_forever_/Interface/AddOns/`. Substitua a cópia anterior se estiver atualizando.
3. Confira se o arquivo está em `_forever_/Interface/AddOns/ForeverGMPanel/ForeverGMPanel.toc`.
4. Inicie o jogo, ative **ForeverGM Panel** na lista de AddOns e digite **`/fgm`** ou clique no botão do minimapa.

**Primeira vez aqui?** Experimente `/fgm objects` e pesquise um adereço conhecido. Arraste o modelo para girar e use a roda do mouse para ajustar o zoom. Explore o catálogo antes de colocar algo no mundo.

<a name="doc-build-an-encounter"></a>
## Monte um encontro

### 🗺️ Encontre o lugar ideal

Abra **Teleporte** para pesquisar locais salvos no servidor ou pular para uma capital ou área do Forever. Ao encontrar uma boa rota de entrada, olhe na direção de onde chegarão os jogadores e escolha **Salvar aqui**.

O favorito pessoal guarda mapa, coordenadas **e direção**. Dê o nome *Entrada da encruzilhada* para voltar ao mesmo ponto de vista depois de cada mudança. Esse favorito fica no seu computador. Também é possível enviar um jogador a um local salvo no servidor, mesmo desconectado.

### 🏗️ Veja a montagem em tamanho real

Uma barricada pode ficar perfeita no visualizador e ainda bloquear a estrada inteira. Em **Objetos**, confira o encaixe antes de salvar.

1. Encontre um objeto pelo nome, abra os favoritos ou explore objetos próximos.
2. Fique onde quer o adereço e selecione **Testar no mundo (30 s)**.
3. Confirme a prévia e caminhe ao redor. A cópia temporária desaparece após 30 segundos.
4. Quando a posição estiver correta, coloque uma cópia salva. Use **Mover para cá** e os controles de rotação para acertar os detalhes.

Você também pode ativar um objeto, listar ocorrências ou excluir uma cópia posicionada. Confira a ocorrência selecionada antes de editar um local cheio.

### 🐉 Escolha o elenco

Abra **Criaturas**, procure um guarda e examine o modelo 3D ao vivo. Guarde personagens recorrentes nos favoritos. Para ver um PNJ em seu ambiente, **Ir até lá** procura uma criatura correspondente no mapa atual e recorre a uma posição salva se necessário.

| Objetivo | Controle |
| --- | --- |
| Ensaiar o encontro | **Gerar temporária** cria uma criatura temporária na sua posição. |
| Manter um porteiro permanente | **Gerar aqui (salvo)** cria uma ocorrência persistente. Confira o modelo na confirmação antes de prosseguir. |
| Alertar jogadores que se aproximam | Selecione o guarda e use **Falar** ou **Gritar** para falar como o personagem. |
| Interpretar um papel | **Transformar** muda sua aparência com um ID visual. **Desfazer transformação** restaura sua aparência normal. |

### 🎪 Traga um festival à cidade

Abra **Eventos** e selecione **Ver eventos ativos** para ver a programação em andamento. Pesquise pelo nome ou use atalhos para **Feira de Negraluna**, **torneio de pesca** e festas sazonais.

Examine os detalhes antes de iniciar ou encerrar um evento. As duas ações pedem confirmação. Depois da alteração, use **Ver eventos ativos** novamente para atualizar a lista a partir do servidor.

**Uma ideia para o primeiro evento.** Salve um ponto de pesca, visualize alguns adereços na margem e dê o anúncio de abertura a um PNJ temporário. Confira os detalhes do torneio de pesca e decida quando começar.

<a name="doc-player-support"></a>
## Suporte aos jogadores

### 🛡️ Ferramentas de GM e jogadores

Alguém ficou preso? Abra **Ferramentas de GM** para ações rápidas como destravar, desmontar, ressuscitar e reparar. Em **Jogadores**, veja o personagem selecionado em 3D antes de fazer alterações.

- **Trabalhe nos bastidores.** Controle modo GM, visibilidade, voo e distintivo no bate-papo. Ajuste velocidade e tamanho do personagem com controles deslizantes.
- **Investigue um problema de personagem.** Liste auras ativas, inspecione o alvo e use controles de nível, ouro e personagem.
- **Cuide da moderação.** Defina uma duração e registre o motivo ao silenciar ou banir.

Na versão **Dev**, **Matar**, **Remover auras**, **Zerar tempos de recarga** e **Regenerar** ficam em uma seção própria, **USE COM CUIDADO**. Um pequeno **!** identifica os botões que pedem confirmação.

### 🗡️ Itens · Encontre a recompensa certa

Pesquise no servidor pelo nome do item e filtre por qualidade ou tipo. Explore armaduras, armas e montarias. Experimente armas e armaduras no seu personagem na prévia ao vivo.

Guarde prêmios de eventos em **Favoritos** e confira os itens entregues recentemente quando aparecer outro vencedor. Dê um item a você, ao alvo ou a um personagem pelo nome, envie pelo correio ou consulte quem já o possui.

### 📖 Feitiços, talentos e profissões

Pesquise a lista de feitiços do servidor ou consulte o grimório da classe. Selecione um feitiço, confira o destinatário e confirme para ensinar a você ou ao alvo. Também há busca de talentos. Aprender o feitiço preserva a distribuição dos pontos de talento.

**Testando uma receita?** Abra **Feitiços e talentos → Profissões** e selecione você, um jogador ou um bot. Reproduza uma perícia exata sem evoluir outro artesão do zero.

| Controle | Resultado |
| --- | --- |
| **Aprender profissão** | Comece como Aprendiz com perícia 1. |
| **Definir nível** | Escolha uma perícia de 1 a 300. Os graus exigidos são aprendidos antes. |
| **Máx. (300)** | Aprenda os graus até Artífice e alcance perícia 300. |
| **Maximizar + todas as receitas** | Adicione todas as receitas conhecidas pelo servidor para essa profissão. Indisponível para profissões de coleta e Pesca. |
| **Remover profissão** | Remova a profissão, a perícia e todas as receitas aprendidas para ela. |

O painel pede confirmação e confere o alvo novamente antes de enviar o comando de profissão.

<a name="doc-server-management"></a>
## Gerenciamento do servidor

### 📣 Servidor · Coordene a manutenção

Confira dados do servidor e chamados, envie um anúncio e agende uma reinicialização ou um desligamento. Se o grupo precisar de mais um minuto para terminar, **Cancelar reinício / desligamento** interrompe a contagem. Os controles de recarga ficam na mesma página.

### 🤖 Bots · Gerencie a população do PlayerbotV2

Consulte relatórios e controle a população mundial. Os comandos coletivos permitem conectar, desconectar, invocar e definir níveis de bots em massa. Confira o alcance antes de usá-los em um reino movimentado.

Em **Dev**, abrir **Bots** consulta no servidor o valor atual de **POPULAÇÃO DO MUNDO**. Selecione **Config** para devolver o controle aos arquivos de configuração do servidor.

### ⌨️ Console · Guarde seus comandos mais úteis

Execute um comando, volte ao histórico ou salve uma consulta para a próxima sessão. Se repete as mesmas verificações antes de cada evento, guarde-as em **COMANDOS SALVOS**.

<a name="doc-whats-new-in-dev"></a>
## Novidades na Dev

| Versão | Destaques |
| --- | --- |
| **1.3.2** | **A ressurreição funciona em forma de fantasma.** Quando o WoW bloqueia a fala após a morte, o painel envia os comandos por sussurro para você mesmo. Agradecimentos a Karrz pelo relato e pela correção. |
| **1.3.1** | População informada pelo servidor, botão **Config**, marcações de confirmação mais claras e seção **USE COM CUIDADO**. Os controles de eventos mundiais ficam reunidos em **Eventos**. |
| **1.3.0 · Stable** | Estreia da página **Eventos** com atalhos para festivais, consulta de eventos ativos e confirmação de início e encerramento. |

[Leia o histórico completo](../../ForeverGMPanel/CHANGELOG.txt)

<a name="doc-command-reference"></a>
## Referência de comandos

Acesse qualquer página acrescentando seu nome ao comando `/fgm`.

| Construção de cenários | Suporte aos jogadores | Administração |
| --- | --- | --- |
| `/fgm teleport` | `/fgm gm` | `/fgm server` |
| `/fgm objects` | `/fgm player` | `/fgm bots` |
| `/fgm creatures` | `/fgm items` | `/fgm console` |
| `/fgm events` | `/fgm spells` | |

| Atalho | Ação |
| --- | --- |
| `/fgm` ou `/forevergm` | Mostrar ou ocultar o painel |
| `/fgm settings` | Abrir as configurações, também disponíveis com clique direito no botão do minimapa |
| `/fgm reset` | Restaurar a posição da janela e mostrar o painel |
| `/fgm minimap` | Mostrar ou ocultar o botão do minimapa |
| `/fgm lang de` | Mudar para alemão. Substitua pelo código desejado abaixo. |
| `/fgm help` | Mostrar ajuda dos comandos |

**Prefere um atalho de teclado?** Crie uma macro contendo `/run ForeverGMPanel_Toggle()`, coloque-a na barra de ações e associe uma tecla ao espaço.

<details>
<summary><strong>Idiomas e configurações no jogo</strong></summary>

Escolha **Opções → AddOns → ForeverGM Panel** ou use `/fgm lang` com um destes códigos.

| Idioma | Código | Idioma | Código |
| --- | --- | --- | --- |
| English (US) | `en` | English (UK) | `gb` |
| Deutsch | `de` | Français | `fr` |
| Español | `es` | Español (México) | `mx` |
| Italiano | `it` | Português (Brasil) | `br` |
| Русский | `ru` | 한국어 | `ko` |
| 简体中文 | `cn` | 繁體中文 | `tw` |

</details>

<details>
<summary><strong>Por que um comando não foi executado?</strong></summary>

- **A pesquisa parece vazia.** A consulta vai ao servidor. Aguarde um momento pelos resultados.
- **Um comando apareceu no bate-papo durante o combate.** Confira o comando e pressione Enter para enviá-lo.
- **Um comando foi recusado.** Passe o mouse sobre o controle para identificar o comando e confira as permissões da conta com o administrador.
- **Os botões pararam de responder após a morte.** A correção para personagens mortos e fantasmas está na Dev 1.3.2.

</details>

<details>
<summary><strong>Branches e versões arquivadas</strong></summary>

O painel é desenvolvido no módulo de servidor PlayerbotV2. Novas versões são copiadas para este repositório.

- `ForeverGMPanel-dev` acompanha a compilação de desenvolvimento mais recente.
- `ForeverGMPanel-stable` acompanha a versão incluída no inicializador.
- `ForeverGMPanel-beta/<version>` preserva compilações individuais desde a 1.3.0. O histórico documenta as alterações anteriores.

</details>

<a name="doc-guides-and-community"></a>
## Guias e comunidade

[Guia em inglês](../../ForeverGMPanel/README-EN.txt) · [Guia em alemão](../../ForeverGMPanel/README-DE.txt) · [Entrar no Discord](https://discord.gg/QJBM6tR3E4)

Criado por **Tempritscher (OxideGer)** para a comunidade WoW Forever.

<a name="doc-copyright-and-license"></a>
## Direitos autorais e licença

Copyright (C) 2026 Tempritscher (OxideGer)

Licenciado sob a [Licença Pública Geral GNU, versão 2](../../LICENSE). Você pode usar, alterar e compartilhar este addon. Ao compartilhá-lo, com ou sem modificações, siga estas condições.

- Mantenha os avisos de direitos autorais e a licença.
- Indique claramente o que mudou.
- Disponibilize o código-fonte completo sob a mesma licença.

Não é permitido apresentar este código como seu nem incorporá-lo a um projeto de código fechado.

<!-- translated-from: d234cdb291f0eba0f2bba289b1e1b918e0e3fa2dc1e285db0eac17f74483b2b9 -->
