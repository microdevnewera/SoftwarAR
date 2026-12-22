# SoftWar AR · Alfa 5.1

**Build di prova per il gruppo privato.** [Scarica i pacchetti](https://github.com/microdevnewera/SoftwarAR/releases/tag/v1.0.0-alpha.5.1). Il file SHA256SUMS.txt contiene le impronte di APK, IPA e archivi server.

| Piattaforma | Disponibilità |
| --- | --- |
| iOS 17+ · 1.0 build 17 | SOLO con ARKit, FFA, 3v3 e host opzionale. IPA con firma di sviluppo. |
| Android · build 13 | SOLO e duello FFA sui dispositivi compatibili con il rilevamento dei volti. APK con firma di prova. |
| Raspberry, Mac e Windows | Server UDP per FFA e 3v3. Il server invia anche il numero del giocatore che ha causato il danno. |

## Novità

In questa revisione, arma e guanti ruotano durante la ricarica. I segmenti del caricatore si illuminano dal basso e uno scatto sonoro segnala il ritorno in posizione. Il movimento si attiva con la ricarica manuale o automatica, anche in mira. Il danno subito non sposta l’arma. Il tempo base resta 0,45 secondi.

I server sono gli stessi della versione 5 e non richiedono un secondo aggiornamento.

- Quattro armi, anteprime in armeria e viste con guanti neri in presa normale e in mira.
- Da 1 a 10 droni iniziali e da 0 a 5 in più per orda. Oltre 10 arrivano rinforzi. Ogni orda aumenta la resistenza dei droni.
- L’inclinazione dell’arma è disattivata all’avvio e si può abilitare sui telefoni con giroscopio.
- Il bordo rosso indica i danni. Se è disponibile una direzione attendibile, un arco segnala la provenienza del colpo.
- Caricatore verticale, secondo comando di ricarica in basso e ricarica automatica a zero colpi. In PvP il server conferma i colpi residui.

## Limiti noti

Su iPhone è stata segnalata una chiusura intermittente durante le orde o la ricarica. La causa è ancora da confermare. Se si ripete, indica al gruppo l’ora, l’arma, l’orda e l’ultimo comando. Evita di pubblicare dati personali o rapporti diagnostici integrali.

Su iOS la scena richiede il tracciamento ARKit. In condizioni di scarsa luce può interrompersi. Su Android i droni hanno grafica semplificata, i perk SOLO sono parziali e il 3v3 non è disponibile. Per il 3v3 servono sei iPhone. La fluidità dipende dal dispositivo. Il pacchetto Windows x64 attende la prova su Windows.
