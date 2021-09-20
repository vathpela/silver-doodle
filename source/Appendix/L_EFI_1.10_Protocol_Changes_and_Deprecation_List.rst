
.. _efi-1.10-protocol-changes-and-deprecation-list_efi_1.10_protocol_changes_and_deprecation_list:

EFI 1.10 Protocol Changes and Deprecation List
==============================================



.. figure:: ../Images/EFI_1.10_Protocol_Changes_and_Deprecation_List-1.png


.. _protocol-and-guid-name-changes-from-efi-1.10_efi_1.10_protocol_changes_and_deprecation_list:

Protocol and GUID Name Changes from EFI 1.10
--------------------------------------------

This appendix lists the Protocol , GUID, and revision identifier
name changes and the deprecated protocols compared to the EFI
Specification 1.10. The protocols listed are not Runtime,
Reentrant or MP Safe. Protocols are listed by EFI 1.10 name.
For protocols in the table whose TPL is not <= TPL_NOTIFY:
This function must be called at a TPL level less then or equal to
%%%%.
%%%% is TPL_CALLBACK or TPL_APPLICATION. The <= is done via text.

.. _protocol-name-changes_efi_1.10_protocol_changes_and_deprecation_list:



.. list-table:: Protocol Name changes
   :name: protocol-name-changes
   :widths: auto


   * - EFI 1.10 Protocol Name
     - UEFI Specification Protocol Name
   * - EFI_LOADED_IMAGE
     - EFI_LOADED_IMAGE_PROTOCOL
   * - TPL
     - <= TPL_NOTIFY
   * - New GUID name
     - EFI_LOADED_IMAGE_PROTOCOL_GUID
   * - EFI_DEVICE_PATH
     - EFI_DEVICE_PATH_PROTOCOL
   * - TPL
     - <= TPL_NOTIFY
   * - New GUID name
     - EFI_DEVICE_PATH_PROTOCOL_GUID
   * - SIMPLE_INPUT_INTERFACE
     - EFI_SIMPLE_INPUT_PROTOCOL
   * - TPL
     - <= TPL_APPLICATION
   * - New GUID name
     - EFI_SIMPLE_INPUT_PROTOCOL_GUID
   * - SIMPLE_TEXT_OUTPUT_INTERFACE
     - EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL
   * - TPL
     - <=TPL_CALLBACK
   * - New GUID name
     - EFI _SIMPLE_TEXT_OUTPUT_PROTOCOL_GUID
   * - SERIAL_IO_INTERFACE
     - EFI_SERIAL_IO_PROTOCOL
   * - TPL
     - <=TPL_CALLBACK
   * - New GUID name
     - EFI_SERIAL_IO_PROTOCOL_GUID
   * - EFI_LOAD_FILE_INTERFACE
     - EFI_LOAD_FILE_PROTOCOL
   * - TPL
     - <= TPL_NOTIFY
   * - New GUID name
     - EFI_LOAD_FILE_PROTOCOL_GUID
   * - EFI_FILE_IO_INTERFACE
     - EFI_SIMPLE_FILE_SYSTEM_PROTOCOL
   * - TPL
     - <=TPL_CALLBACK
   * - New GUID name
     - EFI_FILE_SYSTEM_PROTOCOL_GUID
   * - EFI_FILE
     - EFI_FILE_PROTOCOL
   * - TPL
     - <= TPL_CALLBACK
   * - New GUID name
     - EFI_FILE_PROTOCOL_GUID
   * - EFI_DISK_IO
     - EFI_DISK_IO_PROTOCOL
   * - TPL
     - <=TPL_CALLBACK
   * - New GUID name
     - EFI_DISK_IO_PROTOCOL_GUID
   * - EFI_BLOCK_IO
     - EFI_BLOCK_IO_PROTOCOL
   * - TPL
     - <=TPL_CALLBACK
   * - New GUID name
     - EFI_BLOCK_IO_PROTOCOL_GUID
   * - UNICODE_COLLATION_INTERFACE
     - EFI_UNICODE_COLLATION_PROTOCOL
   * - TPL
     - <= TPL_NOTIFY
   * - New GUID name
     - EF I_UNICODE_COLLATION_PROTOCOL_GUID
   * - EFI_SIMPLE_NETWORK
     - EFI_SIMPLE_NETWORK_PROTOCOL
   * - TPL
     - <=TPL_CALLBACK
   * - New GUID name
     - EFI_SIMPLE_NETWORK_PROTOCOL_GUID
   * - EFI_NETWORK_INTERFACE_IDENTIFIER  \_INTERFACE
     - EFI_NETW ORK_INTERFACE_IDENTIFIER_PROTOCOL
   * - TPL
     - <= TPL_NOTIFY
   * - New GUID name
     - EFI_NETWORK_I NTERFACE_IDENTIFIER_PROTOCOL_GUID
   * - EFI_PXE_BASE_CODE
     - EFI_PXE_BASE_CODE_PROTOCOL
   * - TPL
     - <= TPL_NOTIFY
   * - New GUID name
     - EFI_PXE_BASE_CODE \_PROTOCOL_GUID
   * - EFI_PXE_BASE_CODE_CALLBACK
     - EF I_PXE_BASE_CODE_CALLBACK_PROTOCOL
   * - TPL
     - <= TPL_NOTIFY
   * - New GUID name
     - EFI_PXE _BASE_CODE_CALLBACK_PROTOCOL_GUID
   * - EFI_DEVICE_IO_INTERFACE
     - EFI_DEVICE_IO_PROTOCOL
   * - TPL
     - <= TPL_NOTIFY
   * - New GUID name
     - EFI_DEVICE_IO_PROTOCOL_GUID





