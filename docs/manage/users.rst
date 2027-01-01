.. _manage_users_ref:

Users
#####

You can search for, filter, add, edit and delete user accounts in Kolibri from the |people| **Users** tab in your |facility| **Facility** dashboard. You can also enroll users in classes, assign coaches to classes, and delete users, for many users at once.

.. figure:: /img/users-tab.png
  :alt: The Users tab of the Facility dashboard, with the list of users, the search box, the Filter link and the action buttons above the table.

.. note::  If you have more than one facility on the device, you must first select a facility. Click on the name of the facility from the list to access its users.

.. figure:: /img/select-facility.png
  :alt: After clicking the Facility option in the sidebar, select which one you want to work on.

  Select a facility to access its users.

Remember that to manage Kolibri users you must sign in as **admin** or **super admin**.


Create a new user account
-------------------------

To create a new user account, follow these steps.

#. Click the :guilabel:`NEW USER` button. On a small screen you will find it in the :guilabel:`OPTIONS` menu.
#. In the **Create new user** side panel, fill in the required information: full name, username, and password.

   .. note::
     If the facility uses :ref:`picture passwords <picture_passwords>`, the side panel for a *Learner* does not have password fields: it shows the **Signing in** message, explaining that Kolibri automatically assigns a picture password after the user is created. Coaches and admins still need a password.

     The picture password is not displayed after you click :guilabel:`SAVE AND CLOSE`. To display it, click the |optionsVertical| options button of the new user in the **Users** table and select **Edit details**, or :ref:`print the picture passwords of the class <print_picture_passwords>`.

#. Select the user type (*Admin*, *Coach* or *Learner*).
#. Add the **Identifier**, **Birth year** and **Gender** (optional).
#. Select one or more classes (optional). The field is **Enroll in a class** for learners, and **Assign to a class** for coaches and admins, who are assigned to the classes as coaches. Select **Enroll to all classes** (or **Assign to all classes**) to select all of them. The field is disabled if there are no classes in the facility.
#. Click :guilabel:`SAVE AND CLOSE` to add the new user, or :guilabel:`SAVE AND ADD ANOTHER` to add this user and keep the side panel open to create another one.

.. figure:: /img/create-user.png
  :alt: The Create new user side panel, with the fields to fill in for the new user.


Coach type
**********

When you create a new *Coach* user account, or change the type (role) to *Coach* for an existing user, you can choose between:

* **Class coach**, that will have access to the coach dashboard and permissions to instruct ONLY the learners in the classes they are assigned to.
* **Facility coach**, that will have access to the coach dashboard and permissions to instruct ALL the classes and the learners in the facility.

.. figure:: /img/create-user-coach-type.png
  :alt: The Coach user type, with the radio buttons to choose between Class coach and Facility coach.


Search and filter users
-----------------------

Use the search box to find users by their full name or username.

To filter the list of users, follow these steps.

#. Click the **Filter** link to open the **Filter users** side panel.
#. Select the filters that you want to combine:

   * **User type**: select **All users**, or one or more of **Super admins**, **Learners**, **Admins** and **Coaches**.
   * **Class**: select **All classes**, or one or more specific classes. You can search for a class by name.
   * **Birth year**: select the first year in the **From** field and the last year in the **Up to** field.
   * **Date created**: select a period: **All time**, **Last 7 days**, **Last 30 days**, **This month**, **Last 6 months** or **Last year**.

#. Click :guilabel:`APPLY FILTERS` to display only the users that match. Click :guilabel:`CLEAR` to reset the filters in the side panel.

The **Filter** link shows the number of active filters. Click the **Clear filters** link above the table to remove all of them. You can also sort the users by clicking the header of any column of the table, except the first one, with the checkboxes.

.. figure:: /img/filter-users.png
  :alt: The Filter users side panel, with the user type, class and birth year filters.


View new users
**************

To list only the users created in the last 30 days, click the :guilabel:`OPTIONS` button and select **View new users**. Click the **Back to Users** link to return to the full list.


Edit user’s account
-------------------

To edit username, full name or account type, follow these steps.

#. Click the |optionsVertical| options button for the desired user and select the **Edit details** option.
#. Edit **Full name**, **Username**, **User type**, **Identifier**, **Birth year** and **Gender** on the **Edit user details** page.
#. Click :guilabel:`SAVE` to update the edited information, or :guilabel:`CANCEL` to exit without saving.

.. figure:: /img/edit-user-details.png
  :alt: The Edit user details page, with the full name, username, user type, identifier, birth year and gender fields.


