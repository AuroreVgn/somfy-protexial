# 🔐 Somfy Protexial / Protexiom / Protexial IO

[![GitHub Release][releases-shield]][releases]
[![License][license-shield]](LICENSE)

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-41BDF5.svg?style=flat-square)](https://github.com/hacs/integration)
[![Maintainers](https://img.shields.io/badge/maintainers-@AuroreVgn%20|%20@the8tre-blue.svg?style=flat-square)](#)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white)](https://ko-fi.com/aurorevgn)

![header](assets/header.png)


> [!NOTE]
> 📚 La documentazione dettagliata del progetto è disponibile nella [Wiki](https://github.com/AuroreVgn/somfy-protexial/wiki), attualmente mantenuta in francese.
> Questo README è stato tradotto con l’aiuto dell’IA. Il README in francese è la versione di riferimento.

## 🏠 I miei progetti Home Assistant

Scopri tutte le mie integrazioni e i miei progetti Home Assistant nella pagina dedicata: [**🏠 Scopri i miei progetti Home Assistant**](https://erra.me)

## ☕️ Sostieni il progetto

Se questa integrazione ti è utile e desideri supportarne lo sviluppo e la manutenzione:

<p>
  <a href="https://ko-fi.com/aurorevgn">
    <img src="https://storage.ko-fi.com/cdn/kofi4.png?v=3"
         alt="Sostieni il progetto su Ko-fi"
         height="45">
  </a>
</p>

## 🌍 Altre lingue

[Français](README.md) | [English](README.en.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Português](README.pt.md)

## 📑 Indice

- [ℹ️ Informazioni](#toc-section-1)
- [📦 Installazione](#toc-section-3)
- [⚙️ Configurazione](#toc-section-4)
- [⚠️ Note](#toc-section-5)
- [🤝 I contributi sono i benvenuti!](#toc-section-6)
- [🙏 Crediti](#toc-section-7)

<a name="toc-section-1"></a>

## ℹ️ Informazioni

<a name="toc-section-2"></a>

🔀 Questa integrazione è un **fork aggiornato** dell'integrazione originale di [the8tre](https://github.com/the8tre).

Gli obiettivi principali di questa integrazione sono:

- anticipare la **disattivazione della rete 2G**, offrendo un'alternativa affidabile senza dover sostituire l'intero sistema di allarme. In questo modo è possibile ricevere notifiche di intrusione (o di altri eventi) direttamente tramite Home Assistant e l'applicazione per smartphone, incluse le notifiche critiche (cioè notifiche che vengono ricevute anche quando il telefono è in modalità silenziosa).
- anticipare la **chiusura dei server Somfy Protexial/Protexiom**, anche se l'impatto previsto dovrebbe essere molto limitato.

Questa integrazione permette di collegare le centrali di allarme Somfy Protexial, Protexiom e Protexial IO a Home Assistant.

### Modelli testati

| Modello | Stato | Pausa elementi |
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

⚠️ Se il tuo modello non è presente in questo elenco **non significa** necessariamente che non sia compatibile. Potrebbe semplicemente non essere ancora stato testato o segnalato dagli utenti.

🔎 L'integrazione consente di visualizzare lo stato dell'allarme e di tutti i dispositivi associati.

👉🏻 L'integrazione permette di controllare:

- 🚨 l'allarme per zone (A, B e C)
- 🪟 le tapparelle
- 💡 le luci
- ⏸️ mettere in pausa singoli elementi per eseguire la manutenzione (sostituzione delle batterie)
- 🔄 configurare dinamicamente l'intervallo di aggiornamento dei dati (vedi sotto)

🔃 L'integrazione consente inoltre di ripristinare gli errori relativi all'allarme, alla comunicazione radio e alle batterie.

### 🌍 Lingue dell'interfaccia della centrale

L'integrazione rileva automaticamente la lingua utilizzata dall'interfaccia web della centrale di allarme.

Sono attualmente supportate le seguenti interfacce Somfy:

| Lingua | Prefisso |
| --- | --- |
| 🇫🇷 Francese | `/fr/` |
| 🇩🇪 Tedesco | `/de/` |
| 🇬🇧 Inglese | `/gb/` |
| 🇪🇸 Spagnolo | `/sp/` |
| 🇮🇹 Italiano | `/it/` |
| 🇳🇱 Olandese | `/nl/` |

La lingua dell'interfaccia web della centrale è indipendente dalla lingua utilizzata in Home Assistant.

#### Entità supportate

| Entità | Descrizione | Codice installatore richiesto |
| ----------------------------------- | ----------------------------------------------------------- | :---: |
| `alarm_control_panel.allarme` | Supporta le modalità `armed_away`, `armed_home` e `armed_night` | No |
| `cover.tapparelle` | Apertura, chiusura e arresto. Il controllo della posizione non è supportato. | No |
| `light.luci` | Accensione/spegnimento (lo stato viene mantenuto dall'integrazione. Non è possibile sapere se le luci sono state controllate tramite telecomando, interruttore o un'altra integrazione). | No |
| `binary_sensor.batteria` | Stato aggregato delle batterie | No |
| `binary_sensor.autoprotezione` | Stato della centrale | No |
| `binary_sensor.comunicazione_centrale_sensori` | Stato della comunicazione radio | No |
| `binary_sensor.comunicazione_gsm` | Stato della comunicazione GSM | No |
| `binary_sensor.movimento` | Stato del rilevamento di movimento | No |
| `binary_sensor.porte_o_finestre` | Stato di porte e finestre | No |
| `binary_sensor.telecamera` | Stato della connessione della telecamera | No |
| `sensor.segnale_gsm_5` | Intensità del segnale GSM (/5) | No |
| `sensor.operatore_gsm` | Operatore GSM | No |
| `sensor.ultima_sincronizzazione` | Ultima sincronizzazione con l'allarme (l'ultimo valore viene ripristinato dopo un riavvio) | No |
| `sensor.data_e_ora_della_centrale` | Ultima data e ora lette direttamente dalla centrale (l’ultimo valore viene ripristinato dopo un riavvio) | No |
| `sensor.registro_eventi` | I 10 eventi più recenti del registro della centrale. Lo stato corrisponde all’ultimo evento e l’attributo `events` contiene l’elenco dettagliato | No |

#### Per ogni dispositivo dell'allarme vengono creati i seguenti sensori binari con i relativi attributi:

| Entità | Descrizione – Attributi | Codice installatore richiesto | Controllo PAUSA (codice installatore) |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------- | :---: | :---: |
| `binary_sensor.do_ouvt_xxx` | Contatto porta - Attributi: batteria, comunicazione con la centrale, errore, manomissione, aperto/chiuso, sospeso | No | Sì, se supportato |
| `binary_sensor.do_vitre_ouvt_xxx` | Contatto finestra con rilevamento rottura vetro - Attributi: batteria, comunicazione con la centrale, errore, manomissione, aperto/chiuso, sospeso | No | Sì, se supportato |
| `binary_sensor.do_vitre_ouvt_xxx` | Sensore acustico di rottura vetri - Attributi: batteria, comunicazione con la centrale, errore, manomissione, aperto/chiuso, sospeso | No | Sì, se supportato |
| `binary_sensor.do_gar_xxx` | Contatto porta garage - Attributi: batteria, comunicazione con la centrale, errore, manomissione, aperto/chiuso, sospeso | No | Sì, se supportato |
| `binary_sensor.dm_image_mvt_xxx` | Rilevatore di movimento con acquisizione immagini - Attributi: batteria, comunicazione con la centrale, errore, manomissione, sospeso | No | Sì, se supportato |
| `binary_sensor.dm_mvt_xxx` | Rilevatore di movimento - Attributi: batteria, comunicazione con la centrale, errore, manomissione, sospeso | No | Sì, se supportato |
| `binary_sensor.tr_tel_xxx` | Centrale di allarme - Attributi: batteria, comunicazione con la centrale, errore, manomissione | No | Non disponibile |
| `binary_sensor.tastiera_clv_xxx` | Tastiera - Attributi: batteria, comunicazione con la centrale, errore, manomissione, sospeso | No | Sì, se supportato |
| `binary_sensor.cl_lcd_clv_xxx` | Tastiera LCD - Attributi: batteria, comunicazione con la centrale, errore, manomissione, sospeso | No | Sì, se supportato |
| `binary_sensor.sir_ext_xxx` | Sirena esterna - Attributi: batteria, comunicazione con la centrale, errore, manomissione, sospeso | No | Sì, se supportato |
| `binary_sensor.sir_int_xxx` | Sirena interna - Attributi: batteria, comunicazione con la centrale, errore, manomissione, sospeso | No | Sì, se supportato |
| `binary_sensor.rilevatore_fumo_xxx` | Rilevatore di fumo - Attributi: batteria, comunicazione con la centrale, errore, sospeso | No | Sì, se supportato |
| `binary_sensor.tc_multi_tlcmd_xxx` | Telecomando multicanale - Attributi: comunicazione con la centrale, sospeso | No | Sì, se supportato |
| `binary_sensor.tc_4_tlcmd_xxx` | Telecomando allarme multizona - Attributi: comunicazione con la centrale, sospeso | No | Sì, se supportato |
| `binary_sensor.badge_bdg_axxx` | Badge RFID - Attributi: comunicazione con la centrale, sospeso | No | Sì, se supportato |

Gli attributi sono visibili nel menu **"Dettagli"**.

<img width="160" height="243" alt="image" src="https://github.com/user-attachments/assets/1fd0de09-5f3e-4dc0-b147-bb55593adf45" />

<img width="526" height="301" alt="image" src="https://github.com/user-attachments/assets/50ad793d-bddc-44b5-915a-b569b7cb5050" />

#### Pulsanti supportati

| Entità | Descrizione | Codice installatore richiesto |
| ----------------------------------- | ----------------------------------------------------------- | :---: |
| `button.reimposta_errore_allarme` | Ripristina gli errori di allarme (movimento, apertura e manomissione) | No |
| `button.reimposta_errore_collegamento_radio` | Ripristina gli errori di comunicazione radio tra la centrale e i sensori | No |
| `button.reimposta_errore_batterie` | Ripristina gli errori delle batterie | No |
| `button.aggiorna_dati` | Aggiorna i dati della centrale | No |
| `button.leggi_data_e_ora_della_centrale` | Legge la data e l’ora attualmente memorizzate nella centrale | Sì |
| `button.sincronizza_data_e_ora_della_centrale` | Sincronizza data e ora della centrale con data e ora locali di Home Assistant | Sì |
| `button.apri_memoria_di_abbinamento` * | **Apertura della memoria** — Mette la centrale in pausa per 2 minuti per la manutenzione, come la sostituzione delle batterie; permette anche l'abbinamento di nuovi dispositivi. | Sì |
| `button.chiudi_memoria_di_abbinamento` * | **Chiusura della memoria** — Termina la modalità memoria/pausa della centrale. | Sì |



*Gli ID delle entità sono esempi; Home Assistant può generarne di localizzati. Sono necessarie le credenziali installatore e l'allarme disinserito. La centrale non dispone di un interruttore PAUSA né di uno stato memoria leggibile.

#### ⏸️ Pausa / riattivazione degli elementi:

Se sono configurate le credenziali **Installatore**, l'integrazione crea uno switch `(PAUSA)` per ogni elemento compatibile nella categoria **Diagnostica** del dispositivo.

- **ON**: elemento attivo
- **OFF**: elemento in pausa
Il comando utilizza temporaneamente l'account **Installatore**, quindi riconnette automaticamente l'account **Utente**.
La pagina *Elenco elementi* dell'utente **Installatore** viene rilevata con fallback tra `/fr/i_listelmt.htm` e `/i_listelmt.htm` per migliorare la compatibilità tra diverse generazioni di centrali.

⚠️ Se l'URL della tua centrale è diverso, fammelo sapere così potrò aggiornare l'integrazione.

Le icone corrispondono a quelle dei relativi sensori binari.

> Le centrali Somfy consentono una sola sessione alla volta. L'integrazione gestisce automaticamente il cambio temporaneo di sessione durante la pausa o la riattivazione di un elemento.

| Interruttore PAUSA dell'elemento | Codice installatore richiesto |
| --- | :---: |
| Solo elementi compatibili | **Sì** |

#### 🔄 Intervalli di aggiornamento dinamici:
Gli intervalli di aggiornamento per lo stato di allarme inserito e disinserito sono disponibili anche come due entità `number`. I relativi valori possono essere modificati direttamente dall'interfaccia o tramite un'automazione per adattare dinamicamente la frequenza di interrogazione della centrale e [ridurre il consumo delle batterie](https://github.com/AuroreVgn/somfy-protexial/wiki/Optimisation-de-la-dur%C3%A9e-de-vie-des-piles-de-la-Centrale#avec-un-intervalle-de-rafraichissement-variable).

I valori selezionati vengono conservati dopo il ricaricamento dell’integrazione o il riavvio di Home Assistant.


#### ⚙️ Impostazioni generali della centrale:

Se sono configurate le credenziali **Installatore**, l’integrazione consente anche di leggere e modificare diverse impostazioni generali della centrale da Home Assistant. Le entità vengono create solo se l’impostazione corrispondente è disponibile sulla centrale.

| Entità | Descrizione | Parametro Somfy | Codice installatore richiesto |
| ------ | ----------- | --------------- | :---: |
| `number.ritardo_di_ingresso` | Ritardo di ingresso, da 1 a 60 secondi | `tempoentree` | Sì |
| `switch.ding_dong_sulla_sirena_interna` | Attiva o disattiva DING DONG sulla sirena interna | `kiela` | Sì |
| `switch.segnale_acustico_del_trasmettitore` | Attiva o disattiva il segnale acustico del trasmettitore | `bipontransmiter` | Sì |
| `select.livello_dei_segnali_acustici_delle_sirene` | Livello dei bip: Basso, Medio o Alto | `biplevel` | Sì |
| `select.livello_sonoro_delle_sirene` | Livello sonoro delle sirene: Basso, Medio o Alto | `sirenlevel` | Sì |

Le modifiche vengono effettuate tramite l’account **Installatore**. Prima di ogni scrittura, l’integrazione rilegge il modulo di configurazione corrente della centrale e modifica solo l’impostazione richiesta, preservando tutte le altre impostazioni.

Il pulsante **Leggi data e ora della centrale** legge l’ora realmente memorizzata nella centrale e aggiorna il sensore dedicato. **Sincronizza data e ora** copia la data e l’ora locali di Home Assistant nella centrale. Anche queste funzioni utilizzano l’account **Installatore**.

#### 📜 Registro eventi:

L’integrazione espone il **registro eventi** della centrale tramite un sensore dedicato. I **10 eventi più recenti** sono disponibili nell’attributo `events` con data, ora, evento, elemento interessato e codice Somfy. Lo stato del sensore corrisponde all’evento più recente.

Il registro viene letto con l’account **Utente**, in sola lettura, senza utilizzare l’account Installatore. Viene aggiornato al massimo una volta ogni 5 minuti per limitare le richieste alla centrale. In caso di errore temporaneo di lettura, vengono mantenuti gli ultimi eventi conosciuti.

<a name="toc-section-3"></a>

## 📦 Installazione

### Opzione A — Marketplace di Home Assistant (HACS Default) — consigliata

Somfy Protexial è ora inclusa nel catalogo ufficiale HACS Default. Nelle versioni di Home Assistant che includono il Marketplace:

1. Aprire **Impostazioni → Marketplace**.
2. Cercare **Somfy Protexial**.
3. Aprire la scheda e selezionare **Installa**.
4. Seguire le istruzioni mostrate da Home Assistant.
5. Aggiungere l'integrazione da **Impostazioni → Dispositivi e servizi → Aggiungi integrazione → Somfy Protexial**.

### Opzione B — HACS classico

Se si utilizza ancora l'interfaccia classica di HACS, installare l'integrazione tramite questo pulsante:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?category=integration&repository=somfy-protexial&owner=AuroreVgn)

Oppure aggiungerla manualmente in HACS:

1. Aprire **HACS → Integrazioni → ⋮ → Repository personalizzati**.
2. Aggiungere `https://github.com/AuroreVgn/somfy-protexial`.
3. Selezionare la categoria **Integrazione**.
4. Scaricare **Somfy Protexial**.
5. Riavviare Home Assistant se necessario, quindi aggiungere l'integrazione da **Impostazioni → Dispositivi e servizi**.

### Opzione C — Installazione manuale

1. Scaricare l'archivio dell'[ultima release](https://github.com/AuroreVgn/somfy-protexial/releases/latest).
2. Nella cartella contenente `configuration.yaml`, creare `custom_components` se necessario.
3. Creare `custom_components/somfy_protexial`.
4. Copiare in questa cartella il contenuto del componente `somfy_protexial`.
5. Riavviare Home Assistant e aggiungere l'integrazione da **Impostazioni → Dispositivi e servizi**.


<a name="toc-section-4"></a>

## ⚙️ Configurazione

- Aggiungere l'integrazione utilizzando [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=somfy_protexial) oppure manualmente.
- Impostazioni → Dispositivi e servizi → + Aggiungi integrazione → Somfy Protexial

### 1. Indirizzo della centrale

- Inserire l'URL dell'interfaccia web locale della centrale:
  `http://192.168.1.234` oppure `http://192.168.1.234:9876`

</br>

<img src="assets/welcome.png" width="50%"><img src="assets/login_io.jpeg" width="50%">

### 2. Credenziali utente

- Utente: `"u"` (**mantenere il valore precompilato**)
- Password: inserire la password normalmente utilizzata.
- Codice di autenticazione: inserire il codice della scheda di autenticazione corrispondente alla richiesta visualizzata.

<img src="assets/step2.png" width="50%">

### 3. Configurazione aggiuntiva

Le diverse modalità di inserimento utilizzano le zone configurate nella centrale Somfy:

- **Modalità assenza** (sempre configurata): zone A+B+C
- **Modalità notte** (opzionale): zone A, B, C, A+B, B+C o A+C
- **Modalità presenza** (opzionale): zone A, B, C, A+B, B+C o A+C


**Sensori dedicati all’apertura** (attivati per impostazione predefinita): questa opzione crea un sensore binario separato per ogni dispositivo di apertura compatibile. Il suo ID entità riprende quello del sensore generale aggiungendo il suffisso `_opening`. Indica esclusivamente lo stato fisico: `on` quando l’apertura è aperta e `off` quando è chiusa. Il sensore generale mantiene il comportamento attuale, inclusi i guasti e la memoria di intrusione. L’opzione può essere modificata durante la configurazione iniziale o successivamente dal menu con l’icona a ingranaggio dell’integrazione. Riutilizza i dati già acquisiti dall’integrazione e non aggiunge richieste alla centrale.

**Codice di inserimento/disinserimento:** se specifichi un codice, resta sempre obbligatorio per il disinserimento. L’opzione **Richiedi il codice per l’inserimento** permette di scegliere se deve essere richiesto anche durante l’inserimento.

**Intervalli di aggiornamento:** due intervalli, ciascuno da 0 secondi* a 24 ore (86.400 secondi):
- **allarme inserito** (almeno una zona inserita): predefinito 60 secondi (un intervallo più breve non è consigliato, perché l'interfaccia web della centrale potrebbe diventare instabile);
- **allarme disinserito**: predefinito 900 secondi (15 min), per ridurre il consumo delle batterie della centrale.

L'integrazione passa automaticamente da un intervallo all'altro dopo ogni aggiornamento.
*Il valore `0` disabilita l'aggiornamento automatico. Il pulsante **Aggiorna dati** consente di forzare una sincronizzazione manuale in qualsiasi momento. Entrambi i valori possono essere modificati dinamicamente tramite due entità `number`.

> [!NOTE]
> L'inserimento e il disinserimento tramite Home Assistant vengono rilevati immediatamente. Se l'allarme viene inserito al di fuori di Home Assistant (tastiera, telecomando o app Somfy) mentre è disinserito, la modifica viene rilevata solo al successivo aggiornamento (al massimo dopo l'intervallo previsto per l'allarme disinserito) oppure premendo il pulsante **Aggiorna dati**.

**Account Installatore (opzionale):** inserire il nome utente (predefinito `i`) e la password Installatore solo se si desidera utilizzare gli switch `(PAUSA)` per mettere in pausa o riattivare singoli elementi. Il normale controllo dell'allarme continua a utilizzare l'account **Utente**. L’account Installatore è necessario anche per leggere e sincronizzare data/ora e per le impostazioni generali della centrale descritte sopra.
<a name="toc-section-5"></a>

## ⚠️ Note

### Scheda Lovelace per Home Assistant (stato e controllo)

È stata sviluppata una [scheda Lovelace](https://github.com/developpeurbox/somfy-protexial-card) dedicata a questa integrazione.

### Scheda Mushroom Template (dettagli dei dispositivi)

È disponibile [qui](https://github.com/AuroreVgn/somfy-protexial/blob/main/assets/Template%20Home%20Assistant) un modello Home Assistant per visualizzare ciascun dispositivo dell'allarme con i relativi attributi (batteria, comunicazione, ecc.).

<img width="485" height="127" alt="image" src="https://github.com/user-attachments/assets/d4f385c0-0171-4968-b369-c4cb86d8409e" />

### Compatibilità delle versioni

L'elenco delle versioni compatibili riportato all'inizio di questa pagina **non è esaustivo**. È possibile che questa integrazione sia compatibile anche con altre versioni delle centrali Somfy. Se hai testato con successo un'altra versione, fammelo sapere!

L'anno o la generazione dell'interfaccia web della centrale è riportato nella parte inferiore delle pagine:

<img src="assets/version.png" width="30%">

Alcune centrali mettono inoltre a disposizione la versione del firmware tramite il seguente URL:

*http://192.168.1.234/cfg/vers*

oppure

*http://192.168.1.234:9876/cfg/vers*

### Utilizzo dell'interfaccia web originale

⚠️ **La centrale supporta una sola sessione utente alla volta. Se desideri utilizzare l'interfaccia web originale, dovrai disabilitare temporaneamente questa integrazione.**

### Utilizzo dell'applicazione mobile originale

⚠️ L'app ufficiale **Somfy Alarme** può continuare a essere utilizzata anche quando questa integrazione è attiva.

⚠️ L'applicazione 'Somfy Alarme' non funzionerà più una volta [disattivati i server Somfy](https://github.com/AuroreVgn/somfy-protexial/wiki/Arr%C3%AAt-de-la-2G-et-des-serveurs-alarmsomfy.eu-%E2%80%90-%C3%A9tude-d'impact-et-solution#arr%C3%AAt-des-serveurs-somfyalarmeu).

### Riconfigurazione dell'integrazione

L'integrazione supporta la riconfigurazione completa direttamente dall'interfaccia grafica di Home Assistant.

<a name="toc-section-6"></a>

## 🤝 I contributi sono i benvenuti!

Se desideri contribuire al progetto, consulta le [Contribution guidelines](CONTRIBUTING.md).

<a name="toc-section-7"></a>

## 🙏 Crediti

Questa integrazione è basata principalmente sul lavoro di [@Ludeeus](https://github.com/ludeeus) e sul progetto [integration_blueprint][integration_blueprint].

---

[integration_blueprint]: https://github.com/custom-components/integration_blueprint
[hacs]: https://hacs.xyz
[hacsbadge]: https://img.shields.io/badge/HACS-Custom-orange.svg?style=flat-square
[license-shield]: https://img.shields.io/github/license/the8tre/somfy-protexial.svg?style=flat-square
[maintenance-shield]: https://img.shields.io/badge/maintainer-%40the8tre-blue.svg?style=flat-square
[releases-shield]: https://img.shields.io/github/v/release/AuroreVgn/somfy-protexial.svg?style=flat-square
[releases]: https://github.com/AuroreVgn/somfy-protexial/releases
[user_profile]: https://github.com/AuroreVgn
