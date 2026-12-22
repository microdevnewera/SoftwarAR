# SoftwarAR

**SoftWar AR · Alfa 3** — Combattimenti in realtà aumentata e partite tra amici su rete privata.

**[Scarica Alfa 3](https://github.com/microdevnewera/SoftwarAR/releases/tag/v1.0.0-alpha.3)** · [Funzioni disponibili e limiti](ALFA.md)

Apri [Releases](https://github.com/microdevnewera/SoftwarAR/releases) e scarica il pacchetto per il tuo dispositivo. Questa repository raccoglie i pacchetti di prova.

## Anteprime

| iPhone 16 Pro · Ultima parola | Falco lunare · SOLO | Asso di spade · FFA |
| :---: | :---: | :---: |
| <img src="Preview/ultima-parola.png" alt="Schermata iPhone con Fan Fire e danni" width="270"> | <img src="Preview/falco.png" alt="Scheda del Colpo paracausale" width="270"> | <img src="Preview/asso.png" alt="Scheda di Memento Mori e Firefly" width="270"> |

**Xiaomi 11 Lite 5G NE · Android**

![Armeria Android con host Wi-Fi opzionale](Preview/xiaomi.png)

Ultima parola e il menu Android sono schermate dei dispositivi. L’IP mostrato su Android è di esempio. Falco lunare e Asso di spade sono anteprime SwiftUI delle schede, con i controlli di rete omessi.

## Giocare

- **iPhone** · L’IPA 1.0 build 13 ha firma di sviluppo. Sono ammessi solo i dispositivi inclusi nel profilo Apple. [Registrazione iPhone](REGISTRAZIONE-IOS.md)
- **Android** · Installa SoftWar-AR.apk. Concedi l’accesso alla fotocamera. Questa alfa con firma di test supporta SOLO e duelli FFA con rilevamento del volto su dispositivi compatibili. Il rilevamento avviene sul telefono. La grafica è semplificata e il 3v3 richiede il client iOS.

[Danni, perk e colpi per KO](ARMI.md) · [Registrazione iPhone](REGISTRAZIONE-IOS.md) · [Ospitare in LAN](Server/README.md)

In SOLO sopravvivi alle orde, scegli un kit medico o lo scudo e osserva gli archi rossi per individuare la direzione dei colpi. Non serve un server.

Per il multiplayer usa l’IPv4 privato del server in LAN o collegati con Tailscale e inserisci l’IPv4 Tailscale fornito dall’organizzatore. Crea una stanza e comunica il codice di quattro caratteri. Chi entra deve scegliere la stessa modalità sullo stesso server. Ogni server gestisce stanze indipendenti.

### Host mobile opzionale

Per una sfida Wi-Fi senza computer scegli **Ospita su questo iPhone** durante la creazione della stanza o **Ospita 1v1 Wi-Fi** su Android. Comunica ai compagni l’IP mostrato e il codice. Usa Prisma base, senza variante. L’host deve restare in primo piano. Un server dedicato rimane consigliato per le partite competitive.

## [Server locali](Server/README.md)

[Windows x64](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.3/SoftWar-Windows-x64.zip) · [Mac Apple Silicon](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.3/SoftWar-macOS-arm64.zip) · [Raspberry Pi](https://github.com/microdevnewera/SoftwarAR/releases/download/v1.0.0-alpha.3/SoftWar-Raspberry.zip) · [Home Assistant](Server/HomeAssistant/README.md)

In Alfa 3 la connessione avviene tramite IPv4 e UDP 42770. Non è presente il rilevamento automatico Bonjour. Il codice stanza funziona solo sul server che l’ha generato.

### Ospitare una partita

Estrai l’intero archivio. Mantieni aperto il terminale durante le partite.

| Sistema | Avvio |
| --- | --- |
| Windows x64 | Avvia.cmd |
| macOS Apple Silicon | Avvia.command |
| Raspberry Pi OS con Python 3.9+ | python3 desktop.py |

I pacchetti Windows e Mac includono Python. Sono build di prova senza firma commerciale o notarizzazione. Il pacchetto Raspberry contiene gli script Python. Seleziona l’indirizzo LAN del computer e, se serve, il suo indirizzo Tailscale. Limita la porta UDP 42770 ai partecipanti autorizzati. Non pubblicare la porta di gioco su Internet.

Premi Invio per vedere le stanze. Dal terminale del server usa `unlock ABCD` o `lock ABCD` per l’armeria, `hz 20` per la frequenza e `respawn 3` per il rientro. Il codice amministratore del server desktop è temporaneo. Per terminare digita `exit`.

## Verifiche

Ogni release include SHA256SUMS.txt per verificare i file. Il server Mac è stato provato su Apple Silicon. Il server Raspberry è stato provato con client LAN e Tailscale contemporanei. La versione Windows e l’APK attendono una prova su dispositivo.

## Modelli e anteprime

Anteprime renderizzate dai modelli 3D • CC BY 4.0
https://creativecommons.org/licenses/by/4.0/

Hawkmoon — Zaraś Piotr
https://skfb.ly/oDVry

Destiny2 Thorn of Dredgen Yor 荆棘 — DopamineWarlock
https://skfb.ly/oFZEy

Ace of Spades – Darkest Wish — DopamineWarlock
https://sketchfab.com/3d-models/ace-of-spades-darkest-wishdestiny24k2a-a6378ca3dd184b90b06e4177f9115aa5

XYZ Coursework – Hand Cannon Draft — radka.t
https://sketchfab.com/3d-models/xyz-coursework-hand-cannon-draft-bdebc830eab546bdb87c5026d02dfbfd

I nomi nel gioco sono localizzati. I modelli sono stati convertiti e adattati per la visualizzazione in prima persona.
