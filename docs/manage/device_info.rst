.. _device_info:

Device info
###########

To view detailed info about the device where Kolibri is running, use the |deviceInfo| **Info** tab in the |device| **Device** dashboard . This information will be useful in case you need to report an issue with Kolibri on the :ref:`Learning Equality Community Forums <forums>`. 

#. Click the **Show** link to open the *Advanced* device info.
#. Make note or copy the following device details to clipboard.

   * Server IP/URL(s)
   * Kolibri version
   * Operating system
   * Installer type
   * Database path
   * Device name
   * Free disk space
   * Server time
   * Server timezone

   In **Server URLs** you will find the IP addresses of the device and also the addresses that use the name of the device, for example ``http://schoolserver1.local:8080``, that other devices in the same network can use to open Kolibri.

#. To change the name of the device, sign in as a **super admin**, click the **Edit** link next to **Device name**, type the new name in the **Device name** window and click :guilabel:`SAVE`. As you type, Kolibri shows the address where the device will be reachable with that name, and the addresses in **Server URLs** are updated with the new name.

.. TODO(verify): ask the dev team, at the end of the 0.20 pass: what is the generic ``http://kolibri.local:8080`` address that is also listed in **Server URLs** for, when several devices run Kolibri in the same network? Mention it in the docs only after that.

.. figure:: ../img/device-info.png
  :alt: Open the Device page and navigate to the Info tab to find out the extended device info.

  Find out the extended device info in the Device > Info tab.