Reset user’s password
*********************

#. Click the |optionsVertical| options button for the desired user and select the **Reset password** option.
#. Enter the new password in both fields in the **Reset user password** window.
#. Click :guilabel:`SAVE` to confirm, or :guilabel:`CANCEL` to exit without changing the password.

.. figure:: /img/edit-password.png
  :alt: 


.. _bulk_class_actions:

Enroll users in classes, assign coaches, or remove users from classes
---------------------------------------------------------------------

You can enroll learners in classes, assign coaches to classes, and remove users from classes, for many users at once.

#. Select the users with the checkboxes in the table, or use the checkbox in the table header to select all the users of the page. Above the table, the number of selected users and a **Clear selection** link are displayed.
#. Click one of the action buttons above the table:

   * :guilabel:`ENROLL IN CLASS` to enroll the users in one or more classes.
   * :guilabel:`ASSIGN COACH` to assign the users as coaches of one or more classes.
   * |remove| **Remove from class** to remove the users from one or more of their classes.

#. In the side panel, select the classes from the list, or use the first option (**Enroll in all classes**, **Assign to all classes** or **Remove from all classes**) to select all of them. You can search for a class by name.
#. Click :guilabel:`ENROLL`, :guilabel:`ASSIGN` or :guilabel:`REMOVE` to confirm. A notification tells you that the action was successful, and you can click **Undo** to cancel it.

.. note::
  * If you select coaches or admins and click :guilabel:`ENROLL IN CLASS`, they will be enrolled in the classes as learners. Use :guilabel:`ASSIGN COACH` to assign them as coaches.
  * :guilabel:`ASSIGN COACH` is available when the selection includes at least one coach or admin. Learners in the selection cannot be assigned as coaches, and Kolibri tells you how many they are.
  * The list of classes for **Remove from class** only includes the classes that the selected users belong to.
  * If you close the side panel after selecting classes, Kolibri asks you if you want to discard your selection.

.. figure:: /img/users-selected.png
  :alt: The Users table with three users selected, and the action buttons enabled above the table.

.. figure:: /img/enroll-users.png
  :alt: The Enroll side panel, with the list of classes to select.

You can also enroll and remove users, and assign coaches, one class at a time, from the class page: read more in :ref:`Edit class, learners and coaches <manage_classes_ref>`.


Delete users
------------

Users are deleted in two steps. First they are moved to the **Deleted users** page, where they stay for 30 days and can be recovered. After 30 days Kolibri deletes them permanently.

#. Click the |optionsVertical| options button for the desired user and select the **Delete** option. To delete several users, select them with the checkboxes and click the |trash| **Delete selected** button above the table.
#. Read the warning in the **Delete (number) users** window, and click :guilabel:`DELETE` to confirm, or :guilabel:`CANCEL` to exit without deleting. If admins are among the selected users, the window also shows how many.
#. A notification confirms that the users were deleted. Click **Undo** if you deleted them by mistake.

Deleted users are signed out immediately, and they do not appear in classes, lessons, quizzes or groups. While they are in the trash their records are kept.

.. note::
  * The |trash| **Delete selected** button is disabled if your own account is among the selected users.
  * Admins cannot delete super admins.

.. figure:: /img/delete-users-window.png
  :alt: The Delete users window, asking for confirmation.


Recover deleted users
*********************

To list the deleted users, click the :guilabel:`OPTIONS` button and select **View deleted users**. The **Deleted users** page shows the users deleted in the last 30 days, with the date of their **Permanent deletion**. Click the **Back to Users** link to return to the list of users.

To recover users, follow these steps.

#. Select the users with the checkboxes.
#. Click the |refresh| **Recover** button (**Recover selected**, if you selected more than one user). A notification tells you how many users were recovered.

Recovered users get their accounts back, with all their data, and they are assigned again to the classes they were in before they were deleted.


Delete users permanently
************************

You can delete users permanently from the **Deleted users** page before the 30 days have passed.

#. Select the users with the checkboxes.
#. Click the |trash| **Delete permanently** button.
#. Click :guilabel:`DELETE` in the **Delete selected?** window to confirm, or :guilabel:`CANCEL` to exit.

.. warning::
  When a user is permanently deleted, all the records of their progress and interactions with the resources are erased from the database. This cannot be undone.

.. figure:: /img/deleted-users.png
  :alt: The Deleted users page, with the list of deleted users and the date of their permanent deletion.