# Machines-Motion
This is the main repository for the Machines in Motion project.

# How to run it
This should be all the instructions needed to setup and run the project ***Experts In Trains***.

## Basics
1. Startup the MQTT.
   1. From a terminal, navigate to the folder called "mosqito".
   2. Run:
      ```
      docker-compose up -d
      ```

2. Connect your PC to the OpenWrt network ("ItJustWorks" as a password)
   
3. Check IpConfig (or similiar on Mac) and check your IPv4 wifi address 
(Probably can be skipped it is 192.168.1.125 first IP)
   1. Go to 192.168.1.1 (OpenWrt page)
   2. Login, the passes are pinned in ⁠machines-motion-general  (on root)
   3. Change DNS server of TrainServer into your IP

4. Connect the webpage, HTML or npm run (https://github.com/DeividasPetrulis/mim-panel) (docker compose does it)
5. Open Rocrail (will also give project file I think, or a link) and open a correct workspace
   1. Check in Rocrail properties that MQTT is setup (can be skipped, but go back if 4.2 does not work)
   2.  Click Console -> Plan on the webpage, is the plan in there? It should be
6. Plug The board into the socket
   1. Alternatively run https://github.com/takafajamh/LEGO_Train_Controller/tree/main (and add wifi secrets from https://github.com/monii2137/LEGO_Train_Controller, remember to change the name, so it is no longer an example), start Serial in this one

## Here things can change but options!

### Moving train via HTTP:
1. Connect your laptop to OpenWrt
2. Run "trains.local/command/&lt;command&gt;" (usually just trains.local/command/speed 1 60" or ".../speed 2 50" use speed &lt;num&gt; 0 to stop rapidly, stop &lt;train num&gt; to smooth stop)


### Moving trains via Serial (requires connecting board and serial, maybe uploading the code): 
1. Plug board to PC and setup env (look 6.1)
2. When ready send commands in serial the same way you would in HTML (speed 2 60, stop all, etc)

### Running Hall sensors code:
(Currently MQTT code is commented, uncomment it to work with it and test)
1. Setup the PlatformIO env and get https://github.com/Ross74655/Hall-sensors-code
2. It should connect to MQTT (as long as server is on OpenWrt)
3. Talk to Ross/Ramal for more info