.. _revision-identifier-name-changes_efi_1.10_protocol_changes_and_deprecation_list:



.. list-table:: Revision Identifier Name Changes
   :name: revision-identifier-name-changes
   :widths: auto


   * - EFI 1.10 Revision Identifier Name
     - UEFI Specification Revision Identifier Name
   * - EFI_ LOADED_IMAGE_INFORMATION_REVISION
     - E FI_LOADED_IMAGE_PROTOCOL_REVISION
   * - SERIAL_IO_INTERFACE_REVISION
     - EFI_SERIAL_IO_PROTOCOL_REVISION
   * - EFI_FILE_IO_INTERFACE_REVISION
     - EFI_SIM PLE_FILE_SYSTEM_PROTOCOL_REVISION
   * - EFI_FILE_REVISION
     - EFI_FILE_PROTOCOL_REVISION
   * - EFI_DISK_IO_INTERFACE_REVISION
     - EFI_DISK_IO_PROTOCOL_REVISION
   * - EFI_BLOCK_IO_INTERFACE_REVISION
     - EFI_BLOCK_IO_PROTOCOL_REVISION
   * - EFI_ SIMPLE_NETWORK_INTERFACE_REVISION
     - EFI _SIMPLE_NETWORK_PROTOCOL_REVISION
   * - EFI_NETWORK_INTERF ACE_IDENTIFIER_INTERFACE_REVISION
     - EFI_NETWORK_INTER FACE_IDENTIFIER_PROTOCOL_REVISION
   * - EFI _PXE_BASE_CODE_INTERFACE_REVISION
     - EF I_PXE_BASE_CODE_PROTOCOL_REVISION
   * - EFI _PXE_BASE_CODE_CALLBACK_INTERFACE  \_REVISION
     - EF I_PXE_BASE_CODE_CALLBACK_PROTOCOL  \_REVISION





.. _deprecated-protocols_efi_1.10_protocol_changes_and_deprecation_list:

Deprecated Protocols
--------------------

Device I/O Protocol - The support of the Device I/O Protocol (see
EFI 1.1 Chapter 18) has been replaced by the use of the PCI Root
Bridge I/O protocols which are described in  See `PCI Root Bridge I/O Protocol`_ of
the UEFI Specification. Note: certain “legacy” EFI applications
such as some of the ones that reside in the EFI Toolkit assume the
presence of Device I/O.
UGA I/O + UGA Draw Protocol - The support of the UGA \* Protocols
(see EFI 1.1 Section 10.7) have been replaced by the use of the
EFI Graphics Output Protocol described in  See :ref:`protocols----console-support_protocols_console_support` of
the UEFI Specification.
USB Host Controller Protocol (version that existed for EFI 1.1) -
The support of the USB Host Controller Protocol (see EFI 1.1
Section 14.1) has been replaced by the use of a UEFI instance that
covers both USB 1.1 and USB 2.0 support, and is described in  See :ref:`protocols----usb-support_protocols_usb_support` 
of the UEFI Specification. It replaces the pre-existing protocol
definition.
SCSI Passthru Protocol - The support of the SCSI Passthru Protocol
(see EFI 1.1 Section 13.1) has been replaced by the use of the
Extended SCSI Passthru Protocol which is described in Chapter  See :ref:`extended-scsi-pass-thru-protocol_protocols_scsi_driver_models_and_bus_support` 
of the UEFI Specification.
BIS Protocol - Remains as an optional protocol.
*Driver Configuration Protocol* - the
*EFI_DRIVER_CONFIGURATION_PROTOCOL* has been removed.
