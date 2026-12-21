# SoftWar AR · Alfa 1

[Scarica i pacchetti](https://github.com/microdevnewera/SoftwarAR/releases/tag/v1.0.0-alpha.1) · [Guida e crediti](https://github.com/microdevnewera/SoftwarAR/blob/main/README.md)

Tutti i pacchetti sono in fase alfa. Per scaricarli accetta l’invito al repository e accedi a GitHub.

## Prima partita

1. **Android** — Scarica SoftWar-AR.apk. Abilita la fotocamera e prova SOLO. **iPhone** — Contatta l’organizzatore per la registrazione. L’IPA di sviluppo richiede una firma valida per il tuo iPhone.
2. **SOLO** — Gioca in orizzontale, in uno spazio libero. La partita termina a zero PF. Dopo ogni orda scegli tra +35 PF e +25 scudo.
3. **FFA** — Per un duello tra iPhone e Android usa Prisma base. Collegati alla rete dell’host oppure attiva Tailscale con accesso autorizzato al server. Inserisci l’IPv4 comunicato dall’host. Uno crea la stanza e l’altro inserisce il codice di quattro caratteri. Usate lo stesso server.
4. **3V3** — Prova sperimentale per sei iPhone. Segui le indicazioni di calibrazione. Il riconoscimento dipende dall’inquadratura e può sbagliare con giocatori allineati.

## Funzioni dei client

| Funzione | iOS 1.0 build 6 | Android 1.0-alpha.1 |
| --- | --- | --- |
| SOLO offline | ARKit, quadricotteri 3D | Fotocamera, giroscopio e grafica 2D |
| Droni e danni | Orde, traccianti, archi direzionali, plasma e disturbo | Versione semplificata degli stessi attacchi |
| Armeria | 23 armi base e 4 varianti | 23 armi base e 4 varianti con anteprime |
| Varianti | Ultima parola, Falco lunare, Aculeo, Asso di spade | Stessi nomi e cadenze, effetti speciali SOLO incompleti |
| Controlli | Mira regolabile, fuoco, ricarica, dotazioni, controller BLE in SOLO | Touch, mira, fuoco e ricarica |
| FFA | Rilevamento sul dispositivo | Duello con un volto rilevato al centro. Senza rilevamento compatibile si può solo assistere |
| 3V3 | Sperimentale | Assente |

## Server e test

- **Raspberry Pi OS** — Python 3.9 o successivo. Verificata una stanza con un client LAN e uno Tailscale sullo stesso server. L’integrazione Home Assistant è attiva sull’installazione dell’organizzatore e non è inclusa nell’archivio portatile.
- **macOS Apple Silicon** — Apri Avvia.command dopo aver estratto tutto. Il test locale ha ricevuto 240 risposte su 240.
- **Windows x64** — Estrai tutto e apri Avvia.cmd. Runtime incluso. Archivio controllato, prova su Windows ancora da eseguire.

I server usano UDP 42770, stanze con codice, sblocco armeria dalla console locale e impostazioni di frequenza e rientro. Ogni host gestisce le proprie stanze. L’accesso a GitHub e quello a Tailscale sono separati.

La build iOS è stata installata su iPhone 16 Pro. La firma dell’APK è stata verificata. Il test su Xiaomi e la partita completa tra i due telefoni restano da eseguire.

## Segnalazioni

Indica modello del telefono, versione del sistema, modalità, arma e passaggi per riprodurre il problema. Evita di pubblicare UDID, codici amministratore o immagini di altre persone.
