.. _manage_classes_ref:

Classes
#######

You can view, create, copy, rename and delete classes, as well as enroll Kolibri users in them, using the |classes| **Classes** tab in your |facility| **Facility** dashboard. Default view displays the list of all classes in your facility, with the number of enrolled users for each class, and the coaches assigned.

.. figure:: /img/classes.png
  :alt: Open Facility page and navigate to Classes tab to display the list of all the classes, and access the options to manage them.

.. note::
  If you have more than one facility on the device, you must first select a facility. Click on the name of the facility from the list to access its classes.

  .. figure:: /img/select-facility.png
    :alt: After clicking the Facility option in the sidebar, select which one you want to work on.

    Select a facility to access its classes.

To manage Kolibri classes you must sign in as **admin** or **super admin**.

  


Add new class
-------------

To add a new class, follow these steps.

#. Click :guilabel:`NEW CLASS`.
#. Fill in the class name.
#. Click :guilabel:`SAVE` to add the new class, or :guilabel:`CANCEL` to exit.


Copy class
----------

You can create a copy of an existing class, with its learners and coaches, for example to start a new school year or a new program.

#. Click the |optionsVertical| options button of the class in the list, or the :guilabel:`OPTIONS` button on the class page, and select **Copy class**.
#. In the **Copy class** window, the **Class name** field is pre-filled with *Copy of* and the name of the original class. Keep it or write a different name for the new class: it must be different from the names of the existing classes.
#. Select **Copy all learners** to enroll in the new class the same learners as in the original class (selected by default), and **Copy all coaches** to assign the same coaches. The checkboxes show the number of learners and coaches of the original class.
#. Click :guilabel:`MAKE A COPY`. A notification tells you that the class was copied successfully.

.. figure:: /img/copy-class-window.png
  :alt: The Copy class window, with the class name field and the Copy all learners and Copy all coaches checkboxes.


Delete class
------------

To delete a class, follow these steps.

#. Click the |optionsVertical| options button of the chosen class in the list, or the :guilabel:`OPTIONS` button on the class page, and select **Delete class**.
#. Click :guilabel:`DELETE` in the confirmation window to proceed, or :guilabel:`CANCEL` to exit without deleting the class.

.. note::
  Users enrolled in the class you are deleting will not be removed from the database.


Edit class, learners and coaches
--------------------------------

A newly created class does not have any learners or coaches. To edit a class select it from the default view in the |classes| **Classes** tab. In this view, you can change class name, add or remove currently enrolled learners and assign or remove coaches from the class. To enroll learners, assign coaches or remove users for many users and classes at once, use the :ref:`actions of the Users tab <bulk_class_actions>`.

.. figure:: /img/new-class.png
  :alt: New class will have no enrolled learners and no assigned coaches.


.. _enroll_learners:

Enroll learners in class
************************

#. Click the :guilabel:`ENROLL LEARNERS` button on the class details page.

   * List in this view contains all the learners currently **NOT** enrolled for the selected class.
   * You can search for a specific learner by name.

   .. figure:: /img/add-users-to-class.png
    :alt: Class details window in this step displays a list of learners you can add to the class.


#. Use checkboxes to select all the learners in the list, or the search field for specific learners you want to enroll to class.
#. Click :guilabel:`CONFIRM` to finish enrolling the selected learners and return to the main class page.

Remove learners from class
**************************

#. Click :guilabel:`REMOVE` for the chosen learner.
#. Click :guilabel:`REMOVE` to confirm, or :guilabel:`CANCEL` to exit without removing the learner.

   .. figure:: /img/remove-user-from-class.png
     :alt: 

   .. note::
     Learners removed from the class will not be deleted from the database, and you can still access their accounts from the |people| **Users** tab in the |facility| **Facility** dashboard.

.. _assign_coaches:

Assign coaches to class
***********************

1. Click the :guilabel:`ASSIGN COACHES` on the class details page.

   * List in this view contains all the users with *Coach*, *Facility coach* or *Admin* roles.
   * You can search for a specific user by name.
  
   .. figure:: /img/assign-coach.png
     :alt: Class details window in this step displays a list of coaches you can assign to the class.


2. Use checkboxes to select all the users in the list, or the search field for specific users you want to assign as a coach to class.
3. Click :guilabel:`CONFIRM` to finish.

Remove coaches from a class
***************************

#. Click :guilabel:`REMOVE` for the chosen coach.
#. Click :guilabel:`REMOVE` to confirm, or :guilabel:`CANCEL` to exit without removing the coach.

.. note::
  Coaches removed from the class will not be deleted from the database, and you can still access their accounts from the |people| **Users** tab in the |facility| **Facility** dashboard.


Rename class
************

To edit class name, follow these steps.

#. Click the |optionsVertical| options button of the class in the list, or the :guilabel:`OPTIONS` button on the class page, and select **Rename class**.
#. Write the new name in the **Class name** field.
#. Click :guilabel:`SAVE` to confirm the edited information, or :guilabel:`CANCEL` to exit without saving.


.. _print_picture_passwords:

Print picture passwords
***********************

If the facility uses :ref:`picture passwords <picture_passwords>`, you can view and print the passwords of all the learners in a class, to give them to the learners.

#. Open the class page and click the :guilabel:`OPTIONS` button, then select **Print picture passwords**. This option is not available in the options button of the class in the list, and it is not shown if the facility does not use picture passwords.
#. The **All passwords** page lists the **Name**, **Username** and **Password** (3 pictures) of each learner. Click the column headings to sort the list by name or username.
#. Click :guilabel:`PRINT PASSWORDS`. In the **Print passwords** window, choose **Print with images** (default) or **Print with text only**, and check the preview, with the name, username and the 3 numbered pictures of each learner.
#. Click :guilabel:`CONTINUE` to open the print window of your browser, or :guilabel:`CANCEL` to exit. Each learner's name, username and password are printed on a separate card.

.. figure:: /img/all-passwords.png
  :alt: The All passwords page, with the name, username and the 3 pictures of each learner.

.. figure:: /img/print-passwords-window.png
  :alt: The Print passwords window, with the print options and the preview of a learner card.
