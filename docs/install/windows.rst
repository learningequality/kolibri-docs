.. _win:

Windows
=======

Compatibility
-------------

* Supported: Windows 7, 8.1, 10 and 11, with IE 11+, Chrome or Firefox.
* **Not supported:** Windows XP cannot be used to install Kolibri server, but could potentially work as a client device if the browsers are `as up-to-date as possible <https://support.mozilla.org/en-US/questions/1173904>`_.


Install
-------

#. Download the `Windows installer <https://learningequality.org/download/>`_ for Kolibri **version** |version-b|.
#. Double-click the downloaded ``.exe`` file, and confirm the Windows permission prompt to run the installer as administrator.
#. Select the language for the installation.
#. Follow the instructions in the Kolibri installation setup wizard. In the **Installation Type** and **Additional icons** options you can choose:

   * **Run Kolibri automatically when the computer starts**, to install Kolibri as a service that starts with Windows, for all the users of the computer. You can change this later in the :ref:`Kolibri taskbar options <access_win>`.
   * **Create a desktop icon**.

#. Click :guilabel:`Install` and wait until the installation finishes. Keep the **Launch Kolibri** option checked on the last page of the wizard.
#. Kolibri will start and open in its own app window. This may take a moment, so please be patient.
#. Proceed with the :ref:`setup_initial` of your facility.

.. TODO(verify): the installer pages and their exact labels (language, additional tasks, Install, finish page with **Launch Kolibri**), and if the Windows permission prompt is shown.

.. warning:: Windows firewall may prompt you to allow Kolibri to run. Click **Allow access** to accept and proceed.

	 .. figure:: /img/windows-firewall.png
	  :alt: Windows security alert window that opens when Windows firewall needs your permission to allow the Python process, needed to run Kolibri, to be executed on your computer.

	  Allow the Python process needed to run Kolibri.

.. TODO(verify): the Windows firewall prompt with the new app (the figure still shows the old Python process window).

If an older version of Kolibri is already installed on the computer, the installer will ask if you want to upgrade it. If you run the installer for the same version, it will ask if you want to repair the installation by reinstalling it.


Uninstall
---------

1. Open the Windows Control Panel.
2. Select **Programs and Features** option.
3. Select Kolibri from the list of programs.
4. Click the button :guilabel:`Uninstall/Change` and follow the instructions.
   
.. tip:: At the end of the uninstallation, Kolibri asks if you want to completely remove all the user data: downloaded content, user accounts and progress. This cannot be undone. If you remove the data and install Kolibri again, you will have to go through the :ref:`Initial Setup <setup_initial>` steps from the beginning.


Upgrade
-------

.. warning:: We recommend making sure Kolibri is not running before upgrading.  

To upgrade Kolibri, follow these steps.

#. Download the new version of Kolibri `Windows installer <https://learningequality.org/download/>`_.
#. Double-click the downloaded ``.exe`` file.
#. Follow the instructions in the installation wizard window.
#. Once the installation of the upgrade is finished, Kolibri will auto-start and open in its own app window.
#. Go explore the new and improved Kolibri features.