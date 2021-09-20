
.. _miscellaneous-protocols_micellaneous_protocols:

Miscellaneous Protocols
=======================



.. figure:: Images/Micellaneous_Protocols-1.png


.. _efi-timestamp-protocol_micellaneous_protocols:

EFI Timestamp Protocol
----------------------


.. :class: ProtocolTitle

  .. _efi_timestamp_protocol_micellaneous_protocols:


EFI_TIMESTAMP_PROTOCOL

.. _summary_micellaneous_protocols:

Summary
*******

*The Timestamp protocol provides a platform independent
interface for retrieving a high resolution timestamp counter.*
GUID
| #define EFI_TIMESTAMP_PROTOCOL_GUID \\
| { 0xafbfde41, 0x2e6e, 0x4262,\\
{ 0xba, 0x65, 0x62, 0xb9, 0x23, 0x6e, 0x54, 0x95 }}

.. _protocol-interface-structure_micellaneous_protocols:

Protocol Interface Structure
****************************

| typedef struct \_ EFI_TIMESTAMP_PROTOCOL {
| TIMESTAMP_GET *GetTimestamp* ;
TIMESTAMP_GET_PROPERTIES *GetProperties* ;
} EFI_TIMESTAMP_PROTOCOL;

.. :class: FunctionTitle

  .. _efi_timestamp_protocol.gettimestamp_micellaneous_protocols:


EFI_TIMESTAMP_PROTOCOL.GetTimestamp()

.. _summary-1_micellaneous_protocols:

Summary
*******

Retrieves the current timestamp counter value.

.. _prototype_micellaneous_protocols:



**Prototype**
  .. _prototype_micellaneous_protocols:



.. code-block:: c

  
           typedef
  
           UINT64
  
           (EFIAPI \*TIMESTAMP_GET) (
  
           VOID
  
           );
  

.. _description_micellaneous_protocols:

Description
***********

Retrieves the current value of a 64-bit free running timestamp
counter.
The counter shall count up in proportion to the amount of time
that has passed. The counter value will always roll over to
zero. The properties of the counter can be retrieved from
GetProperties().
The caller should be prepared for the function to return the
same value twice across successive calls. The counter value
will not go backwards other than when wrapping, as defined by
EndValue in GetProperties().
The frequency of the returned timestamp counter value must
remain constant. Power management operations that affect
clocking must not change the returned counter frequency. The
quantization of counter value updates may vary as long as the
value reflecting time passed remains consistent.

.. _return-value_micellaneous_protocols:

Return Value
************

The current value of the free running timestamp counter.

.. :class: FunctionTitle

  .. _efi_timestamp_protocol.getproperties _micellaneous_protocols:


EFI_TIMESTAMP_PROTOCOL.GetProperties ()

.. _summary-2_micellaneous_protocols:

Summary
*******

Obtains timestamp counter properties including frequency and
value limits.

.. _prototype-1_micellaneous_protocols:



**Prototype**
  .. _prototype_micellaneous_protocols:



.. code-block:: c

  
           typedef
  
           EFI_STATUS
  
           (EFIAPI \*TIMESTAMP_GET_PROPERTIES) (
  
           OUT EFI_TIMESTAMP_PROPERTIES \* *Properties*
  
           );
  

.. _parameters_micellaneous_protocols:

Parameters
**********


.. :class: ArgParapraph

  .. _*properties*_micellaneous_protocols:


*Properties*

.. :class: ArgParapraph

  .. _the properties of the timestamp counter. see"related definitions" below._micellaneous_protocols:


The properties of the timestamp counter. See"Related Definitions" below.

.. _description-1_micellaneous_protocols:

Description
***********

Retrieves the timestamp counter properties structure.

.. _related-definitions_micellaneous_protocols:



**Related Definitions**
  .. _related definitions_micellaneous_protocols:



.. code-block:: c

  
           | typedef struct {
           | UINT64 Frequency;
  
            
  
           |  UINT64 EndValue;
           | } EFI_TIMESTAMP_PROPERTIES;
  
           *Frequency* The frequency of the timestamp counter in Hz.
  
           *EndValue* The value that the timestamp counter ends with
           immediately before it rolls over. For example, a 64-bit free
           running counter would have an EndValue of 0xFFFFFFFFFFFFFFFF. A
           24-bit free running counter would have an EndValue of 0xFFFFFF.
  

.. _status-codes-returned_micellaneous_protocols:



**Status Codes Returned**

.. _status-codes-returned_micellaneous_protocols:



.. list-table:: Status Codes Returned
   :name: status-codes-returned
   :widths: auto


   * - EFI_SUCCESS
     - The properties were successfully retrieved.
   * - EFI_DEVICE_ERROR
     - An error occurred trying to retrieve the properties of the timestamp counter subsystem. *Properties* is not updated.
   * - EFI_INVALID_PARAMETER
     - *Properties* is *NULL* .





.. _reset-notification-protocol_micellaneous_protocols:

Reset Notification Protocol
---------------------------


.. :class: ProtocolTitle

  .. _efi_reset_notification_protocol_micellaneous_protocols:


