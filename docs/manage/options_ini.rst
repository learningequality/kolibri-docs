.. _options_ini:

Customize Kolibri settings with the ``options.ini`` file
########################################################

Installing Kolibri generates a default ``options.ini`` file with all the sections and values commented out with the ``#`` character at the beginning of the line. To see the ``options.ini`` file, open the ``.kolibri`` folder inside the :ref:`Home <home>` folder. 

.. warning:: Some of the values in the  ``options.ini`` file, especially in the sections ``[Cache]``, ``[Database]``, and ``[Server]`` can have serious effects on the performance of your Kolibri server. **Do not edit them if you are not sure how they work!** 
   
.. _port:

Manage server ports
*******************

Run Kolibri from a different port
---------------------------------

If you need Kolibri to start and run from a port different than the default ``8080``, add the section ``[Deployment]``, and the key ``HTTP_PORT`` with the value of your desired port, to the ``options.ini`` file.

.. code-block:: ini

   [Deployment]
   HTTP_PORT = 1234 
   # Substitute 1234 with your desired port number  


.. tip::
  If after setting the desired port in the ``options.ini`` file you still see Kolibri running from a different one, you probably have the environment variable ``KOLIBRI_HTTP_PORT`` from a previous installation, which takes precedence. Check the ``.bashrc`` file on Linux, or run the ``set`` command in Windows command prompt, to verify and correct if necessary.  

Use different port to serve content
-----------------------------------

If you need Kolibri to serve content resources from a different port than the one server itself is running, add the section ``[Deployment]``, and the key ``ZIP_HTTP_PORT`` with the value of your desired port.

.. code-block:: ini
    
   [Deployment]
   ZIP_HTTP_PORT = 1234 
   # Substitute 1234 with your desired port number

.. warning:: If you experience problems accessing resources served from a different port on Windows, make sure to add a rule to allow it in the Windows Defender Firewall.

Enable port autodiscovery
-------------------------

To enable the autodiscovery of the port where Kolibri is running, set the key ``HTTP_PORT`` with the value ``None`` in the section ``[Deployment]``.

.. code-block:: ini
   
   [Deployment]
   HTTP_PORT = None 


.. _session_length_ini:

Set how long users stay signed in
*********************************

By default, a Kolibri session lasts 20 minutes (1200 seconds), and then the user is signed out and has to sign in again. To change the length of the session, add the section ``[Deployment]``, and the key ``AUTO_LOGOUT_TIME`` with the number of seconds of your choice, to the ``options.ini`` file.

.. code-block:: ini

   [Deployment]
   AUTO_LOGOUT_TIME = 3600
   # Sessions last 3600 seconds (one hour)

Use the value ``0`` if you do not want sessions to expire.

.. note:: Closing the browser does not sign a user out: the session continues until it expires. On computers that several people share, remind learners to sign out when they finish.

.. _profile_requests_ini:


Allow profiling of requests
***************************

If you need to :ref:`profile server requests <profile_requests>` to get a more detailed information about the Kolibri performance, add the following to the ``options.ini`` file.


.. code-block:: ini
    
   [Server]
   PROFILE = 1


Configure supported languages
*****************************

You can configure Kolibri to display just a specific set of languages that your implementation supports, as opposed to the full list of languages Kolibri has been localized into. Edit the ``options.ini`` file to include the key ``LANGUAGES`` under the section ``[Deployment]``, with a comma separated list of ``intl_code`` language codes. 

Below example will display only English, Gujarati, Hindi, Marathi and Telugu languages in the :ref:`language selector <change_language>` window.

.. code-block:: ini
    
   [Deployment]
   LANGUAGES = 'en', 'gu-in', 'hi-in', 'mr', 'te'

.. warning:: Use the exact ``intl_code`` values from the table below. Kolibri will not start, and will display an error, if the list contains a code that is not in the table.

Kolibri currently supports the following locales:

+---------------------------+-----------------+
| Language                  | ``intl_code``   |
+===========================+=================+
| English                   | ``en``          |
+---------------------------+-----------------+
| Arabic                    | ``ar``          |                
+---------------------------+-----------------+
| Bengali                   | ``bn-bd``       | 
+---------------------------+-----------------+
| Bulgarian                 | ``bg-bg``       | 
+---------------------------+-----------------+
| Burmese                   | ``my``          | 
+---------------------------+-----------------+
| Chinese (simplified)      | ``zh-hans``     | 
+---------------------------+-----------------+
| Chinyanja                 | ``ny``          | 
+---------------------------+-----------------+
| Farsi                     | ``fa``          | 
+---------------------------+-----------------+
| French                    | ``fr-fr``       | 
+---------------------------+-----------------+
| Fulfulde Mbororoore       | ``ff-cm``       | 
+---------------------------+-----------------+
| Georgian                  | ``ka``          | 
+---------------------------+-----------------+
| German                    | ``de``          | 
+---------------------------+-----------------+
| Greek                     | ``el``          | 
+---------------------------+-----------------+
| Gujarati                  | ``gu-in``       | 
+---------------------------+-----------------+
| Haitian Creole            | ``ht``          | 
+---------------------------+-----------------+
| Hausa                     | ``ha``          | 
+---------------------------+-----------------+
| Hindi (India)             | ``hi-in``       | 
+---------------------------+-----------------+
| Indonesian                | ``id``          | 
+---------------------------+-----------------+
| Italian                   | ``it``          | 
+---------------------------+-----------------+
| Khmer                     | ``km``          | 
+---------------------------+-----------------+
| Korean                    | ``ko``          | 
+---------------------------+-----------------+
| Marathi                   | ``mr``          | 
+---------------------------+-----------------+
| Portuguese (Brazil)       | ``pt-br``       | 
+---------------------------+-----------------+
| Portuguese (Mozmbique)    | ``pt-mz``       | 
+---------------------------+-----------------+
| Punjabi                   | ``pa``          | 
+---------------------------+-----------------+
| Spanish (Latin America)   | ``es-419``      | 
+---------------------------+-----------------+
| Spanish (Spain)           | ``es-es``       | 
+---------------------------+-----------------+
| Swahili (Tanzania)        | ``sw-tz``       | 
+---------------------------+-----------------+
| Telugu                    | ``te``          | 
+---------------------------+-----------------+
| Ukrainian                 | ``uk``          | 
+---------------------------+-----------------+
| Urdu (Pakistan)           | ``ur-pk``       | 
+---------------------------+-----------------+
| Yoruba                    | ``yo``          | 
+---------------------------+-----------------+
| Vietnamese                | ``vi``          | 
+---------------------------+-----------------+


..    .. _content_fallback_ini:


    Add content fallback directories
    ********************************

    If you need to specify alternative locations for content to be available to Kolibri after install, you can use the ``CONTENT_FALLBACK_DIRS`` variable in the ``options.ini`` file.


      .. code-block:: ini
        
         [Paths]
         CONTENT_FALLBACK_DIRS = ['/media/user/kolibri-content'; '/media/user2/kolibri-content-backup']