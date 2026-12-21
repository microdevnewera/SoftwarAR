# Raspberry Pi · Interruttore Home Assistant

Opzionale per Raspberry Pi OS con systemd. Richiede Home Assistant con rete host, comando socat e processo di controllo con UID 0 sul sistema host. Il comando usa un socket Unix locale. Nessuna porta di amministrazione è esposta sulla LAN. Non serve per giocare dal terminale.

## Prima installazione

Estrai il pacchetto in una cartella vuota. Esegui i comandi dalla cartella Server che contiene arena.py e HomeAssistant. Se esiste già un servizio softwar, conserva utente, percorso e impostazioni esistenti. Non avviare anche desktop.py.

1. Sostituisci in HomeAssistant/softwar.service l’indirizzo di esempio 192.0.2.10 con l’IPv4 LAN effettivo del Raspberry. Per la VPN aggiungi alla fine di ExecStart l’opzione `--tailscale` seguita dall’IPv4 Tailscale del Raspberry.
2. Installa i file. Il gruppo e l’utente sono dedicati al server.

```bash
sudo useradd --system --user-group --home-dir /var/lib/softwar --shell /usr/sbin/nologin softwar
sudo install -d -o softwar -g softwar -m 700 /var/lib/softwar /var/lib/softwar/.pulse-lan
sudo install -d -m 755 /opt/softwar
sudo install -m 644 arena.py admin.py arsenal.json HomeAssistant/control.py /opt/softwar/
sudo install -m 644 HomeAssistant/*.service HomeAssistant/*.socket /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now softwar-control.socket
sudo systemctl start softwar.service
systemctl is-active softwar
```

3. Integra il blocco di softwar.yaml nella configurazione di Home Assistant, evitando di duplicare la chiave command_line. Convalida la configurazione prima di ricaricare. Cerca l’interruttore SoftWar AR. Spegnere il server elimina le stanze attive.
4. Per la console leggi il codice locale con `sudo -u softwar cat /var/lib/softwar/.pulse-lan/admin.code` e apri `sudo -H -u softwar python3 /opt/softwar/admin.py`. Mantieni il codice sul Raspberry.

Il servizio di gioco rimane ad avvio manuale tramite interruttore. L’interruttore viene reso disponibile all’avvio. Il portale di registrazione iPhone è separato.
