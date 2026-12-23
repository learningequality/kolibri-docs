
.. _provision:

Hard drive provisioning for multiple Kolibri servers
====================================================

This tutorial will help you to prepare for the Kolibri implementation where you need to install and provision several Kolibri server devices with the same channels.

Provisioning multiple servers with software and channels is **going to take some time** regardless of the chosen procedure.

You will need an **active Internet connection only to preload channels on the first server device**. Provisioning the rest of the servers can be accomplished offline, or just within the working local network.

Required hardware
-----------------

#. Laptops and/or other devices to host Kolibri servers.

#. For provisioning you have the option to use:

   * Fast USB 3 external drive(s). USB 2 can work too, but we recommend using more than one USB 3 drives for fastest results.

     **OR**

   * Working LAN (cabled is preferable to wireless, and ideally via a router that supports Gigabit ethernet).

#. Active Internet connection to download the installer and preload channels on the first (“main”) server.

We recommend you install and preload channels on one server (referring to it as the *main* for the purpose of this procedure), and then copy the required folder structure to the rest of the devices.

Copying the folders with channels from the main server hard drive to others via the USB 3 external drive might be faster, but copying via the cabled LAN connection may be done in parallel (from main to several others at the same time). You can combine these two options for the fastest results, if you have access to both cabled LAN and the USB external drives.

Provision the main server
---------------------------

#. Install Kolibri on the main server by following the steps for your :ref:`chosen platform <install>`. On Windows, **uncheck** the option **Run Kolibri automatically when the computer starts** in the installer, so you can stop Kolibri from the taskbar menu without having to stop the Windows service.

   .. TODO(verify): confirm on a Windows VM that, without this option, **Close** in the taskbar menu stops Kolibri and the data folder can be replaced.
#. Proceed with the :ref:`setup_initial` of the facility on the main server.
#. :ref:`Import the desired channels <import_studio>` to preload it on the main server.


Kolibri folder structure
************************

At this point you have the main server set-up and preloaded with channels. Before you proceed to copy the channels and the database to the rest of the server devices, let’s get familiar with the Kolibri folder structure.

* On Windows, the main server database and all the files related to the channels are stored in the hidden folder ``C:\ProgramData\kolibri`` (if your main hard drive is ``C:``), shared by all the users of the computer. To see the ``ProgramData`` folder in File Explorer, open the **View** menu and select **Show > Hidden items**.

* On Linux the ``.kolibri`` folder is located inside your user home folder.

  .. figure:: /img/linux.kolibri.png
    :alt:

    Find the `.kolibri` folder on Linux.


In the rest of this tutorial, the **Kolibri home folder** is the ``kolibri`` folder in ``C:\ProgramData`` on Windows, or the ``.kolibri`` folder on Linux.

The contents of the Kolibri home folder is the same for all platforms. Inside you can see the main database file ``db.sqlite3``, and the subfolder named ``content`` which contains 2 subfolders: ``databases`` with the separate database for each of the channels imported into Kolibri, and the ``storage`` folder with all the resources files.

.. figure:: /img/db-and-content.gif
    :alt:

    Find the folder with channel's databases and resources.


Prepare the Kolibri home folder for copying
*******************************************

Before you proceed to copy the Kolibri home folder from the main server hard drive (which already contains channels), to the rest of the server devices for your implementation, you need to **deprovision** (that is, empty out) the user database.

.. warning:: This is a critical step, to ensure that each destination server has a unique **Facility ID** (and name) associated with it.

#. Stop Kolibri server.

   * On Windows, right-click the Kolibri icon in the Windows taskbar (usually at bottom right, near the clock), and select **Close**.
   * On Linux, open the Terminal and run:

     .. code-block:: bash

        kolibri stop

#. Open the Terminal on Linux or the :ref:`command prompt on Windows <command_line>`, and run the command to empty the user database.

   .. code-block:: bash

      kolibri manage deprovision


   You will have to confirm twice by typing ``yes`` and pressing the :guilabel:`Enter` key.


Copy the channels to other server devices
-----------------------------------------

.. warning::
   #. Independent from the copying procedure you decide to use, you should first proceed to :ref:`install Kolibri <install>` on each of the destination devices, following the same steps as for the main server (on Windows, **uncheck** the option **Run Kolibri automatically when the computer starts**), **but you don’t need to go through the Initial Setup**.

   #. After the installation you must **stop Kolibri** on the destination device, before you proceed to copy the channels.

      * On Windows you need to right-click the Kolibri icon in the Windows taskbar (usually at bottom right, near the clock), and select **Close**.

        .. figure:: /img/windows-taskbar-menu.png
          :alt: When you right-click the Kolibri taskbar icon, you can see the taskbar options, including Close.

          Stop Kolibri from the taskbar options.

      * On Linux you need to run ``kolibri stop`` or ``sudo service kolibri stop`` (if you installed Kolibri to run as the system service).


Use the external USB drive to copy channels
*******************************************

#. Copy the Kolibri home folder from the main server hard drive, and paste it on the external USB drive.
#. Copy the Kolibri home folder from the USB drive, and paste it on the destination device hard drive.

   .. note:: On Windows you need to copy the **contents** of the ``kolibri`` folder (not the folder itself) into the ``C:\ProgramData\kolibri`` folder on the destination device. On Linux you need to copy the ``.kolibri`` folder inside the home folder of the user who installed Kolibri, or is the owner of the Kolibri system service.

   .. warning:: You should see an alert message that the files or the folder already exist on the destination device: choose the option to replace (overwrite) them.


Use the cabled LAN connection to copy channels
**********************************************

#. Connect all the devices, main server and the others where you need to copy the channels on, to the same local area network (LAN).

   Configure the network access on the main server, so the rest of the devices can:

   * See it among their Network locations in the Windows Explorer
   * Open it and freely browse its shared folders (the Kolibri home folder should be shared)

#. Use the Windows or File Explorer on each destination device to copy the Kolibri home folder from the main server hard drive, and paste it on the destination device hard drive.

   .. note:: On Windows you need to copy the **contents** of the ``kolibri`` folder (not the folder itself) into the ``C:\ProgramData\kolibri`` folder on the destination device. On Linux you need to copy the ``.kolibri`` folder inside the home folder of the user who installed Kolibri, or is the owner of the Kolibri system service.

   .. warning:: You should see an alert message that the files or the folder already exist on the destination device: choose the option to replace (overwrite) them.

#. You should be able to access the main server from several other destination servers through the LAN, and copy the Kolibri home folder at the same time.


Restart Kolibri servers on destination devices
**********************************************

* On Windows double-click the Kolibri icon on the desktop to start Kolibri after copying channels. You will see the notification message *Kolibri is starting, please wait…*. When you see the next notification that *Kolibri is running…*, Kolibri will open in the browser with the URL ``http://127.0.0.1:8080``.
* On Linux open the Terminal and run ``kolibri start`` or ``sudo service kolibri start`` (if you installed Kolibri to run as the system service).

Since the deprovision command emptied the user database on the main server, you will need to perform  the :ref:`setup_initial` on each destination device to set their Facility name and the super admin account. The Facility name could be the name of the learning center or school in which the respective server will be implemented.
