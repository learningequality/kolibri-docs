.. _access_win:

Windows
#######

To start **Kolibri** on Windows, double-click the Kolibri desktop shortcut, or select **Kolibri** from the Start menu. You will see the notification message *Kolibri is starting... Please wait.*.

When you see the notification *Kolibri is ready* with the message *Kolibri is running*, Kolibri opens in its own app window. If something goes wrong, you will see the notification *Kolibri is experiencing an error* with the location of the logs.

.. figure:: /img/other-libraries.png
   :alt: The Kolibri app window on Windows, showing the Library page of the Learn app.


.. _win_app_window:

Kolibri app window
******************

The Kolibri app window shows Kolibri without needing a browser. Use the menus at the top of the window:

* **File > Open Kolibri in Browser** opens Kolibri in your default browser, instead of in the app window.
* **File > Open Kolibri Home Folder** opens the folder where Kolibri stores its data on your computer.
* **View** has the options to **Reload** the page, and to zoom: **Actual Size**, **Zoom In** and **Zoom Out**.
* **Help** has links to the **Documentation** and the **Community Forums**, the **Troubleshooting** options **Show Logs** and **Open Developer Tools**, and **About Kolibri…** with the version information.

When you close the window with the X button, Kolibri is not stopped: it keeps running in the background, and you can reopen the window from the Kolibri taskbar icon.


Kolibri taskbar options
***********************

While it is running, **Kolibri** displays an icon in the Windows taskbar (usually at bottom right, near the clock). Click the icon to open the Kolibri app window, or right click it to see the taskbar options.

.. figure:: /img/windows-taskbar-menu.png
   :alt: The Kolibri taskbar menu with the options Open Kolibri App, Open Kolibri App after sign in, Run Kolibri service on Windows startup, and Close.

* **Open Kolibri App** opens the app window, or brings it to the front if it is already open. It is disabled until Kolibri is ready.
* **Open Kolibri App after sign in** is a setting for your Windows user. When it is checked, the Kolibri app window opens every time you sign in to Windows. Uncheck it if you prefer to open the app manually. Kolibri shows a notification when the setting changes.
* **Run Kolibri service on Windows startup** is a setting for the whole computer. When it is checked, the Kolibri server starts automatically with Windows, before anyone signs in, and keeps running for everyone who uses the computer. You need administrator rights to change it. If the installation does not include the Kolibri service, the option is disabled and shows *(Unavailable)*.
* **Close** closes the Kolibri app and removes the taskbar icon. If Kolibri is running as a service, the service is not stopped, and other users of the computer can keep using Kolibri. If it is not, Kolibri stops.

.. note::
  While the Kolibri service is running, each Windows user of the computer (administrator or not) can open and run their own instance of the Kolibri app, which uses their own Windows user name as the Kolibri user name.

.. tip::
  If you close the app window, Kolibri will still be running in the background. Use the taskbar icon to reopen the app window.


.. _ncomputing: 

.. warning::
  In some Windows multi-user environments (for example NComputing), you need to make sure that Kolibri is running **only from the admin account** to avoid having Kolibri started for each login/session. Check the **Run Kolibri service on Windows startup** taskbar option only from the admin account, so that there is a single Kolibri server for the whole computer, and uncheck **Open Kolibri App after sign in** for any other user of virtual desktops.

  It is also recommended that you remove the Kolibri desktop launcher icon from all non admin accounts in this type of setup, and substitute it with a regular shortcut that opens the Kolibri server IP. To add the desktop shortcut follow these steps.

  #. Right click anywhere on the desktop.
  #. Select *New > Shortcut*.
  #. Type in the Kolibri server IP (most probably ``http://127.0.0.1``), save and exit.
  #. Double-click the shortcut to test if it opens the browser and loads Kolibri.

.. note::
  Remember to :ref:`configure other computers <access_LAN>` in the network to access **Kolibri**.