EFI_RESET_NOTIFICATION_PROTOCOL

.. _summary-3_micellaneous_protocols:

Summary
*******

This protocol provides services to register for a
notification when ResetSystem is called.

.. _guid_micellaneous_protocols:

GUID
****

#define EFI_RESET_NOTIFICATION_PROTOCOL_GUID \\
{ 0x9da34ae0, 0xeaf9, 0x4bbf, \\
{ 0x8e, 0xc3, 0xfd, 0x60, 0x22, 0x6c, 0x44, 0xbe } }

.. _protocol-interface-structure-1_micellaneous_protocols:

Protocol Interface Structure
****************************

typedef struct \_EFI_RESET_NOTIFICATION_PROTOCOL {
EFI_REGISTER_RESET_NOTIFY RegisterResetNotify;
EFI_UNREGISTER_RESET_NOTIFY UnRegisterResetNotify;
} EFI_RESET_NOTIFICATION_PROTOCOL;

.. _parameters-1_micellaneous_protocols:

Parameters
**********

RegisterResetNotify
Register a notification function to be called when
ResetSystem() is called.
UnRegisterResetNotify
Removes a reset notification function that has been
previously registered with RegisterResetNotify().

.. :class: FunctionTitle

  .. _efi_reset_notification_protocol.registerresetnotify_micellaneous_protocols:


EFI_RESET_NOTIFICATION_PROTOCOL.RegisterResetNotify()

.. _summary-4_micellaneous_protocols:

Summary
*******

Register a notification function to be called when
ResetSystem() is called.

.. _prototype-2_micellaneous_protocols:



**Prototype**
  .. _prototype_micellaneous_protocols:



.. code-block:: c

  
           typedef
  
           EFI_STATUS
  
           (EFIAPI \*EFI_REGISTER_RESET_NOTIFY) (
  
           IN EFI_RESET_NOTIFICATION_PROTOCOL \*This,
  
           IN EFI_RESET_SYSTEM \*ResetFunction,
  
           );
  

.. _parameters-2_micellaneous_protocols:

Parameters
**********

This
A pointer to the  See :ref:`efi_reset_notification_protocol_micellaneous_protocols` 
instance.
ResetFunction
Points to the function to be called when a  See :ref:`resetsystem_services_runtime_services` is
executed.

.. _description-2_micellaneous_protocols:

Description
***********

The *RegisterResetNotify()* function registers a notification
function that is called when *ResetSystem()* is called and
prior to completing the reset of the platform.
The registered functions must not perform a platform reset
themselves. These notifications are intended only for the
notification of components which may need some special-purpose
maintenance prior to the platform resetting.
The list of registered reset notification functions are
processed if *ResetSystem()* is called before
*ExitBootServices()* . The list of registered reset
notification functions is ignored if *ResetSystem()* is called
after *ExitBootServices()* .

.. _status-codes-returned-1_micellaneous_protocols:



**Status Codes Returned**

.. _status-codes-returned-1_micellaneous_protocols:



.. list-table:: Status Codes Returned
   :name: status-codes-returned
   :widths: auto


   * - EFI_SUCCESS
     - The reset notification function was successfully registered.
   * - EFI_INVALID_PARAMETER
     - ResetFunction is NULL.
   * - EFI_OUT_OF_RESOURCES
     - There are not enough resources available to register the reset notification function.
   * - EFI_ALREADY_STARTED
     - The reset notification function specified by ResetFunction has already been registered.





.. :class: FunctionTitle

  .. _efi_reset_notification_protocol.unregisterresetnotify_micellaneous_protocols:


EFI_RESET_NOTIFICATION_PROTOCOL.UnregisterResetNotify()

.. _summary-5_micellaneous_protocols:

Summary
*******

Unregister a notification function.

.. _prototype-3_micellaneous_protocols:



**Prototype**
  .. _prototype_micellaneous_protocols:



.. code-block:: c

  
           typedef
  
           EFI_STATUS
  
           (EFIAPI \*EFI_UNREGISTER_RESET_NOTIFY) (
  
           IN EFI_RESET_NOTIFICATION_PROTOCOL \*This,
  
           IN EFI_RESET_SYSTEM \*ResetFunction
  
           );
  

.. _parameters-3_micellaneous_protocols:

Parameters
**********

This
A pointer to the EFI_RESET_NOTIFICATION_PROTOCOL instance.
ResetFunction
The pointer to the ResetFunction being unregistered.

.. _description-3_micellaneous_protocols:

Description
***********

The UnregisterResetNotify() function removes the previously
registered notification using RegisterResetNotify().

.. _status-codes-returned-2_micellaneous_protocols:



**Status Codes Returned**

.. _status-codes-returned-2_micellaneous_protocols:



.. list-table:: Status Codes Returned
   :name: status-codes-returned
   :widths: auto


   * - EFI_SUCCESS
     - The reset notification function was unregistered.
   * - EFI_INVALID_PARAMETER
     - ResetFunction is NULL.
   * - EFI_INVALID_PARAMETER
     - The reset notification function specified by ResetFunction was not previously registered using RegisterResetNotify().




