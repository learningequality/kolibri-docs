.. _manage_quizzes:

Quizzes
#######

You can view, create and delete quizzes, assign them to learners, as well as access the progress reports on resources included in each quiz, in the **Quizzes** tab of your |coach| **Coach** dashboard. The default view displays the list of all quizzes in the selected class, their size, average score, groups they are assigned to, and their status and progress indicators.

.. figure:: /img/quizzes-home.png
  :alt: 

.. note::
  To manage |quiz| **Quizzes** in Kolibri classes and groups you must sign in as **coach**, **admin** or **super admin**.

Manage quizzes
--------------

Create new quiz
"""""""""""""""

To create a new |quiz| quiz, click the :guilabel:`NEW QUIZ` button. If there are practice quizzes available on your device, a menu opens: select **Create new quiz** to build a quiz yourself, or **Select quiz** to use a ready-made practice quiz (read :ref:`how to select a practice quiz <select_practice_quiz>`).

#. Fill in the field for the quiz title in the *Create new quiz* page.
#. Select the *Report visibility* to learners: either **After learner submits the quiz**, or **After coach ends the quiz**.
#. Under the *Recipients* heading, select **Entire class**, or **Groups and individual learners**.

   * If you select the second option, click the *Select* link (or *Change*, if you have already made a selection) to open the **Select groups and individual learners** side panel.
   * Check the groups, **All ungrouped learners**, and the individual learners to whom you wish to assign the quiz, and click :guilabel:`SAVE`.

#. Select the *Section order*: **Randomized** (the order of the sections is different for each learner) or **Fixed** (the order of the sections is the same for all learners; default). When the order is **Fixed**, click the *Edit - Section order* link to change the order of the sections with the |dragHorizontal| drag button, or with the |chevronUp| up and |chevronDown| down buttons if you navigate by keyboard.
#. Quiz can have one or more sections, displayed as tabs. Click the :guilabel:`+ ADD SECTION` button to add more sections to the quiz. |br|
#. Click the :guilabel:`+ ADD QUESTIONS` button to select and add questions from exercise resources in the library. A side panel opens.
#. Adjust the number of questions you want the quiz to contain. You can use the arrow field value modifiers with the mouse, or :guilabel:`-` and :guilabel:`+` buttons if you are using the keyboard.

   * The default value is 10, and the maximum is 25 questions per section. The side panel shows how many more questions you can add to the section.
   * When you proceed, Kolibri will automatically add the chosen number of questions from the exercise resources you select in the next step.
   * Activate the **Choose questions manually** if you prefer to select the individual questions manually (instead of letting Kolibri add random questions from the selected exercise resources). Changing this option removes your current selections.
   * If there are fewer questions available on your device than the maximum number you can add, a warning tells you how many there are in total. Ask your administrator to add more resources to the device.

#. Click the :guilabel:`CONTINUE` button.
#. Select a channel from the library, navigate through the folders and activate checkboxes of the exercises you want Kolibri to add questions from, to include in the quiz. If you have :ref:`bookmarked <learn_bookmarks>` exercises, a **Bookmarks** card is also available.

   * The top of the panel shows how many resources (or questions, if you chose them manually) you can select. Use the :guilabel:`SETTINGS` button to go back and change the number of questions or the selection mode.
   * The bottom of the page has the link **(number) resources selected** that allows you to review and change the selected resources.

#. Click the :guilabel:`SEARCH` button to look for folders and exercises about a specific subject, or to narrow down the list. Combine any of the available options:

   * **Keywords**: type a word or a combination of words.
   * **Category**: select a category, for example a school subject, and then one of its subcategories, if available.
   * **Language**, **Level** and **Accessibility**: open the section and activate one or more checkboxes.
   * **Show resources**: activate the checkboxes to list only resources with specific characteristics, such as being suitable for beginners, or needing an internet connection, other materials or special software.

   The matching resources are displayed automatically as you set the options.

#. When you are done, click the :guilabel:`ADD (number) QUESTIONS` button to return to the main view of the quiz.
#. There are several features to help you work with questions:

   * Click on the question title to expand and review the full content of the question, and click the title again to collapse it back.
   * Use the |collapseAll| collapse all and |expandAll| expand all buttons to open and close the full content of all questions in the section.
   * Use the **Select all** checkbox, or the checkboxes next to the questions, to select them. Then use the |autoReplace| auto-replace or |refresh| replace buttons to replace the selected questions with other questions from the same resources you selected in the steps above. Each question also has its own auto-replace and replace buttons.
   * Select and remove |trash| questions from the section.
   * Reorder the questions in the section by using the |dragHorizontal| drag button with the mouse (drag and drop), or with |chevronUp| up and |chevronDown| down buttons if you navigate by keyboard.

#. Use the :guilabel:`OPTIONS` button to access the |edit| **Edit section**, |delete| **Delete section**, and |plus| **Add more questions** features.

   * **Edit section** opens the *Section settings* side panel, where you can change the section title, add an optional description, and select the *Question order*: **Randomized** (the order of the questions is different for each learner) or **Fixed** (the order of the questions is the same for all learners; default). Click :guilabel:`APPLY SETTINGS` to confirm.

#. Click :guilabel:`SAVE` button to save the current state and continue adding or reordering questions, or the :guilabel:`SAVE AND CLOSE` button, to finish editing the quiz (a confirmation notification appears at the bottom). Both buttons are disabled until the quiz has at least one question.

.. figure:: /img/create-new-quiz.png
  :alt: The Create new quiz page, with the title, report visibility, recipients and section order controls.

.. figure:: /img/quiz-questions-settings.png
  :alt: The side panel with the settings for the number of questions of a section.

.. figure:: /img/quiz-select-resources.png
  :alt: The side panel to select the channels and resources to add questions from.

.. _select_practice_quiz:

Select a practice quiz
""""""""""""""""""""""

