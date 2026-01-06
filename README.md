# Homeassistant ESP/POS integration
This integration allows you to connect an ESC/POS Printer with Ethernet or WiFi interface to your HomeAssistant Server.

This integration was mostly vibe-coded because I needed to get it up and running asap, therefore it is not commented yet and is still very much **Work in Progress. Use at your own risk** 


# Setup and usage
The installation is straight forward:

1. Clone this repository
2. Create a folder called `ha_escpos` in the  `custom_components`-Folder of your HA instance
3. Place the contents of this repository into the `ha_escpos` folder
4. Restart your HA-Server

## Setting up a Printer
1. Go to the integrations tab of your HA-Server
2. Click "Add Integration"
3. search for "ESC/POS"
4. Select "ESC/POS Network Printer"
5. Enter the IP and, if neccesary, the port of the printer
6. Hit OK