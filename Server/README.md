# Server locali · SoftWar AR Alfa 5.4

Per SOLO basta il telefono. Per FFA e 3v3 scegli un solo host e comunica ai partecipanti il suo IP privato. Ogni server ha stanze proprie. Il multiplayer usa UDP 42770.

| Host | Download | Avvio |
| --- | --- | --- |
| Raspberry Pi OS | [Pacchetto Raspberry](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-Raspberry.zip) | Estrai, entra in SoftWar-Raspberry ed esegui `python3 desktop.py` con Python 3.9 o successivo |
| Windows x64 | [Pacchetto Windows](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-Windows-x64.zip) | Estrai tutto. Apri Avvia.cmd lasciando runtime al suo posto |
| macOS Apple Silicon | [Pacchetto Mac](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-macOS-arm64.zip) | Estrai e apri Avvia.command nella cartella SoftWarServer |
| Raspberry con Home Assistant | [Pacchetto con servizio e interruttore](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.5.4/SoftWar-Raspberry-HomeAssistant.zip) | Segui la [guida per systemd e Home Assistant](HomeAssistant/README.md) |

Windows e macOS includono Python. Queste build di prova non hanno firma commerciale o notarizzazione. Il pacchetto Raspberry usa il Python del sistema. I sorgenti in questa cartella sono comuni ai tre server.

## Prima partita

1. Inserisci l’IPv4 LAN del computer che ospita la partita. Controlla l’indirizzo suggerito prima di accettare con Invio. 127.0.0.1 serve esclusivamente per prove sullo stesso computer.
2. Per la sola LAN lascia vuoto il secondo campo. Per accettare anche dispositivi autorizzati su Tailscale, inserisci l’IPv4 Tailscale dell’host. LAN e Tailscale condividono le stesse stanze. Consenti UDP 42770 solo ai partecipanti autorizzati. Non inoltrare la porta sul router.
3. Sui telefoni inserisci l’IP raggiungibile, senza numero di porta. Scegli la stessa modalità. Un giocatore crea la stanza e comunica il codice di quattro caratteri agli altri. Prova prima un duello FFA con Ultima parola standard. 3v3 richiede sei client iOS.
4. Mantieni acceso l’host e aperto il terminale. Il codice amministratore compare soltanto nella console di avvio e cambia al riavvio. La versione systemd usa invece un codice locale persistente.

## Console interattiva

| Comando | Risultato |
| --- | --- |
| Invio o `status` | Mostra stanze, partecipanti, PF e KO |
| `unlock ABCD` | Sblocca l’armeria per la stanza ABCD |
| `lock ABCD` | Ripristina la dotazione base |
| `hz 20` | Imposta la frequenza comunicata ai client compatibili. Valori accettati 10, 20, 30, 60 |
| `respawn 3` | Rientro dopo 3 secondi. Intervallo da 1 a 15 |
| `exit` | Chiude il server interattivo e le stanze |

## Se il telefono non si collega

Controlla IP, permessi di rete locale, firewall e isolamento della rete ospiti. Se la porta è occupata, verifica che non sia già in esecuzione un altro server. Con Tailscale verifica anche le regole di accesso del dispositivo.

**Test** — Raspberry verificato su LAN e Tailscale nella stessa stanza. Server provato su Mac Apple Silicon. Il pacchetto Windows è stato controllato come archivio e attende la prova su Windows. Per i test dei sorgenti usa `python3 -m pytest -q` da questa cartella con pytest installato.

## Alternativa su telefono

Con il Wi-Fi attivo si può ospitare una partita in primo piano sul telefono. iPhone ospita FFA o 3v3. Android ospita un duello FFA. Gli altri giocatori selezionano Prisma base e usano l’IP dell’host con il codice stanza. Non è previsto il rilevamento automatico. Le opzioni di amministrazione avanzata restano riservate ai server dedicati.
