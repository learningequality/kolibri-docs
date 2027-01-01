.. _coach_attendance_ref:

Attendance
##########

You can record which learners are present in your class, session by session, and review and edit the records later.

.. note::
  Attendance tracking is available when a facility **admin** or **super admin** activates the **Allow coaches to mark attendance** checkbox in the |settings| **Settings** tab of the :ref:`Facility page <manage_facility_ref>`. The option is not activated by default. Once it is activated, coaches, facility admins and super admins can mark and review the attendance of the classes. If you deactivate the option, the **Attendance** block is hidden again.

Once the option is activated, the **Attendance** block is displayed on the |dashboard| **Class home** tab of every class in the facility.

.. figure:: /img/attendance-class-home.png
  :alt: The Attendance block of the Class home tab, with the most recent attendance sessions and the number of present and absent learners.


.. _mark_attendance:

Mark attendance
---------------

To take the attendance of your class, follow these steps.

#. Open the |dashboard| **Class home** tab of the class, and click the :guilabel:`MARK ATTENDANCE` button in the **Attendance** block. If there are no learners enrolled in the class, the block displays the message *There are no attendance sessions. Enroll learners to mark attendance* instead of the button.
#. The page opens with the current date and time in its title, for example **Mark attendance: Dec 13, 2026 (5:52 AM)**. Kolibri records the attendance with this date and time.
#. All the learners are marked as absent at the start. Use the switch next to the name of each learner to mark them as present. The bar at the bottom of the page keeps count of the learners **Present** and **Absent**.
#. To find a learner in a long list, use the **Search for a learner** field. The list is displayed in pages of 50 learners, with the number of learners and the arrows to move between pages above it.
#. To mark all the learners as present at once, use the **Mark all learners present** switch, and click :guilabel:`CONFIRM` in the **Mark all (number) learners as present?** window.
#. Click :guilabel:`SAVE`. Kolibri opens the :ref:`Attendance history <attendance_history>` page and a notification tells you that the attendance was saved.

.. figure:: /img/mark-attendance.png
  :alt: The Mark attendance page, with a switch next to each learner name and the number of present and absent learners at the bottom.

To leave the page without saving, click :guilabel:`CANCEL`, or the X button at the left end of the top bar. If you made changes, Kolibri asks **Are you sure you want to leave this page?** and warns you that you will lose any unsaved edits. Click :guilabel:`CONFIRM` to leave, or :guilabel:`CANCEL` to continue marking the attendance.


.. _attendance_history:

Attendance history
------------------

To review the attendance of the class, follow these steps.

#. Click :guilabel:`VIEW HISTORY` in the **Attendance** block of the **Class home** tab. The button appears once there is at least one attendance session in the class.
#. The **Attendance history** page lists the sessions of the class, with the **Date** of each one and the number of learners that were **Present** and **Absent**. The list is displayed in pages of 10 sessions, with the arrows to move between pages.
#. Use the **Date range** menu to select the period you want to display: **Last 7 days**, **Last 30 days** (selected by default), **Last 365 days**, **All time**, or **Custom**.
#. If you select **Custom**, choose the **Start date** and the **End date** in the **Select date range** window, and click :guilabel:`CONFIRM`.
#. Use the |print| **Print report** and |download| **Export as CSV** buttons to print the attendance history, or to export it as a CSV file with the columns **Date**, **Present** and **Absent**. The file contains all the sessions in the selected date range, not only the ones in the current page, and its name includes the name of the class. The printed report shows the selected date range at the top.

You can also click the :guilabel:`MARK ATTENDANCE` button on this page to take the attendance of the class, or the *Back to class* link to return to the **Class home** tab.

.. figure:: /img/attendance-history.png
  :alt: The Attendance history page, with the Date range menu open and the list of sessions.


.. _edit_attendance:

Edit attendance
---------------

You can correct the attendance of a session that you already saved.

#. Click the date of the session in the **Attendance history** page.
#. Change the switches of the learners on the **Edit attendance** page. The date and time of the session cannot be changed.
#. Click :guilabel:`SAVE`. The button is active once you change something.
#. Check the numbers of learners present and absent in the **Save (number) changes?** window, and click :guilabel:`SAVE` to confirm, or :guilabel:`CANCEL` to continue editing. Kolibri returns to the **Attendance history** page and a notification tells you that the attendance was updated.

Learners that were enrolled in the class when the attendance was taken, and have been removed from it since, are listed as *(Previously enrolled)*. Their attendance is displayed, but their switches are disabled, so it cannot be changed.

.. figure:: /img/edit-attendance.png
  :alt: The Edit attendance page of a previous session.

.. note::
  Attendance records are facility data, so they are :ref:`synced <sync_facility>` with the other devices linked to the facility.