Practice quizzes are ready-made quizzes that you can import into a class, without having to choose the questions yourself. To use one, follow these steps.

#. Click the :guilabel:`NEW QUIZ` button and select **Select quiz**. This option is available only if there are practice quizzes in the channels on your device.
#. In the side panel, select a channel and navigate to the practice quiz you want to use. You can select only one practice quiz.
#. Click the :guilabel:`SELECT QUIZ` button. Kolibri adds all the questions of the practice quiz to the new quiz, and creates additional sections when needed, as a section can contain up to 25 questions.
#. Fill in the quiz title (it is not pre-filled), select the report visibility and the recipients as described above, and save the quiz.

.. figure:: /img/practice-quizzes-panel.png
   :alt: The Select a practice quiz side panel, showing the path Kolibri QA Channel, Exercises, Practice quizzes, Chapter 2, Unit 1, a list of two practice quizzes with a radio button each, and the Select quiz button.



Start and end quiz
""""""""""""""""""

Newly created quizzes are by default *not started*, meaning that they do not appear in the **Your classes** section on the **Learn** page. 

* Click the :guilabel:`START QUIZ` button to make the quiz available to learners, so they can start answering the questions, and confirm by clicking :guilabel:`CONTINUE` in the window that opens. Button will change the label to indicate that the quiz is now opened for learners, and can be *ended*.

* Click the :guilabel:`END QUIZ` button once the designated time has passed, and you want to stop learners from interacting with it. Confirm by clicking :guilabel:`CONTINUE` in the window that opens: all learners will be given a final score and a quiz report, and unfinished questions will be counted as incorrect.
  
  .. .. figure:: /img/start-end-quiz.png
    :alt: 

You can start and end a quiz from its own page, or from the **Status** column in the list of quizzes in the **Quizzes** tab.


.. warning:: You can edit all the quiz features, including adding and changing questions, **until you start the quiz**. Once the quiz is **started** you will be able to edit the title, visibility of the report, recipients and the order of sections, **but you will not be able to add or change the questions**.

Change report visibility
""""""""""""""""""""""""

When you create a quiz, you select when their quiz report becomes available to learners: either after they submit the quiz, or after you end it. You can change this setting later in the **Edit** (or **Edit details**) page of the quiz.

Once the quiz has ended, you can also use the **Report visible to learners** switch on the quiz page to make the report visible or not visible to learners at any time.

.. note:: If your server syncs with learn-only devices, a confirmation window explains that the resource files of the quiz will be downloaded to those devices (or removed from them) when you change the visibility of the report. You can choose not to show this message again.



