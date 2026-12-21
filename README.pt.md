# 🔐 Somfy Protexial / Protexiom / Protexial IO

[![GitHub Release][releases-shield]][releases]
[![License][license-shield]](LICENSE)

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-41BDF5.svg?style=flat-square)](https://github.com/hacs/integration)
[![Maintainers](https://img.shields.io/badge/maintainers-@AuroreVgn%20|%20@the8tre-blue.svg?style=flat-square)](#)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white)](https://ko-fi.com/aurorevgn)

![header](assets/header.png)

> [!NOTE]
> 📚 A documentação detalhada do projeto está disponível na [Wiki](https://github.com/AuroreVgn/somfy-protexial/wiki), atualmente mantida em francês.
> Este README foi traduzido com a ajuda de IA. O README em francês é a versão de referência.

## 🏠 Os meus projetos Home Assistant

Descubra todas as minhas integrações e projetos Home Assistant na página dedicada: [**🏠 Descobrir os meus projetos Home Assistant**](https://erra.me)

## ☕️ Apoiar o projeto

Se esta integração lhe for útil e quiser apoiar o seu desenvolvimento e manutenção:

<p>
  <a href="https://ko-fi.com/aurorevgn">
    <img src="https://storage.ko-fi.com/cdn/kofi4.png?v=3"
         alt="Apoiar o projeto no Ko-fi"
         height="45">
  </a>
</p>

## 🌍 Outros idiomas

[Français](README.md) | [English](README.en.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Português](README.pt.md)

## 📑 Índice

- [ℹ️ Sobre](#toc-section-1)
- [📦 Instalação](#toc-section-3)
- [⚙️ Configuração](#toc-section-4)
- [⚠️ Notas](#toc-section-5)
- [🤝 As contribuições são bem-vindas!](#toc-section-6)
- [🙏 Créditos](#toc-section-7)

<a name="toc-section-1"></a>

## ℹ️ Sobre

<a name="toc-section-2"></a>

🔀 Esta integração é um **fork atualizado** da integração original de [the8tre](https://github.com/the8tre).

Os principais objetivos desta integração são antecipar:

- o **fim da rede 2G**, fornecendo uma alternativa fiável sem necessidade de substituir todo o sistema de alarme, permitindo receber alertas de intrusão (ou de outros eventos) diretamente através do Home Assistant e da aplicação para smartphone, incluindo notificações críticas (ou seja, notificações que são apresentadas mesmo quando o telemóvel está em modo silencioso).
- o **encerramento dos servidores Somfy Protexial/Protexiom**, embora o impacto previsto seja muito reduzido.

Esta integração permite ligar centrais de alarme Somfy Protexial, Protexiom e Protexial IO ao Home Assistant.

### Modelos testados

| Modelo | Estado | Pausa dos elementos |
| -------------- | ------------------ | ------------------ |
| Protexial IO | :white_check_mark: | :white_check_mark: |
| Protexiom 5000 | :white_check_mark:  |
| Protexiom 600 | ✅ | ✅ |
| Protexial | :white_check_mark:  |
| Protexial | :white_check_mark:  |
| Protexial | :white_check_mark: | :white_check_mark: |
| Protexial | :white_check_mark:  |
| Protexial | :white_check_mark:  |
| Protexial | :white_check_mark:  |

⚠️ O facto de um modelo não aparecer nesta lista **não significa** que não seja compatível. Apenas pode ainda não ter sido testado ou comunicado por outros utilizadores.

🔎 A integração permite visualizar o estado do sistema de alarme e de todos os dispositivos associados.

👉🏻 A integração permite controlar:

- 🚨 o alarme por zonas (A, B e C)
- 🪟 os estores
- 💡 as luzes
- ⏸️ colocar elementos individuais em pausa para manutenção (substituição das pilhas)
- 🔄 configurar dinamicamente o intervalo de atualização dos dados (ver abaixo)

🔃 A integração também permite repor falhas de alarme, comunicação por rádio e baterias.

### 🌍 Idiomas da interface da central

A integração deteta automaticamente o idioma utilizado pela interface web da central de alarme.

As seguintes interfaces Somfy são atualmente suportadas:

| Idioma | Prefixo |
| --- | --- |
| 🇫🇷 Francês | `/fr/` |
| 🇩🇪 Alemão | `/de/` |
| 🇬🇧 Inglês | `/gb/` |
| 🇪🇸 Espanhol | `/sp/` |
| 🇮🇹 Italiano | `/it/` |
| 🇳🇱 Neerlandês | `/nl/` |

O idioma da interface web da central é independente do idioma utilizado no Home Assistant.

> **Nota:** o português é suportado como idioma da interface da integração no Home Assistant, mas não corresponde atualmente a uma interface de firmware Somfy suportada.

#### Entidades suportadas

| Entidade | Descrição | Código de instalador necessário |
| ----------------------------------- | ----------------------------------------------------------- | :---: |
| `alarm_control_panel.alarme` | Suporta os modos `armed_away`, `armed_home` e `armed_night` | Não |
| `cover.estores` | Abrir, fechar e parar. O controlo de posição não é suportado. | Não |
| `light.luzes` | Ligar/desligar (o estado é mantido pela integração. Não é possível saber se as luzes foram ligadas ou desligadas através de um comando, interruptor ou outra integração). | Não |
| `binary_sensor.pilha` | Estado agregado das baterias | Não |
| `binary_sensor.autoprotecao` | Estado da central | Não |
| `binary_sensor.comunicacao_central_sensores` | Estado da comunicação por rádio | Não |
| `binary_sensor.comunicacao_gsm` | Estado da comunicação GSM | Não |
| `binary_sensor.movimento` | Estado da deteção de movimento | Não |
| `binary_sensor.portas_ou_janelas` | Estado de portas e janelas | Não |
| `binary_sensor.camara` | Estado da ligação da câmara | Não |
| `sensor.sinal_gsm_5` | Intensidade do sinal GSM (/5) | Não |
| `sensor.operador_gsm` | Operador GSM | Não |
| `sensor.ultima_sincronizacao` | Última sincronização com o alarme (o último valor é restaurado após um reinício) | Não |
| `sensor.data_e_hora_da_central` | Última data e hora lidas diretamente da central (o último valor é restaurado após um reinício) | Não |
| `sensor.registo_de_eventos` | Os 10 eventos mais recentes do registo da central. O estado corresponde ao último evento e o atributo `events` contém a lista detalhada | Não |

#### São criados os seguintes sensores binários para representar cada dispositivo do sistema de alarme, incluindo os respetivos atributos:

| Entidade | Descrição – Atributos | Código de instalador necessário | Controlo PAUSA (código de instalador) |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------- | :---: | :---: |
| `binary_sensor.do_ouvt_xxx` | Contacto de porta - Atributos: bateria, comunicação com a central, erro, sabotagem, aberta/fechada, em pausa | Não | Sim, se suportado |
| `binary_sensor.do_vitre_ouvt_xxx` | Contacto de janela com deteção de quebra de vidro - Atributos: bateria, comunicação com a central, erro, sabotagem, aberta/fechada, em pausa | Não | Sim, se suportado |
| `binary_sensor.do_vitre_ouvt_xxx` | Detetor acústico de quebra de vidro - Atributos: bateria, comunicação com a central, erro, sabotagem, aberta/fechada, em pausa | Não | Sim, se suportado |
| `binary_sensor.do_gar_xxx` | Contacto da porta da garagem - Atributos: bateria, comunicação com a central, erro, sabotagem, aberta/fechada, em pausa | Não | Sim, se suportado |
| `binary_sensor.dm_image_mvt_xxx` | Detetor de movimento com captura de imagem - Atributos: bateria, comunicação com a central, erro, sabotagem, em pausa | Não | Sim, se suportado |
| `binary_sensor.dm_mvt_xxx` | Detetor de movimento - Atributos: bateria, comunicação com a central, erro, sabotagem, em pausa | Não | Sim, se suportado |
| `binary_sensor.tr_tel_xxx` | Central de alarme - Atributos: bateria, comunicação com a central, erro, sabotagem | Não | Indisponível |
| `binary_sensor.teclado_clv_xxx` | Teclado - Atributos: bateria, comunicação com a central, erro, sabotagem, em pausa | Não | Sim, se suportado |
| `binary_sensor.cl_lcd_clv_xxx` | Teclado LCD - Atributos: bateria, comunicação com a central, erro, sabotagem, em pausa | Não | Sim, se suportado |
| `binary_sensor.sir_ext_xxx` | Sirene exterior - Atributos: bateria, comunicação com a central, erro, sabotagem, em pausa | Não | Sim, se suportado |
| `binary_sensor.sir_int_xxx` | Sirene interior - Atributos: bateria, comunicação com a central, erro, sabotagem, em pausa | Não | Sim, se suportado |
| `binary_sensor.detetor_fumo_xxx` | Detetor de fumo - Atributos: bateria, comunicação com a central, erro, em pausa | Não | Sim, se suportado |
| `binary_sensor.tc_multi_tlcmd_xxx` | Comando multicanal - Atributos: comunicação com a central, em pausa | Não | Sim, se suportado |
| `binary_sensor.tc_4_tlcmd_xxx` | Comando para múltiplas zonas - Atributos: comunicação com a central, em pausa | Não | Sim, se suportado |
| `binary_sensor.badge_bdg_axxx` | Identificador RFID - Atributos: comunicação com a central, em pausa | Não | Sim, se suportado |

Os atributos podem ser consultados no menu **"Detalhes"**.

<img width="160" height="243" alt="image" src="https://github.com/user-attachments/assets/1fd0de09-5f3e-4dc0-b147-bb55593adf45" />

<img width="526" height="301" alt="image" src="https://github.com/user-attachments/assets/50ad793d-bddc-44b5-915a-b569b7cb5050" />

#### Botões suportados

| Entidade | Descrição | Código de instalador necessário |
| ----------------------------------- | ----------------------------------------------------------- | :---: |
| `button.repor_erro_do_alarme` | Repor falhas de alarme (movimento, abertura e sabotagem) | Não |
| `button.repor_erro_da_ligacao_de_radio` | Repor falhas de comunicação por rádio entre a central e os sensores | Não |
| `button.repor_erro_das_pilhas` | Repor falhas das baterias | Não |
| `button.atualizar_dados` | Atualiza os dados da central | Não |
| `button.ler_a_data_e_a_hora_da_central` | Lê a data e a hora atualmente guardadas na central | Sim |
| `button.sincronizar_a_data_e_a_hora_da_central` | Sincroniza a data e a hora da central com a data e hora locais do Home Assistant | Sim |
| `button.abrir_memoria_de_emparelhamento` * | **Abertura da memória** — Coloca a central em pausa durante 2 minutos para manutenção, como a substituição das pilhas; também permite emparelhar novos dispositivos. | Sim |
| `button.fechar_memoria_de_emparelhamento` * | **Fecho da memória** — Termina o modo de memória/pausa da central. | Sim |



*Os IDs de entidade são exemplos; o Home Assistant pode gerar IDs localizados. São necessárias credenciais de instalador e o alarme desativado. A central não tem interruptor PAUSA nem um estado de memória consultável.

#### ⏸️ Pausa / reativação dos elementos:

Se as credenciais de **Instalador** estiverem configuradas, a integração cria um switch `(PAUSA)` para cada elemento compatível na categoria **Diagnóstico** do dispositivo.

- **ON**: elemento ativo
- **OFF**: elemento em pausa
O comando utiliza temporariamente a conta **Instalador** e depois volta a ligar automaticamente a conta **Utilizador**.
A página *Lista de elementos* do utilizador **Instalador** é detetada com um mecanismo alternativo entre `/fr/i_listelmt.htm` e `/i_listelmt.htm` para melhorar a compatibilidade entre gerações de centrais.

⚠️ Se o URL da sua central for diferente, informe-me para que eu possa atualizar a integração.

Os ícones correspondem aos dos respetivos sensores binários.

> As centrais Somfy permitem apenas uma sessão de cada vez. A integração gere automaticamente a troca temporária de sessão ao pausar ou reativar um elemento.

| Interruptor PAUSA do elemento | Código de instalador necessário |
| --- | :---: |
| Apenas elementos compatíveis | **Sim** |

#### 🔄 Intervalos de atualização dinâmicos:
Os intervalos de atualização para os estados de alarme ativado e desativado também estão disponíveis como duas entidades `number`. Os seus valores podem ser alterados diretamente na interface ou através de uma automatização para adaptar dinamicamente a frequência de consulta da central e assim [reduzir o consumo das pilhas](https://github.com/AuroreVgn/somfy-protexial/wiki/Optimisation-de-la-dur%C3%A9e-de-vie-des-piles-de-la-Centrale#avec-un-intervalle-de-rafraichissement-variable).

Os valores selecionados são mantidos após recarregar a integração ou reiniciar o Home Assistant.


#### ⚙️ Definições gerais da central:

Se as credenciais de **Instalador** estiverem configuradas, a integração também permite ler e alterar várias definições gerais da central através do Home Assistant. As entidades só são criadas se a definição correspondente estiver disponível na central.

| Entidade | Descrição | Parâmetro Somfy | Código de instalador necessário |
| ------ | ----------- | --------------- | :---: |
| `number.temporizacao_de_entrada` | Temporização de entrada, de 1 a 60 segundos | `tempoentree` | Sim |
| `switch.ding_dong_na_sirene_interior` | Ativa ou desativa o DING DONG na sirene interior | `kiela` | Sim |
| `switch.sinal_sonoro_do_transmissor` | Ativa ou desativa o bip do transmissor | `bipontransmiter` | Sim |
| `select.nivel_dos_sinais_sonoros_das_sirenes` | Nível dos bips: Baixo, Médio ou Alto | `biplevel` | Sim |
| `select.nivel_sonoro_das_sirenes` | Nível sonoro das sirenes: Baixo, Médio ou Alto | `sirenlevel` | Sim |

As alterações são efetuadas através da conta **Instalador**. Antes de cada escrita, a integração volta a ler o formulário de configuração atual da central e altera apenas a definição solicitada, preservando todas as restantes definições.

O botão **Ler data e hora da central** lê a hora realmente guardada na central e atualiza o sensor dedicado. **Sincronizar data e hora** copia a data e a hora locais do Home Assistant para a central. Estas funções também utilizam a conta **Instalador**.

#### 📜 Registo de eventos:

A integração disponibiliza o **registo de eventos** da central através de um sensor dedicado. Os **10 eventos mais recentes** estão disponíveis no atributo `events`, com data, hora, evento, elemento relacionado e código Somfy. O estado do sensor corresponde ao evento mais recente.

O registo é lido com a conta **Utilizador**, apenas em modo de leitura, sem utilizar a conta Instalador. É atualizado no máximo uma vez a cada 5 minutos para limitar os pedidos à central. Se a leitura falhar temporariamente, os últimos eventos conhecidos são mantidos.

<a name="toc-section-3"></a>

## 📦 Instalação

### Opção A — Marketplace do Home Assistant (HACS Default) — recomendada

Somfy Protexial está agora incluída no catálogo oficial HACS Default. Nas versões do Home Assistant que incluem o Marketplace:

1. Abra **Definições → Marketplace**.
2. Procure **Somfy Protexial**.
3. Abra a página da integração e selecione **Instalar**.
4. Siga as instruções apresentadas pelo Home Assistant.
5. Adicione a integração em **Definições → Dispositivos e serviços → Adicionar integração → Somfy Protexial**.

### Opção B — HACS clássico

Se ainda utiliza a interface clássica do HACS, instale a integração através deste botão:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?category=integration&repository=somfy-protexial&owner=AuroreVgn)

Ou adicione-a manualmente no HACS:

1. Abra **HACS → Integrações → ⋮ → Repositórios personalizados**.
2. Adicione `https://github.com/AuroreVgn/somfy-protexial`.
3. Selecione a categoria **Integração**.
4. Transfira **Somfy Protexial**.
5. Reinicie o Home Assistant, se necessário, e depois adicione a integração em **Definições → Dispositivos e serviços**.

### Opção C — Instalação manual

1. Transfira o arquivo da [versão mais recente](https://github.com/AuroreVgn/somfy-protexial/releases/latest).
2. Na pasta que contém `configuration.yaml`, crie `custom_components` se necessário.
3. Crie `custom_components/somfy_protexial`.
4. Copie o conteúdo do componente `somfy_protexial` para essa pasta.
5. Reinicie o Home Assistant e adicione a integração em **Definições → Dispositivos e serviços**.


<a name="toc-section-4"></a>

## ⚙️ Configuração

- Adicione a integração utilizando [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=somfy_protexial) ou manualmente.
- Definições → Dispositivos e serviços → + Adicionar integração → Somfy Protexial

### 1. Endereço da central

- Introduza o URL da interface web local da sua central:
  `http://192.168.1.234` ou `http://192.168.1.234:9876`

</br>

<img src="assets/welcome.png" width="50%"><img src="assets/login_io.jpeg" width="50%">

### 2. Credenciais do utilizador

- Utilizador: `"u"` (**mantenha o valor pré-preenchido**)
- Palavra-passe: introduza a palavra-passe habitualmente utilizada.
- Código de autenticação: introduza o código do cartão de autenticação correspondente ao desafio apresentado.

<img src="assets/step2.png" width="50%">

### 3. Configuração adicional

Os diferentes modos de ativação utilizam as zonas configuradas na central Somfy:

- **Modo ausência** (sempre configurado): zonas A+B+C
- **Modo noite** (opcional): zonas A, B, C, A+B, B+C ou A+C
- **Modo presença** (opcional): zonas A, B, C, A+B, B+C ou A+C


**Sensores dedicados à abertura** (ativados por predefinição): esta opção cria um sensor binário separado para cada dispositivo de abertura compatível. O respetivo ID de entidade reutiliza o do sensor geral, acrescentando o sufixo `_opening`. Indica apenas o estado físico: `on` quando a abertura está aberta e `off` quando está fechada. O sensor geral mantém o comportamento atual, incluindo as falhas e a memória de intrusão. Esta opção pode ser alterada durante a configuração inicial ou mais tarde no menu da roda dentada da integração. Reutiliza os dados já obtidos pela integração e não acrescenta pedidos à central.

**Código de ativação/desativação:** se especificar um código, este continua sempre obrigatório para desativar. A opção **Exigir código para ativar** permite escolher se também deve ser introduzido ao ativar.

**Intervalos de atualização:** dois intervalos, cada um de 0 segundos* a 24 horas (86 400 segundos):
- **alarme ativado** (pelo menos uma zona ativada): predefinição de 60 segundos (não é aconselhável utilizar um intervalo inferior, pois a interface web da central pode tornar-se instável);
- **alarme desativado**: predefinição de 900 segundos (15 min), para poupar as pilhas da central.

A integração alterna automaticamente entre os dois intervalos após cada atualização.
*O valor `0` desativa a atualização automática. O botão **Atualizar dados** permite forçar uma sincronização manual a qualquer momento. Ambos os valores podem ser alterados dinamicamente através de duas entidades `number`.

> [!NOTE]
> A ativação e desativação através do Home Assistant são detetadas imediatamente. Se o alarme for ativado fora do Home Assistant (teclado, comando remoto ou aplicação Somfy) enquanto estiver desativado, a alteração só será detetada na atualização seguinte (no máximo após o intervalo definido para o alarme desativado) ou ao premir o botão **Atualizar dados**.

**Conta de Instalador (opcional):** introduza o nome de utilizador (predefinido `i`) e a palavra-passe do Instalador apenas se pretender utilizar os switches `(PAUSA)` para pausar ou reativar elementos individualmente. O controlo normal do alarme continua a utilizar a conta **Utilizador**. A conta de Instalador também é necessária para ler e sincronizar a data/hora e para as definições gerais da central descritas acima.
<a name="toc-section-5"></a>

## ⚠️ Notas

### Cartão Lovelace para Home Assistant (estado e controlo)

Foi desenvolvido um [cartão Lovelace](https://github.com/developpeurbox/somfy-protexial-card) especificamente para esta integração.

### Cartão Mushroom Template (detalhes dos dispositivos)

Está disponível [aqui](https://github.com/AuroreVgn/somfy-protexial/blob/main/assets/Template%20Home%20Assistant) um modelo para o Home Assistant que apresenta cada dispositivo do sistema de alarme com os respetivos atributos (bateria, comunicação, etc.).

<img width="485" height="127" alt="image" src="https://github.com/user-attachments/assets/d4f385c0-0171-4968-b369-c4cb86d8409e" />

### Compatibilidade de versões

A lista de compatibilidade apresentada no início desta página **não é exaustiva**. É muito provável que esta integração seja compatível com outras versões das centrais Somfy. Se testar outra versão com sucesso, agradeço que me informe.

O ano ou a geração da interface web da sua central é apresentado na parte inferior das páginas:

<img src="assets/version.png" width="30%">

Algumas centrais disponibilizam igualmente a versão do firmware através do seguinte URL:

*http://192.168.1.234/cfg/vers*

ou

*http://192.168.1.234:9876/cfg/vers*

### Utilização da interface web original

⚠️ **A central suporta apenas uma sessão de utilizador ativa de cada vez. Se pretender utilizar a interface web original, deverá desativar temporariamente esta integração.**

### Utilização da aplicação móvel original

⚠️ A aplicação oficial **Somfy Alarme** continua a poder ser utilizada mesmo com esta integração ativa.

⚠️ A aplicação 'Somfy Alarme' deixará de funcionar quando os [servidores Somfy forem desativados](https://github.com/AuroreVgn/somfy-protexial/wiki/Arr%C3%AAt-de-la-2G-et-des-serveurs-alarmsomfy.eu-%E2%80%90-%C3%A9tude-d'impact-et-solution#arr%C3%AAt-des-serveurs-somfyalarmeu).

### Reconfiguração da integração

A integração suporta a reconfiguração completa diretamente através da interface gráfica do Home Assistant.

<a name="toc-section-6"></a>

## 🤝 As contribuições são bem-vindas!

Se pretender contribuir para o projeto, consulte as [Contribution guidelines](CONTRIBUTING.md).

<a name="toc-section-7"></a>

## 🙏 Créditos

Esta integração baseia-se principalmente no trabalho de [@Ludeeus](https://github.com/ludeeus) e no projeto [integration_blueprint][integration_blueprint].

---

[integration_blueprint]: https://github.com/custom-components/integration_blueprint
[hacs]: https://hacs.xyz
[hacsbadge]: https://img.shields.io/badge/HACS-Custom-orange.svg?style=flat-square
[license-shield]: https://img.shields.io/github/license/the8tre/somfy-protexial.svg?style=flat-square
[maintenance-shield]: https://img.shields.io/badge/maintainer-%40the8tre-blue.svg?style=flat-square
[releases-shield]: https://img.shields.io/github/v/release/AuroreVgn/somfy-protexial.svg?style=flat-square
[releases]: https://github.com/AuroreVgn/somfy-protexial/releases
[user_profile]: https://github.com/AuroreVgn
