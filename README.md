# Machines-Motion
This is the main repository for the Machines in Motion project.

# How to run it
This should be all the instructions needed to setup and run the project ***Experts In Trains***.

## Basics
1. Startup the MQTT and webpage (https://github.com/DeividasPetrulis/mim-panel).
   1. From a terminal, navigate to the folder called "mosqito".
   2. Run:
      ```
      docker-compose up -d
      ```

2. Connect your PC to the OpenWrt network ("ItJustWorks" as a password).
   
3. Run the "RemoteSSH.exe" file provided.
   1. Unpack the the provided .7zip package in the folder you wish to run it from.
   2. Double-click the "RemoteSSH.exe". 
   3. If a terminal shows up with information saying what it is doing, then the script is working. The DNS IP address for "_TrainServer_" should have changed now. \
   _Note:_ If a terminal shows up, without briefly showing something, it did not work. The .exe file should be in the same folder as the "_internal" folder.
   
4. Connect to the webpage at "localhost:5173" in a web browser.

5. Open Rocrail (will also give project file I think, or a link) and open a correct workspace.
   1. Check in Rocrail properties that MQTT is setup (can be skipped, but go back if (?.?) does not work).
   2.  Click Console -> Plan on the webpage, is the plan in there? It should be.

6. Plug The board into the socket.
   1. Alternatively run https://github.com/takafajamh/LEGO_Train_Controller/tree/main (and add wifi secrets from https://github.com/monii2137/LEGO_Train_Controller, remember to change the name, so it is no longer an example), start Serial in this one.

## Here things can change but options!

### Moving train via HTTP:
1. Connect your laptop to OpenWrt
2. Run "trains.local/command/&lt;command&gt;" (usually just trains.local/command/speed 1 60" or ".../speed 2 50". \
Use speed &lt;num&gt; 0 to stop rapidly, stop &lt;train num&gt; to smooth stop.


### Moving trains via Serial (requires connecting board and serial, maybe uploading the code): 
1. Plug board to PC and setup env (look 6.1)
2. When ready send commands in serial the same way you would in HTML (speed 2 60, stop all, etc)

### Running Hall sensors code:
(Currently MQTT code is commented, uncomment it to work with it and test)
1. Setup the PlatformIO env and get https://github.com/Ross74655/Hall-sensors-code
2. It should connect to MQTT (as long as server is on OpenWrt)
3. Talk to Ross/Ramal for more info
