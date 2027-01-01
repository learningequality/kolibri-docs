.. _manage_device_ref:

Device
######

You can edit device configuration settings in Kolibri from the |settings| **Settings** tab in your |device| **Device** dashboard. Remember that you can also configure :ref:`manage_facility_ref` settings. 

.. note::
  To manage device settings you must have the appropriate permissions.


.. figure:: ../img/device-settings.png
	:alt: Open the Device page and navigate to Settings tab.

	Configure device settings.

.. warning:: Whenever you change any of the device options, be sure to click the :guilabel:`SAVE CHANGES` button to apply the changes.


Set default language
--------------------

The language you have chosen during the :ref:`setup_initial` will be set as the **default language** for all users who access Kolibri on the server device.

If you want to select a different default language, use the drop-down menu. You can set Kolibri to display in the language defined by the browser content settings, or in any of the :ref:`currently supported languages <languages>`.

.. note::
  All users will still be able to :ref:`change to their own language of preference <change_language>` from the user menu options.

.. _allow_peer_import:


Allow peer import
-----------------

If you have imported resources from an unlisted channel on Kolibri Studio, but you do want to make them available for :ref:`import to other Kolibri server devices <local_network>` (*peers*) in your local network, you can allow it by checking the **Allow other devices on this network to view and import my unlisted channels** checkbox.

If you prefer to keep those resources available only from your own device, be sure to keep that option unchecked.


Set default landing page
------------------------

You can configure the default landing page for learners to be the Kolibri **Sign-in page** or the **Learn** page. 

The first option is recommended when you want to encourage the learners to always start the session in Kolibri with their username (and password, if required) in order to retain the learning progress data. In this case you can also select one of these options:

* **Allow users to explore resources without signing in**, if you want to allow guest browsing.
* **Learners must sign in to explore resources**, if you want to restrict guest browsing and allow learners to access Kolibri only if they sign in.
* **Signed in learners should only see resources assigned to them in classes**, if you don't want to allow free browsing of resources available on your device. In this case learners will only have access to the lessons and quizzes that they have been assigned in their classes when they sign in to Kolibri, and they will not be able to open the |library| **Library** and |bookmark| **Bookmarks** tabs.
  
If your device is located in a less formal learning facility setting (like a library or a community center), where you are not tracking individual learning progress, or you want to encourage self-exploration of channels and resources available on Kolibri, use the |learn| **Learn** page as the default landing page. 

.. _storage:


Primary storage location
------------------------

This section shows the location where channels and resource databases and files are stored. You can add more storage locations, remove them, and change which one is the primary.

Auto-download
-------------

In the **Auto-download** section you can configure the **automatic download and syncing of resources** in lessons and quizzes on :term:`learn-only devices <Learn-only device>`, and the downloads that learners can request themselves.

* Check **Enable auto-download** if you want Kolibri to automatically download the assigned lessons, quizzes, and other resources on the *My downloads* list.
* Check **Allow learners to download resources** if you want to allow users to explore resources they don't have, and mark them for Kolibri to automatically download when they are available in their network. Learners can then :ref:`manage their downloads <learn_my_downloads>` in the **My downloads** page.
* Check **Set storage limit for auto-download and learner-initiated downloads** to prevent Kolibri from using more than a set amount of the remaining storage on the device. Type the limit in gigabytes (**GB**), or use the slider.

Download on mobile connection
-----------------------------

If Kolibri can detect whether the device is using a mobile connection (for example, in the Kolibri app for Android), you can choose between **Do not allow download on a mobile connection** and **Allow download on a mobile connection**. Users with a limited data plan may have to pay extra charges when they download resources on a mobile connection.


Enabled pages
-------------

In the **Enabled pages** section you can check or uncheck the pages that Kolibri makes available to users: **Coach**, **Facility**, **Learn** and **User Profile**. When you uncheck a page, it will become invisible to users even if they have permission to access it.

When you save the changes, Kolibri asks you to confirm the **Server restart**. Anyone using Kolibri on this server at that moment will temporarily be unable to use it, so it is better to do this during low server usage times.


.. _lod_users:

Users on a learn-only device
----------------------------

On a :term:`learn-only device <Learn-only device>`, a super admin can manage the users of the device from the |people| **Users** tab in the |device| **Device** page. You can import more user accounts from a facility on a server device, without going again through the initial setup, and you can remove users from the device.

.. note::
  Learn-only devices only have the features for learners enabled. If you import a coach or admin account, Kolibri shows a **Device limitations** message, to let you know that only the learner features will be available on this device.

Import a user
*************

#. Click the :guilabel:`IMPORT USER` button.
#. Select the learning facility that has the user account, and click :guilabel:`CONTINUE`. If your learning facility is not listed, click *Don’t see your learning facility?* to select a different device. It must have Kolibri version 0.15 or greater.
#. Enter the username and password of the account that you want to import, and click :guilabel:`IMPORT`.

   If you do not have the user credentials, you can use an admin account instead: enter the username and password of a facility admin or a super admin of the facility, select the user from the list, and click :guilabel:`IMPORT`.

#. If the user is a coach or an admin, read the **Device limitations** message and confirm the import.

Imported users are marked as *Imported* in the list.

.. figure:: /img/device-users-tab.png
   :alt: The Users tab of a learn-only device in the Kolibri app, with the Import user button and a list of users.

Remove a user
*************

#. Click the :guilabel:`REMOVE` button next to the user.
#. In the **Remove user** window, read the message and click :guilabel:`REMOVE USER` to confirm.

If you remove a user from the device, you can still access their account and all their synced data on the server.

.. warning::
  Make sure that all the data you want to keep has been synced before removing a user. You will permanently lose any data that has not been synced.

.. note::
  You cannot remove the only super admin of the device. Give or transfer the super admin permissions to another user of the device first, with the :guilabel:`EDIT ADMIN PERMISSIONS` button.