Change quiz recipients
""""""""""""""""""""""

Newly created quizzes are by default visible to entire class. To change quiz *Recipients*, that is select groups or individual learners instead of the whole class, follow these steps.

#. Click to open a quiz from the list in the **Quizzes** tab.
#. Click the |optionsHorizontal| options button and select **Edit** (or **Edit details**, if the quiz has already been started) option.
#. Under the *Recipients* heading, select **Entire class**, or **Groups and individual learners**. If you select the second option, click the *Select* link (or *Change*, if you have already made a selection) to open the **Select groups and individual learners** side panel, check the groups, **All ungrouped learners**, and the individual learners to whom you wish to assign the quiz, and click :guilabel:`SAVE`.
#. Click :guilabel:`SAVE` button to save the current state and continue editing, or the :guilabel:`SAVE AND CLOSE` button, to finish editing the quiz (a confirmation notification appears at the bottom). 

.. .. figure:: /img/exam-visibility.png
    :alt: 

Copy quiz
"""""""""

To copy a quiz to a different group or another class, follow these steps.

#. Click to open a quiz from the list in the **Quizzes** tab.
#. Click the |optionsHorizontal| options button and select **Copy quiz** option.
#. Select the class to which you wish to copy the quiz to and click :guilabel:`CONTINUE`.
#. Select the entire class, groups or individual learners to whom you wish to assign the quiz under the *Assign quiz to* heading.
#. Click :guilabel:`COPY` to confirm, or :guilabel:`CANCEL` to exit without change.

If the quiz is copied to another group in the same class, it will appear in the **Quizzes** tab as the *Copy of...*. Follow the steps in the next section to rename it.

Rename quiz
"""""""""""

To rename quiz, follow these steps.

#. Click to open a quiz from the list in the **Quizzes** tab.
#. Click the |optionsHorizontal| options button and select **Edit** (or **Edit details**, if the quiz has already been started) option.
#. Change the quiz title.
#. Click :guilabel:`SAVE` button to save the current state and continue editing, or the :guilabel:`SAVE AND CLOSE` button, to finish editing the quiz (a confirmation notification appears at the bottom). 

Delete quiz
"""""""""""

To delete quiz, follow these steps.

#. Click to open a quiz from the list in the **Quizzes** tab.
#. Click the |optionsHorizontal| options button and select **Delete** option.
#. Click :guilabel:`DELETE` in the confirmation window to proceed, or :guilabel:`CANCEL` to exit without deleting the quiz.

.. warning::
  All data from the quiz you are deleting will be lost.


View learner progress in quizzes
--------------------------------

In the main view of the **Quizzes** tab you can view the summary of the progress for all quizzes created in the class. 

* **Average score** in the first column is calculated only from quizzes that were completed.
* **Progress** column presents the summary of learners that |inProgress| *started* and |mastered| *completed* each quiz.
* The **Status** column indicates whether the quiz is *opened* for learners (whether they can still answer the questions), or whether the quiz has *ended*. It also indicates whether the quiz is still visible to learners in the **Your classes** section on the **Learn** page.

Use the **Status** and **Recipients** filters above the table to find specific quizzes.

.. .. figure:: /img/quizzes.*
  :alt: 

.. TO-DO (image)

#. Click on the quiz title to review progress in detail.
#. In the **Learners** sub-tab, the table lists the learners, with columns for the *progress* and obtained *score*.
#. Open the **Difficult questions** sub-tab to view the list of questions learners gave incorrect answers to, and gain insight of how many |helpNeeded| *need help* with the concept.
#. Click a *difficult question* in the list to review each of the incorrect answers and attempts.
   
#. When you click a name of a single learner, the full report for each answer opens. This can help you understand which questions learners had difficulties answering correctly, and how many attempts they used.
  
   * The |correct| correct icon (green check mark) indicates the **correct** answer
   * The |incorrectReport| incorrect icon (red X mark) indicates the **incorrect** answer
   * The |notStarted| not started icon (gray circle) indicates an **unanswered** question

     .. figure:: /img/exam-report-detail.png
       :alt: 

Print and export coach reports
""""""""""""""""""""""""""""""

Whenever the |print| print and |download| download buttons are available, you can print the report on paper, save in a PDF format, or export as a CSV file, for further analysis or to share with others. Follow these steps.

#. Click the |print| print button for the report you want to print or save as PDF file on your local drive. You will either have to select your paper printer device, or the *Save as PDF* option in the print dialog.
    
#. Click the |download| download button for the report you want to export as CSV file on your local drive.

When you print a list, the menus and buttons are left out. In the **Lessons**, **Quizzes** and **Learners** lists and in the attendance history, the printed page shows the filters that you selected (for example **Status**, **Recipients** or **Date range**) at the top.