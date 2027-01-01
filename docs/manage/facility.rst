.. _manage_facility_ref:

Facility
########

You can edit facility configuration settings in Kolibri from the |settings| **Settings** tab in your |facility| **Facility** dashboard. Remember that you can also configure :ref:`manage_device_ref` settings. 

.. note::
  If you have more than one facility on the device, you must first select a facility. Click on the name of the facility from the list to access its settings.

  .. figure:: /img/select-facility.png
    :alt: After clicking the Facility option in the sidebar, select which one you want to work on.

    Select a facility to access the configuration settings.


.. note::
  To manage facility settings in Kolibri you must sign in as **admin** or **super admin**.


#. Activate the options you want to make available for the users of your facility. You have the possibility to allow users to:

   * edit their full names and usernames
   * sign in without password (only learners, when the sign-in method is not *Picture password*)
   * download resources (videos, documents, etc.) on their own devices 
   * create accounts on your facility 
   * mark attendance (coaches, facility admins and super admins)
  
#. Click :guilabel:`SAVE CHANGES` to apply and finish.

   .. figure:: /img/manage-facility.png
     :alt: Open Facility page, navigate to Settings tab, and use the checkboxes to activate or deactivate the available options.

     Manage facility configuration settings.

.. _learner_sign_in_method:

Learner sign-in method
**********************

In the **How learners sign in** section of the facility settings you choose how the learners of your facility sign in to Kolibri:

* **Enter username and password**: learners type in their username and password.
* **Enter username only**: learners type in their username only, without a password. This is the same as the previous *sign in without password* option, and it works only for learners. Coaches and admins always need a password. This is the default for facilities that never changed how learners sign in.
* **Picture password**: learners sign in by selecting a sequence of 3 pictures, with the option to use their username instead. Select the information icon next to the option to read **About picture passwords**.

.. figure:: /img/facility-sign-in-options.png
  :alt: The How learners sign in section of the facility settings, with the options Enter username and password, Enter username only and Picture password.

.. _picture_passwords:

Picture passwords
-----------------

Picture passwords are designed for early-literacy learners, who may not be able to read or type a password yet. Kolibri generates and assigns to each learner a unique sequence of 3 pictures. You cannot choose or change it, and it is the same each time the learner signs in.

To use picture passwords, follow these steps.

#. Select the |facility| **Facility** dashboard and open the **Settings** tab.
#. In the **How learners sign in** section, select **Picture password**.
#. Choose the style of the pictures:

   * **Child-friendly icons** (default): the same objects, drawn in a more colorful and engaging style for young learners.
   * **Standard icons**: the same objects in the standard style.

   Select the information icon (**About icon styles**) to display a preview of both styles.

#. Select the **Show icon names** checkbox if you want the name of each picture to be displayed under it.
#. Click :guilabel:`SAVE CHANGES`.

Kolibri automatically assigns a picture password to every learner that already exists in the facility, and to every learner created later. Coaches and admins do not get a picture password: they keep signing in with their username and password.

.. note::
  Picture passwords are available only in facilities with fewer than 1300 learners. If your facility has 1300 learners or more, you cannot turn on *Picture password* or change the sign-in method back to it: the settings page shows the **Setting not available** message with the current number of learners. In a facility that uses picture passwords, when the limit is reached, Kolibri shows the **Learner limit reached** window if you try to add a new learner, with a **Go to Facility settings** button to change the sign-in method.

.. figure:: /img/facility-picture-password.png
  :alt: The How learners sign in section with Picture password selected, and its icon style and Show icon names options.

To give the learners their pictures, :ref:`print the picture passwords of a class <print_picture_passwords>`, or let the coaches :ref:`view and print them <coach_view_passwords>` from the coach dashboard.

If you change the sign-in method back to *Enter username and password* or *Enter username only*, learners sign in the usual way.


Rename facility
***************

To edit facility name, follow these steps.

#. Click on the **Edit** link next to the facility name.
#. Write the new name in the **Facility name** field.
#. Click :guilabel:`SAVE` to confirm the edited information, or :guilabel:`CANCEL` to exit without saving.

.. warning:: Only the facility name will be changed, and the new name will be :ref:`synced and updated <sync_facility>` on other devices linked to this facility.