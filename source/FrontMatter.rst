

.. figure:: Images/FrontMatter-1.png

Unified Extensible Firmware Interface (UEFI) Specification
Version 2.9 DRAFT
March 2021
**



.. figure:: Images/FrontMatter-2.png

The material Contained herein is not a license, either expressly or
impliedly, to any intellectual property owned or Controlled By any of
the authors or developers of this material or to any Contribution
thereto. The material Contained herein is provided on an "AS IS"Basis
and, to the maximum extent permitted By applicable law, this
information is provided AS IS AND WITH ALL FAULTS, and the authors
and developers of this material hereby disclaim all other warranties
and Conditions, either express, implied or statutory, including, But
not limited to, any (if any) implied warranties, duties or Conditions
of merchantability, of fitness for a particular purpose, of accuracy
or Completeness of responses, of results, of workmanlike effort, of
lack of viruses and of lack of negligence, all with regard to this
material and any Contribution thereto. Designers must not rely on the
absence or Characteristics of any features or instructions marked
"reserved" or "undefined." The Unified EFI Forum, Inc. reserves any
features or instructions so marked for future definition and shall
have no responsibility whatsoever for Conflicts or incompatibilities
arising from future Changes to them. ALSO, THERE IS NO WARRANTY
ORCONDITION OF TITLE, QUIET ENJOYMENT, QUIET
POSSESSION,CORRESPONDENCE TO DESCRIPTION OR NON-INFRINGEMENT WITH
REGARD TO THE SPECIFICATION AND ANYCONTRIBUTION THERETO.
IN NO EVENT WILL ANY AUTHOR OR DEVELOPER OF THIS MATERIAL OR
ANYCONTRIBUTION THERETOBE LIABLE TO ANY OTHER PARTY FOR THECOST OF
PROCURING SUBSTITUTE GOODS OR SERVICES, LOST PROFITS, LOSS OF USE,
LOSS OF DATA, OR ANY INCIDENTAL,CONSEQUENTIAL, DIRECT, INDIRECT, OR
SPECIAL DAMAGES WHETHER UNDERCONTRACT, TORT, WARRANTY, OR OTHERWISE,
ARISING IN ANY WAY OUT OF THIS OR ANY OTHER AGREEMENT RELATING TO
THIS DOCUMENT, WHETHER OR NOT SUCH PARTY HAD ADVANCE NOTICE OF THE
POSSIBILITY OF SUCH DAMAGES.
Copyright © 2021, Unified Extensible Firmware Interface (UEFI) Forum,
Inc. All Rights Reserved. The UEFI Forum is the owner of all rights
and title in and to this work, including all copyright rights that
may exist, and all rights to use and reproduce this work. Further to
such rights, permission is hereby granted to any person implementing
this specification to maintain an electronic version of this work
accessible by its internal personnel, and to print a copy of this
specification in hard copy form, in whole or in part, in each case
solely for use by that person in connection with the implementation
of this Specification, provided no modification is made to the
Specification.
**



.. figure:: Images/FrontMatter-2.png

+-----------------------+-----------------------+-----------------------+
| Revision              | Mantis Number /       | Date                  |
|                       | Description           |                       |
+=======================+=======================+=======================+
| 2.9                   | 1866 GetInfo() of     | March 2021            |
|                       | Adapter Information   |                       |
|                       | Protocol should have  |                       |
|                       | a provision for IHV   |                       |
|                       | to return no data     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 1982 Clarify the      | March 2021            |
|                       | PKCS#7 SignedData     |                       |
|                       | structure of          |                       |
|                       | EFI_VA                |                       |
|                       | RIABLE_AUTHENTICATION |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 1986 Need a mechanism | March 2021            |
|                       | using which browser   |                       |
|                       | to exit out of IHV    |                       |
|                       | formset silently      |                       |
|                       | without any popup     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 1989 NVDIMM SPA       | March 2021            |
|                       | Location Cookie       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2024 CXL CPER Records | March 2021            |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2042 New Event Group  | March 2021            |
|                       | EFI_EVENT_GROU        |                       |
|                       | P_AFTER_READY_TO_BOOT |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2043 New Event Group  | March 2021            |
|                       | EFI_EVENT_GROUP_BEFO  |                       |
|                       | RE_EXIT_BOOT_SERVICES |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2046 Add support for  | March 2021            |
|                       | Key 14 & 56 for       |                       |
|                       | Japanese keyboard     |                       |
|                       | layout                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2053 Figure/Table     | March 2021            |
|                       | Numbers are           |                       |
|                       | Duplicated in         |                       |
|                       | Appendices            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2062 Table numbering  | March 2021            |
|                       | to restart for each   |                       |
|                       | chapter               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2065 CXL proposal for | March 2021            |
|                       | CDAT table extraction |                       |
|                       | from devices          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2093 UpdateCapsule    | March 2021            |
|                       | ScatterGatherList     |                       |
|                       | cache maintenance     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2129 Add DTB          | March 2021            |
|                       | Configuration Table   |                       |
|                       | standard GUID         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2131 Clarify Console  | March 2021            |
|                       | requirements          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2134 Introduce        | March 2021            |
|                       | unaccepted memory     |                       |
|                       | type                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2155 Typo in Arm      | March 2021            |
|                       | Processor CPER Error  |                       |
|                       | Section               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2167 CPER for CXL     | March 2021            |
|                       | Component Events      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2185 Declaration for  | March 2021            |
|                       | UEFI 2.9              |                       |
|                       | specification in the  |                       |
|                       | System Table          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.9                   | 2190 Misc. spec       | March 2021            |
|                       | review feedback       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 C                 | 2117 -                | Jan. 2021             |
|                       | EFI_BROWSER_ACT       |                       |
|                       | ION_REQUEST_RECONNECT |                       |
|                       | - perform the action  |                       |
|                       | when user exits out   |                       |
|                       | of formset            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 C                 | 2139 Update RISC-V    | Jan. 2021             |
|                       | UEFI corresponding    |                       |
|                       | spec to align with    |                       |
|                       | latest RISC-V spec    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 C                 | 2155 Typo in Arm      | Jan. 2021             |
|                       | Processor CPER Error  |                       |
|                       | Section               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 C                 | 2158                  | Jan. 2021             |
|                       | EF                    |                       |
|                       | I_DRIVER_HEALTH_PROTO |                       |
|                       | COL.GetHealthStatus() |                       |
|                       | - Driver not managing |                       |
|                       | any controller        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 C                 | 2172 Revise           | Jan. 2021             |
|                       | EFI_RED               |                       |
|                       | FISH_DICOVER_PROTOCOL |                       |
|                       | definitions to match  |                       |
|                       | the implementation.   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 C                 | 2173 Question on      | Jan. 2021             |
|                       | EFI_CAPSULE_HEADER    |                       |
|                       | Flags definition      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 C                 | 2184                  | Jan. 2021             |
|                       | FI_BOOT_MA            |                       |
|                       | NAGER_POLICY_PROTOCOL |                       |
|                       | typos                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 C                 | 2190 EFI_SUCCESS      | Jan. 2021             |
|                       | misspelled in five    |                       |
|                       | places                |                       |
+-----------------------+-----------------------+-----------------------+
|                       |                       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 1926 update:          | May 2020              |
|                       | corrected             |                       |
|                       | EFI_SYSTEM_TABLE      |                       |
|                       | entries from 2_8 to   |                       |
|                       | 2_80                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 1935 update: removed  | May 2020              |
|                       | a space from several  |                       |
|                       | references to the     |                       |
|                       | EFI                   |                       |
|                       | _JSON_CAPSULE_ID_GUID |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 2073 Modify           | May 2020              |
|                       | definition of "DPA"   |                       |
|                       | for use with CXL      |                       |
|                       | based devices         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 2074 Memory Range     | May 2020              |
|                       | typo                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 2080 Typo in N.2.2    | May 2020              |
|                       | Section Descriptor    |                       |
|                       | Table 56              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 2083 Typo in guid     | May 2020              |
|                       | definition of CCIX    |                       |
|                       | PER Log Error Section |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 2088 Clarifications   | May 2020              |
|                       | on caller-freed       |                       |
|                       | buffers               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 2091 Inconsistency in | May 2020              |
|                       | description of        |                       |
|                       | EF                    |                       |
|                       | I_FIRMWARE_MANAGEMENT |                       |
|                       | _CAPSULE_IMAGE_HEADER |                       |
|                       | structure             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 2092 Typo in          | May 2020              |
|                       | definition of PEI     |                       |
|                       | Notification type in  |                       |
|                       | Table 269. Error      |                       |
|                       | record header         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 2095 PCI I/O          | May 2020              |
|                       | attribute typos in    |                       |
|                       | section 14.4 “EFI PCI |                       |
|                       | I/O Protocol"         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | UEFI Runtime Service  | May 2020              |
|                       | Table correction      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 B                 | 2096 Typo in          | May 2020              |
|                       | definition of         |                       |
|                       | EFI_                  |                       |
|                       | JSON_CONFIG_DATA_ITEM |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 1970 Security Command | February 2020         |
|                       | Protocol change for   |                       |
|                       | OPAL RAID devices     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 1998 Update RISC-V    | February 2020         |
|                       | related spec          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2000 JSON Capsule     | February 2020         |
|                       | clarification         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2002 Memory           | February 2020         |
|                       | allocations between   |                       |
|                       | ExitBootServices      |                       |
|                       | calls                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2009 DMTF references  | February 2020         |
|                       | in UEFI spec          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2013 Correct          | February 2020         |
|                       | EFI_BOOT_SERVICES     |                       |
|                       | .DisconnectController |                       |
|                       | contradicting info in |                       |
|                       | Description           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2018                  | February 2020         |
|                       | EFI_EDID_OVERR        |                       |
|                       | IDE_PROTOCOL_GET_EDID |                       |
|                       | should take an        |                       |
|                       | EFI_HANDLE as         |                       |
|                       | ChildHandle           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2020                  | February 2020         |
|                       | EFI_LOADED_IMAGE      |                       |
|                       | _PROTOCOL.LoadOptions |                       |
|                       | does not mention it   |                       |
|                       | is related to Load    |                       |
|                       | Options.              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2025 Capsule Depex    | February 2020         |
|                       | Length Declaration    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2026 FMP Capsule      | February 2020         |
|                       | Image Header          |                       |
|                       | extension             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2029 Add missing      | February 2020         |
|                       | GUIDs in Appendix N   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2030 Fix spec index   | February 2020         |
|                       | to show the Appendix  |                       |
|                       | chapters              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2034 Depex added      | February 2020         |
|                       | description           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2035 Fix OUT          | February 2020         |
|                       | parameters marked as  |                       |
|                       | IN OUT                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2036 SetVariable      | February 2020         |
|                       | errata: clarify that  |                       |
|                       | in-place variable     |                       |
|                       | update is supported   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2038 Configuration    | February 2020         |
|                       | Tables Errata         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2041                  | February 2020         |
|                       | EFI_EVENT_GRO         |                       |
|                       | UP_EXIT_BOOT_SERVICES |                       |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2050 Incomplete list  | February 2020         |
|                       | of                    |                       |
|                       | EFI_SER               |                       |
|                       | VICE_BINDING_PROTOCOL |                       |
|                       | protocols             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2049                  | February 2020         |
|                       | Run                   |                       |
|                       | timeServicesSupported |                       |
|                       | EFI variable should   |                       |
|                       | be a config table     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2051 Typo in Table -  | February 2020         |
|                       | CPER IA32/X64 Bus     |                       |
|                       | Check Structure       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8 A                 | 2053 Figure/Table     | February 2020         |
|                       | Numbers are           |                       |
|                       | Duplicated in         |                       |
|                       | Appendices            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1832 Extend SERIAL_IO | March 2019            |
|                       | with DeviceTypeGuid   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1834 UEFI REST EX     | March 2019            |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1853 Adding support   | March 2019            |
|                       | for a REST style      |                       |
|                       | formset               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1858 New Device Path  | March 2019            |
|                       | for bootable NVDIMM   |                       |
|                       | namespaces            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1861 New              | March 2019            |
|                       | EFI                   |                       |
|                       | _MEMORY_RANGE_CAPSULE |                       |
|                       | Descriptor            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1866 GetInfo() of     | March 2019            |
|                       | Adapter Information   |                       |
|                       | Protocol should have  |                       |
|                       | a provision for IHV   |                       |
|                       | to return no data     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1872                  | March 2019            |
|                       | Peripheral-attached   |                       |
|                       | Memory                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1876 Remove the EBC   | March 2019            |
|                       | support requirement   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1879 Clarification of | March 2019            |
|                       | REST (EX) protocol    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1908 Update of        | March 2019            |
|                       | uncommitted data in   |                       |
|                       | the FOROM_OPEN        |                       |
|                       | callback              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1919 Memory           | March 2019            |
|                       | Cryptography          |                       |
|                       | Attribute             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1920 Redfish Discover | March 2019            |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1921 HTTPS hostname   | March 2019            |
|                       | validation            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1924 Update to        | March 2019            |
|                       | EFI_REST_EX_PROT      |                       |
|                       | OCOL.AsyncSendReceive |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1925 Clarify          | March 2019            |
|                       | requirement of REST   |                       |
|                       | related protocols     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1926 New UEFI Spec    | March 2019            |
|                       | Revision --> 2.8      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1935 UEFI JSON        | March 2019            |
|                       | Capsule Support       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1936 ResetSystem -    | March 2019            |
|                       | support ResetData for |                       |
|                       | all status scenarios. |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1937 Behavior of      | March 2019            |
|                       | default values        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1941 New EFI REST     | March 2019            |
|                       | JSON Structure        |                       |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1942 Adding           | March 2019            |
|                       | dependency expression |                       |
|                       | capability into FMP   |                       |
|                       | type capsules         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1947 Keyword strings  | March 2019            |
|                       | of Configuration      |                       |
|                       | Keyword Handler       |                       |
|                       | Protocol Enhancements |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1953 Add document     | March 2019            |
|                       | version# conventions  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1954 set              | March 2019            |
|                       | (*Attributes) when    |                       |
|                       | GetVariable() returns |                       |
|                       | EFI_BUFFER_TOO_SMALL  |                       |
|                       | and Attributes is     |                       |
|                       | non-NULL              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1956 Platform to      | March 2019            |
|                       | honor ActionRequest   |                       |
|                       | for Action changing   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1961 Add              | March 2019            |
|                       | EFI_UNSUPPORTED to    |                       |
|                       | EFI_RUNTIME_SERVICES  |                       |
|                       | calls                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1966 Add new capsule  | March 2019            |
|                       | processing error      |                       |
|                       | codes                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1974 Add new CCIX PER | March 2019            |
|                       | Log Error Section to  |                       |
|                       | appendix              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.8                   | 1996 Firmware         | March 2019            |
|                       | Processing of the     |                       |
|                       | Capsule Identified by |                       |
|                       | EFI                   |                       |
|                       | _JSON_CAPSULE_ID_GUID |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1773 Clarify The EFI  | March 2019            |
|                       | System Table entry    |                       |
|                       | for capsule image     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1801 ExtractConfig()  | March 2019            |
|                       | format may change     |                       |
|                       | when called multiple  |                       |
|                       | times                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1835 Misleading /     | March 2019            |
|                       | unclear statement     |                       |
|                       | about EFI-bootability |                       |
|                       | of UDF media          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1838 RGB/BGR          | March 2019            |
|                       | Contradiction in 2.7  |                       |
|                       | GOP                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1841 BluetoothLE ECR  | March 2019            |
|                       | - support             |                       |
|                       | autoreconnect         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1842 BluetoothLE ECR  | March 2019            |
|                       | - Add missing         |                       |
|                       | Conne                 |                       |
|                       | ctionCompleteCallback |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1843 HTTP Example     | March 2019            |
|                       | Code Update           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1844 Replace          | March 2019            |
|                       | obsoleted RFC number  |                       |
|                       | with new number for   |                       |
|                       | TCP                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1845 Clarification on | March 2019            |
|                       | AIP types "Network    |                       |
|                       | boot" and "SAN MAC    |                       |
|                       | Address"              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1846 EFI_LOAD_FILE2   | March 2019            |
|                       | requirement           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1865 Adding           | March 2019            |
|                       | clarification in      |                       |
|                       | EFI_NOT_READY for     |                       |
|                       | ReadKeyStrokeEx()     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1869 Clarify FMP      | March 2019            |
|                       | buffer too small      |                       |
|                       | behavior              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1874 Add RFC3021 to   | March 2019            |
|                       | reference in uefi.org |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1875 Clarify platform | March 2019            |
|                       | specific elements in  |                       |
|                       | chapter 2.6.2         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1878 Errata - Make    | March 2019            |
|                       | DHCP server optional  |                       |
|                       | for HTTP boot         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1880 Arm binding EL2  | March 2019            |
|                       | register state        |                       |
|                       | clarification         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1890                  | March 2019            |
|                       | EfiMemoryMappedIO     |                       |
|                       | Usage Clarification   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1897 Clarification on | March 2019            |
|                       | mapping of UEFI       |                       |
|                       | memory attributes to  |                       |
|                       | ARM memory types and  |                       |
|                       | paging attributes     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1899 Errata: Clarify  | March 2019            |
|                       | EFI_INVALID_PARAMETER |                       |
|                       | for                   |                       |
|                       | FMP->GetImageInfo()   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1901 GPT Protective   | March 2019            |
|                       | MBR description       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1902 CapsuleImageSize | March 2019            |
|                       | Clarification         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1903 Root Directory   | March 2019            |
|                       | File Name             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1906 ACPI Table       | March 2019            |
|                       | Pointer Installation  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1908 Update of        | March 2019            |
|                       | uncommitted data in   |                       |
|                       | the FOROM_OPEN        |                       |
|                       | callback              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1923 Syntax error in  | March 2019            |
|                       | EFI iSCSI Initiator   |                       |
|                       | Name Protocol         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1957 Request to add   | March 2019            |
|                       | status code           |                       |
|                       | EFI_DEVICE_ERROR for  |                       |
|                       | ExtractConfig         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1964 Print disclaimer | March 2019            |
|                       | for all future UEFI   |                       |
|                       | specs                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7B                  | 1987 incorrect        | March 2019            |
|                       | VLAN_CONFIG_SET       |                       |
|                       | function definition   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7A                  | 1830 Label Protocol - | August 2017           |
|                       | EFI_NVD               |                       |
|                       | IMM_LABEL_FLAGS_LOCAL |                       |
|                       | definition needs to   |                       |
|                       | be updated            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7A                  | 1829 Label Protocol   | August 2017           |
|                       | Section - Missing     |                       |
|                       | define for            |                       |
|                       | EFI_NVDIMM            |                       |
|                       | _LABEL_FLAGS_UPDATING |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7A                  | 1823 Modifications to | August 2017           |
|                       | the examples of the   |                       |
|                       | PCI Option ROM image  |                       |
|                       | combinations          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7A                  | 1822 UEFI 2.7         | August 2017           |
|                       | Organization chapter  |                       |
|                       | duplicated            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7A                  | 1821 Modify the       | August 2017           |
|                       | requirement to enable |                       |
|                       | PCI Bus Mastering     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7A                  | 1817 NVDIMM Label     | August 2017           |
|                       | Protocol - SetCookie  |                       |
|                       | SerialNumber needs to |                       |
|                       | be UINT32 NOT UINT64  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7A                  | 1816 Clarification of | August 2017           |
|                       | Using HttpConfigData  |                       |
|                       | in HTTP protocol      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7A                  | 1815 OpenProtocol() / | August 2017           |
|                       | EFI_ALREADY_STARTED   |                       |
|                       | should output         |                       |
|                       | existent Interface    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7A                  | 1808 Clarification of | August 2017           |
|                       | using option 43 in    |                       |
|                       | PXE v2.1              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1779 Adjusting UEFI   | April 2017            |
|                       | version to UEFI 2.7   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1771BluetoothLE minor | April 2017            |
|                       | fix                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1762 UEFI UFS         | April 2017            |
|                       | DEVICECONFIG Protocol |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1751 Update DNS       | April 2017            |
|                       | Device Path           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1750 Add new data     | April 2017            |
|                       | type to EFI           |                       |
|                       | Supplicant Protocol   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1745 NVDIMM Label     | April 2017            |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1744 NVDIMMBlock      | April 2017            |
|                       | Translation Table     |                       |
|                       | (BTT) Protocol        |                       |
|                       | {NewChapter}          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1730 HII Popup        | April 2017            |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1726 Host and I/O     | April 2017            |
|                       | defense               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1720 Have Partition   | April 2017            |
|                       | driver publish        |                       |
|                       | addition information  |                       |
|                       | for MBR/GPT partition |                       |
|                       | types.                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1719 Add EFI HTTP     | April 2017            |
|                       | Boot Callback         |                       |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1718 Allow SetData to | April 2017            |
|                       | clear configuration   |                       |
|                       | in                    |                       |
|                       | Ip4Config2/Ip6Config  |                       |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1716 Add BluetoothLE  | April 2017            |
|                       | ECR                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1711 Firmware Error   | April 2017            |
|                       | Record Update         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1707 Clarification of | April 2017            |
|                       | Private Authenticated |                       |
|                       | Variables             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1701 Add wildcard     | April 2017            |
|                       | support to            |                       |
|                       | RegisterKeyNotify     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1690 Reset            | April 2017            |
|                       | Notification Protocol |                       |
|                       | Update                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1689 Secure Boot with | April 2017            |
|                       | Externally Managed    |                       |
|                       | Configuration         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1685 Key Management   | April 2017            |
|                       | Services (KMS)        |                       |
|                       | Protocol Enhancement  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1672 UEFI Variable    | April 2017            |
|                       | Enhancements          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1654 New AIP          | April 2017            |
|                       | Information block for |                       |
|                       | wireless NIC          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1652 Add DNS device   | April 2017            |
|                       | path node             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1647 UEFI binding for | April 2017            |
|                       | RISC-V                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1641 Simplify         | April 2017            |
|                       | SecureBoot Revocation |                       |
|                       | and Usage of          |                       |
|                       | VerifySignature       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1641 Simplify Secure  | April 2017            |
|                       | Boot Revocation and   |                       |
|                       | Usage of              |                       |
|                       | VerifySignature       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1627 Support ASCII    | April 2017            |
|                       | RegEx Patterns in     |                       |
|                       | EFI_REGULA            |                       |
|                       | R_EXPRESSION_PROTOCOL |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1627 EFI regular      | April 2017            |
|                       | expression syntax     |                       |
|                       | type definitions      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1623 New              | April 2017            |
|                       | EFI_HTTP_STATUS_CODE  |                       |
|                       | enum for 308          |                       |
|                       | Permanent Redirect    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.7                   | 1623 New              | April 2017            |
|                       | EFI_HTTP_STATUS_CODE  |                       |
|                       | enum for 308          |                       |
|                       | Permanent Redirect    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1772 Clarify          | April 2017            |
|                       | EFI_NOT_READY in      |                       |
|                       | Media State of AIP    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1767 Incorrect        | April 2017            |
|                       | structure definition  |                       |
|                       | for                   |                       |
|                       | EF                    |                       |
|                       | I_IFR_RESET_BUTTON_OP |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1742 Clairfy PK       | April 2017            |
|                       | enrolling in user     |                       |
|                       | mode                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1741 The memory map   | April 2017            |
|                       | returne               |                       |
|                       | dByBS->GetMemoryMap() |                       |
|                       | mayContain impossible |                       |
|                       | values.               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1739 typos -Broken    | April 2017            |
|                       | references link.      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1729Cleanup of ACPI   | April 2017            |
|                       | 2.0 references in     |                       |
|                       | UEFI spec             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1708 Typos in Imge    | April 2017            |
|                       | Decode and Image Ex   |                       |
|                       | Protocols             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1700 Align ACPI       | April 2017            |
|                       | descriptor            |                       |
|                       | definitions in PCI    |                       |
|                       | I/O and PCI           |                       |
|                       | RootBridge I/O        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1698 Update to Mantis | April 2017            |
|                       | 1613 -                |                       |
|                       | GetNextVariable       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1691 Remove/Deprecate | April 2017            |
|                       | SMM Communication     |                       |
|                       | ACPI Table            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1682 HII Protocol     | April 2017            |
|                       | StatusCodes           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1678 Simplify the     | April 2017            |
|                       | ACPI Table GUID       |                       |
|                       | declarations          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1675 section 30.5.1   | April 2017            |
|                       | typo                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1668 Duplicate GUID   | April 2017            |
|                       | issue - mustChange    |                       |
|                       | the Image Decoder     |                       |
|                       | Protocol GUID         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1655 HTTP errata      | April 2017            |
|                       | inConfigure()         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1653 Incorrect        | April 2017            |
|                       | errorCode value in    |                       |
|                       | MTFTP6                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1634 Update to the    | April 2017            |
|                       | EFI_SIMPL             |                       |
|                       | E_TEXT_INPUT_PROTOCOL |                       |
|                       | TPL restriction       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1629 Errata in        | April 2017            |
|                       | GetVariable           |                       |
|                       | description           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1625 Clarification of | April 2017            |
|                       | HTTPBoot wire         |                       |
|                       | protocol “HTTPClient” |                       |
|                       | VendorClass Option    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1624 Fix spelling     | April 2017            |
|                       | typo in               |                       |
|                       | EFI_HTTP_STATUS_CODE  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1613                  | April 2017            |
|                       | GetNextVariableName   |                       |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1612 ResetSystem      | April 2017            |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1609 UEFI Errata -    | April 2017            |
|                       | Address Security      |                       |
|                       | problems in the       |                       |
|                       | Pkcs7Verify Protocol  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1608 Enhance          | April 2017            |
|                       | EFI_IFR_NUMERIC       |                       |
|                       | (Step)                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1586 Errors in        | April 2017            |
|                       | appendix N for ARM    |                       |
|                       | ProcessorContext      |                       |
|                       | Information           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1584 WIFI errata      | April 2017            |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1580 Correct some     | April 2017            |
|                       | typos                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1559 Clarify return   | April 2017            |
|                       | value for NULL        |                       |
|                       | pointer in            |                       |
|                       | LocateProtocol() API  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1557 secureBoot and   | April 2017            |
|                       | auth variable errata  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1556 HTTPv6Boot DHCP  | April 2017            |
|                       | Options Errata        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1555 USB Function     | April 2017            |
|                       | port protocol errata  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1554 fix to ecr 1539  | April 2017            |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1553 os recoveryBoot  | April 2017            |
|                       | option errata         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1551                  | April 2017            |
|                       | EFIB                  |                       |
|                       | luetoothConfiguration |                       |
|                       | Protocol Errata       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6B                  | 1550 Replace FTP4     | April 2017            |
|                       | dataCallback          |                       |
|                       | pointe                |                       |
|                       | r-to-function-pointer |                       |
|                       | with regular function |                       |
|                       | pointer               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6A                  | SameContent as        | December 2016         |
|                       | version 2.6,But with  |                       |
|                       | the Adobe             |                       |
|                       | “accessibility”       |                       |
|                       | feature activated so  |                       |
|                       | text-to-speech will   |                       |
|                       | work.                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1548ClarifyBoot       | January, 2016         |
|                       | procedure when file   |                       |
|                       | name is absent2.      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1547Clarify           | January, 2016         |
|                       | requirements for      |                       |
|                       | setting the PK        |                       |
|                       | variable.             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1544 DNS lookup API   | January, 2016         |
|                       | spelling              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1543 ip4/6Config      | January, 2016         |
|                       | policy errata/2.6     |                       |
|                       | update                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1542 UEFI 2.6         | January, 2016         |
|                       | supplicant errata     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1539 New              | December, 2015        |
|                       | EFI_HTTP_ERROR        |                       |
|                       | StatusCode            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1538 UEFI TLS errata  | December, 2015        |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1536 UEFI 2.6 Errata  | December, 2015        |
|                       | : IMAGE EX Protocol   |                       |
|                       | and EFI HII Image     |                       |
|                       | Decoder protocol      |                       |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1534                  | December, 2015        |
|                       | EditorialComments     |                       |
|                       | against 2.6 Final     |                       |
|                       | Draft                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1533Bugs in the HTTP  | December, 2015        |
|                       | usage example         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1523Comments against  | December, 2015        |
|                       | 2.6 Draft             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1522 AArch64Bindings  | December, 2015        |
|                       | AlignmentBit errata   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1521Comment against   | December, 2015        |
|                       | UEFI.next draft -     |                       |
|                       | M1479                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1519 Version for the  | December, 2015        |
|                       | next UEFI spec is...  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1518Comments against  | December, 2015        |
|                       | 2.6 Draft             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1516                  | December, 2015        |
|                       | EditorialComments     |                       |
|                       | against 2.6 Draft     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1509                  | December, 2015        |
|                       | EFI                   |                       |
|                       | _PLATFORM_TO_DRIVER_C |                       |
|                       | ONFIGURATION_PROTOCOL |                       |
|                       | Response to           |                       |
|                       | unsupported           |                       |
|                       | ParameterTypeGuid     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1508 Lack of          | December, 2015        |
|                       | flexibility and       |                       |
|                       | realism in exception  |                       |
|                       | levelChoice           |                       |
|                       | whenCalling runtime   |                       |
|                       | services              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1507 Insufficient     | December, 2015        |
|                       | qualification of page |                       |
|                       | attributes for        |                       |
|                       | AArch64               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1502 PCI IO Define    | November, 2015        |
|                       | how to use the        |                       |
|                       | Address Translation   |                       |
|                       | Offset for systems    |                       |
|                       | that are not mapped   |                       |
|                       | 1:1                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1501 Define the usage | November, 2015        |
|                       | of the "Address Space |                       |
|                       | Granularity" field is |                       |
|                       | defined in the PCI    |                       |
|                       | Root IO               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1496Bad table         | November, 2015        |
|                       | reference in 13.2     |                       |
|                       | EFI_P                 |                       |
|                       | CI_ROOT_BRIDGE_IO_PRO |                       |
|                       | TOCOL.Configuration() |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1494 Errata against   | November, 2015        |
|                       | UEFI 2.5 Properties   |                       |
|                       | Table                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1493 Updates to the   | November, 2015        |
|                       | SD_MMC_PASS_THRU      |                       |
|                       | interface             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1492 wireless         | November, 2015        |
|                       | macConnection         |                       |
|                       | protocol II errata    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1491 supplicant       | November, 2015        |
|                       | errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1480 Refine Progress  | November, 2015        |
|                       | description in        |                       |
|                       | EFI_KEY               |                       |
|                       | WORD_HANDLER_PROTOCOL |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1479 UEFI Properties  | November, 2015        |
|                       | TableClarification    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1471 SD/eMMC PassThru | November, 2015        |
|                       | Protocol update       |                       |
|                       | (follow up to mantis  |                       |
|                       | 1376)                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1467 New API -        | November, 2015        |
|                       | EFI_WIRELESS_MAC_C    |                       |
|                       | ONNECTION_II_PROTOCOL |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1466 UEFI Ram disk    | November, 2015        |
|                       | protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1452 Minor edits to   | November, 2015        |
|                       | 0001409               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1414 Generalisation   | November, 2015        |
|                       | ofCommunication       |                       |
|                       | method in Appendix O  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1409 EFI HII ImageEX  | November, 2015        |
|                       | protocol and EFI HII  |                       |
|                       | Image Decoder         |                       |
|                       | protocols             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1408 EFI HII Font EX  | November, 2015        |
|                       | protocol and EFI HII  |                       |
|                       | Font Glyph Generator  |                       |
|                       | protocols             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1402 Add              | November, 2015        |
|                       | EFI_BRO               |                       |
|                       | WSER_ACTION_SUBMITTED |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1383 Adding an        | November, 2015        |
|                       | EraseBlocks()         |                       |
|                       | function to a new     |                       |
|                       | protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1376 SD/eMMC PassThru | November, 2015        |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.6                   | 1357 ARMCPER          | November, 2015        |
|                       | extensions            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1481 new              | October 2015          |
|                       | networkConfig2        |                       |
|                       | protocol data         |                       |
|                       | structure has a magic |                       |
|                       | number                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1477 AllowCloseEvent  | October 2015          |
|                       | toBeCalled within the |                       |
|                       | Notification Function |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1476 Update to        | October 2015          |
|                       | Indicate              |                       |
|                       | thatCloseEvent        |                       |
|                       | Unr                   |                       |
|                       | egistersCorresponding |                       |
|                       | Protocol Notification |                       |
|                       | Registrations         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1472 ATA Pass Thru    | October 2015          |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1469 UNDI Errata -    | October 2015          |
|                       | add more statistics   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1468 Errata on UEFI   | October 2015          |
|                       | Supplicant protocol   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1451 Memory           | October 2015          |
|                       | MapConsistency        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1441 UEFI2.5A - UNDI  | October 2015          |
|                       | ProtocolClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1426 UEFI 2.5 typo    | October 2015          |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1424 Incorrect link   | October 2015          |
|                       | in Section 22.1 FMP   |                       |
|                       | GetImageInfo()        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1421 Misc HTTP API    | October 2015          |
|                       | typos                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1420                  | October 2015          |
|                       | GetNextHighMonoto     |                       |
|                       | nicCountClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1419 Supplicant       | October 2015          |
|                       | protocol using same   |                       |
|                       | GUID as TLS protocol  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1418 Inconsistent     | October 2015          |
|                       | issues in DNS         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1417 Add              | October 2015          |
|                       | HttpMethodMax to      |                       |
|                       | EFI_HTTP_METHOD enum  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1410Clarifications in | October 2015          |
|                       | appendix O            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1407 Networking       | October 2015          |
|                       | errata -              |                       |
|                       | EFI_HTTP_STATUS typos |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1405 Errata in table  | October 2015          |
|                       | 271 in Appendix O     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1399Clarification for | October 2015          |
|                       | EFI_BROWSER_ACT       |                       |
|                       | ION_REQUEST_RECONNECT |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1398 Errata update to | October 2015          |
|                       | the runtime           |                       |
|                       | GetVariable operation |                       |
|                       | documentation         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1388 Missed memory    | October 2015          |
|                       | type fixes            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1381 Remove           | October 2015          |
|                       | informativeContent in |                       |
|                       | 12.6.1                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1365 7.4 Virtual      | October 2015          |
|                       | Memory Services lists |                       |
|                       | Section 2.3.2 through |                       |
|                       | Section 2.3.4.        |                       |
|                       | incorrectly           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1363 Short form URI   | October 2015          |
|                       | device path           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  | 1209 UEFI networking  | October 2015          |
|                       | APIChapter 2.6        |                       |
|                       | requirements errors   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5A                  |                       | October 2015          |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1364 Extend           | April, 2015           |
|                       | supplicant data type  |                       |
|                       | for EAP               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1362 HTTPBoot         | April, 2015           |
|                       | typos/bugs            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1360 Vendor Range for | April, 2015           |
|                       | UEFI memory Types     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1358 v2.5 amendment   | April, 2015           |
|                       | and v2.4 errata       |                       |
|                       | (missed               |                       |
|                       | implementation of     |                       |
|                       | Mantis 1089)          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1353 SATA Device Path | April, 2015           |
|                       | Node Errata           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1352 Errata for 1263  |                       |
|                       | and 1227              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1350 Keyword Strings  | April, 2015           |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1348 ERRATA - Section | April, 2015           |
|                       | 10.12                 |                       |
|                       | EFI_ADAPTER_INFOR     |                       |
|                       | MATION_PROTOCOLCustom |                       |
|                       | Types                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1347Boot Manager      | April, 2015           |
|                       | Policy Errata         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1346 Mantis 1288      | April, 2015           |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1345                  | April, 2015           |
|                       | EFI_USB2_HC_PROTOCOL  |                       |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1342 DNS6 - friendly  | April, 2015           |
|                       | amendment for         |                       |
|                       | reviewBy USWG         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1341 DNS4 - friendly  | April, 2015           |
|                       | amendment toBe        |                       |
|                       | reviewedBy USWG       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1339 Errata in        | April, 2015           |
|                       | section 7.2.3.2       |                       |
|                       | Hardware Error Record |                       |
|                       | Variables             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1309 Disallow         | April, 2015           |
|                       | EFI_VA                |                       |
|                       | RIABLE_AUTHENTICATION |                       |
|                       | from SecureBoot       |                       |
|                       | Policy Variables      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1308 Fix typo's found | February, 2015        |
|                       | in the                |                       |
|                       | final/published UEFI  |                       |
|                       | 2.4 ErrataB spec      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1304 Add              | February, 2015        |
|                       | IMAGE_UPDATABLE_V     |                       |
|                       | ALID_WITH_VENDOR_CODE |                       |
|                       | to FMPCheck image     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1303 Update the UEFI  | February, 2015        |
|                       | version to reflect    |                       |
|                       | new revision          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1288 The Macro        | February, 2015        |
|                       | definitionConflict in |                       |
|                       | EFI_                  |                       |
|                       | SIMPLE_TEXT_OUTPUT_PR |                       |
|                       | OTOCOL.SetAttribute() |                       |
|                       | in UEFI 2.4B          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1287 Errata: EFI      | February, 2015        |
|                       | Driver Supported EFI  |                       |
|                       | Version not matching  |                       |
|                       | the spec revision     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1269Configuration     | February, 2015        |
|                       | Routing Protocol      |                       |
|                       | andConfiguration      |                       |
|                       | String Updates        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1268 RAM Disk UEFI    | February, 2015        |
|                       | Device Path Node      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1266 UEFI.Next        | February, 2015        |
|                       | Feature - IP_CONFIG2  |                       |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1263Customized        | February, 2015        |
|                       | Deployment of         |                       |
|                       | SecureBoot            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1257Correct the       | February, 2015        |
|                       | typedef definitions   |                       |
|                       | for                   |                       |
|                       | EFI_BOO               |                       |
|                       | T_SERVICES/EFI_RUNTIM |                       |
|                       | E_SERVICES--Reiterate |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1255 UFS Device Path  | February, 2015        |
|                       | Node Length           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1254 SD Device Path   | February, 2015        |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1251                  | February, 2015        |
|                       | EFI_REGULA            |                       |
|                       | R_EXPRESSION_PROTOCOL |                       |
|                       | and EFI_IFR_MATCH2    |                       |
|                       | HII op-code           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1244 sections of the  | February, 2015        |
|                       | spec mis-arranged     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1234 UEFI.Next        | February, 2015        |
|                       | feature - SmartCard   |                       |
|                       | edge protocol         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1227 UEFI.Next        | February, 2015        |
|                       | feature - Platform    |                       |
|                       | recovery              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1224 UEFI.Next -      | February, 2015        |
|                       | Adding support for No |                       |
|                       | executable data areas |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1223 UEFI.Next        | February, 2015        |
|                       | networking features   |                       |
|                       | -Chapter 2.6          |                       |
|                       | requirements          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1222 UEFI.Next        | February, 2015        |
|                       | feature -BMC/Service  |                       |
|                       | Processor Device Path |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1221 UEFI.Next        | February, 2015        |
|                       | feature - REST        |                       |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1220 UEFI.Next        | February, 2015        |
|                       | feature -Bluetooth    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1219 UEFI.Next        | February, 2015        |
|                       | Feature - UEFI TLS    |                       |
|                       | API                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1218 UEFI.Next        | February, 2015        |
|                       | feature - EAP2        |                       |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1217 UEFI.Next        | February, 2015        |
|                       | feature - WIFI        |                       |
|                       | support               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1216 UEFI.next        | February, 2015        |
|                       | feature - DNS version |                       |
|                       | 6                     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1215 UEFI.Next        | February, 2015        |
|                       | feature - DNS version |                       |
|                       | 4                     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1214 UEFI.Next        | February, 2015        |
|                       | feature - HTTPBoot    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1213 UEFI.Next        | February, 2015        |
|                       | feature - HTTP helper |                       |
|                       | API                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1212 UEFI.Next        | February, 2015        |
|                       | feature - HTTP API    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1204 new UEFI USB     | February, 2015        |
|                       | Function I/O Protocol |                       |
|                       | addition to the UEFI  |                       |
|                       | spec                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1201 Exposing Memory  | February, 2015        |
|                       | Redundancy to OSPM    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1199 Add NVM Express  | February, 2015        |
|                       | Pass Thru Protocol    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1191 Add new          | February, 2015        |
|                       | SMBIOS3_TABLE_GUID in |                       |
|                       | EF                    |                       |
|                       | I_CONFIGURATION_TABLE |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1186                  | February, 2015        |
|                       | AArch64               |                       |
|                       | BindingClarifications |                       |
|                       | and errata            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1183 New Protocol     | February, 2015        |
|                       | with 2 Function for   |                       |
|                       | PKCS7 Signature       |                       |
|                       | Verification Services |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1174 errata - Error   | February, 2015        |
|                       | in EFI_IFR_PASSWORD   |                       |
|                       | logic flowchart       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1167 Persistent       | February, 2015        |
|                       | Memory Type support   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1166 hash 2 protocol  | February, 2015        |
|                       | errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1163                  | February, 2015        |
|                       | InlineCryptographic   |                       |
|                       | Interface Protocol    |                       |
|                       | proposal              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1159 Proposal for     | February, 2015        |
|                       | System Prep           |                       |
|                       | Applications          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1158 errata -Boot     | February, 2015        |
|                       | managerClarification  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1147--REDACT          | February, 2015        |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1121 IPV6 support     | February, 2015        |
|                       | from UNDI             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1109 SmartCard Reader | February, 2015        |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1103 Longer term      | February, 2015        |
|                       | NewCPER Memory        |                       |
|                       | Section               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1091Clarification of  | February, 2015        |
|                       | handle to host FMP    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1090 ESRT: EFI System | February, 2015        |
|                       | Resource Table        |                       |
|                       | andComponent firmware |                       |
|                       | updates               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.5                   | 1071 New              | February, 2015        |
|                       | EFI_HASH2_PROTOCOL    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1308 Fix typo's found | January 2015          |
|                       | in the                |                       |
|                       | final/published UEFI  |                       |
|                       | 2.4 ErrataB spec      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1287 Errata: EFI      | January 2015          |
|                       | Driver Supported EFI  |                       |
|                       | Version not matching  |                       |
|                       | the spec revision     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1257Correct the       | January 2015          |
|                       | typedef definitions   |                       |
|                       | for                   |                       |
|                       | EFI_BOOT_SERVICES     |                       |
|                       | /EFI_RUNTIME_SERVICES |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1244 sections of the  | January 2015          |
|                       | spec misarranged      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1211 EFI_LOAD_OPTION  | January 2015          |
|                       | Definition            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1209 Errata - UEFI    | January 2015          |
|                       | networking APIChapter |                       |
|                       | 2.6 requirements      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1205 Errata for Hii   | January 2015          |
|                       | Set item              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1200 Universal Flash  | January 2015          |
|                       | Storage (UFS) Device  |                       |
|                       | Path                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1198                  | January 2015          |
|                       | EFI_ATA_PASS_THRU_    |                       |
|                       | PROTOCOLClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1194 Add              | January 2015          |
|                       | EFI_IFR_FL            |                       |
|                       | AG_RECONNECT_REQUIRED |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1192Cleanup GUID      | January 2015          |
|                       | formatting issues     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1186                  | January 2015          |
|                       | AArch64               |                       |
|                       | BindingClarifications |                       |
|                       | and errata            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1185 errata - tcp api | January 2015          |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1184 errata - snp     | January 2015          |
|                       | modeClarification     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1182 Errata - UEFI    | January 2015          |
|                       | URI Device path issue |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1174 errata - Error   | January 2015          |
|                       | in EFI_IFR_PASSWORD   |                       |
|                       | logic flowchart       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1173 EFI_IFR_NUMERIC  | July 11, 2014         |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1172 EfiACPIMemoryNVS | July 11, 2014         |
|                       | definition missing S4 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1170 Errata pxeBc     | July 11, 2014         |
|                       | apiClarifiation       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1169 Errata -         | July 11, 2014         |
|                       | volatile networking   |                       |
|                       | variableCleanup       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1168 MTFTP Errata     | July 11, 2014         |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1165 Option rom       | July 11, 2014         |
|                       | layout errata         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1162 Typo in          | July 11, 2014         |
|                       | Reinsta               |                       |
|                       | llProtocolInterface() |                       |
|                       | EFI 1.10 Extension    |                       |
|                       | section               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1150 Missing          | July 11, 2014         |
|                       | LineBreakCharacter    |                       |
|                       | (HII Errata)          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1147                  | July 11, 2014         |
|                       | EFI                   |                       |
|                       | _USB2_HC_PROTOCOL.Asy |                       |
|                       | ncInterruptTransfer() |                       |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1141 UEFI errata -    | July 11, 2014         |
|                       | ia32/x64 vector       |                       |
|                       | register management   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1140UEFI Errata -     | July 11, 2014         |
|                       | image execution info  |                       |
|                       | table                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1139 UEFI Errata on   | July 11, 2014         |
|                       | the storage           |                       |
|                       | securityCommand       |                       |
|                       | protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1066                  | July 11, 2014         |
|                       | Errata--reference to  |                       |
|                       | missing table (90)    |                       |
|                       | removed               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1043 Ability to       | July 11, 2014         |
|                       | refresh the entire    |                       |
|                       | form [newContent]     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4C                  | 1042 AddBrowser       | July 11, 2014         |
|                       | Action Request        |                       |
|                       | "reconnect"           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1146 Typos andBroken  | April 17, 2014        |
|                       | links                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1137 Typographic      | April 16, 2014        |
|                       | errors in the 2.4     |                       |
|                       | ErrataB draft         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1128 URI device path  | April 4, 2014         |
|                       | node                  |                       |
|                       | redux--supersedes     |                       |
|                       | (defunct) 1119        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1127 USB Errata -     | March 27, 2014        |
|                       | unnecessary           |                       |
|                       | restriction on UEFI   |                       |
|                       | interrupt transfer    |                       |
|                       | types                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1124 Adding text      | March 27, 2014        |
|                       | description for NVMe  |                       |
|                       | device node           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1122Correct           | March 27, 2014        |
|                       | misleading language   |                       |
|                       | in the UEFI 2.4a      |                       |
|                       | specification about   |                       |
|                       | the                   |                       |
|                       | EFI_AD                |                       |
|                       | APTER_INFORMATION_PRO |                       |
|                       | TOCOL.EFI_ADAPTER_INF |                       |
|                       | O_GET_SUPPORTED_TYPES |                       |
|                       | function              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1120 Make time stamp  | March 27, 2014        |
|                       | handlingConsistent    |                       |
|                       | around all of the     |                       |
|                       | networking API’s      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1118 Network          | March 27, 2014        |
|                       | Performance           |                       |
|                       | E                     |                       |
|                       | nhancementsConcerning |                       |
|                       | Volatile Variables    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1115Clarification on  | March 27, 2014        |
|                       | the usage of XMM/FPU  |                       |
|                       | instructions from     |                       |
|                       | within a UEFI Runtime |                       |
|                       | Service on an x64     |                       |
|                       | processor             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1111 Errors in        | March 27, 2014        |
|                       | D                     |                       |
|                       | isconnectController() |                       |
|                       | returnCode            |                       |
|                       | descriptions          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1101 Errata -         | March 27, 2014        |
|                       | Reins                 |                       |
|                       | tallProtocolInterface |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1092Clarification to  | March 27, 2014        |
|                       | PCI Option ROM Driver |                       |
|                       | Loading Description   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1085 Error--added in  | April 17, 2014        |
|                       | missing text approved |                       |
|                       | for 2.4A              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4B                  | 1014 HIIConfig Access | April 3, 2014         |
|                       | Protocol Errata       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1089 Short-termCPER   | Nov. 14, 2013         |
|                       | Memory Section errata |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1088 Add revision     | Nov. 6, 2013          |
|                       | #define to            |                       |
|                       | EFI_FILE_PROTOCOL     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1085 Issues with      | Nov.14, 2013          |
|                       | Interactive password  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1082 Mistake in       | Nov. 6, 2013          |
|                       | 2.3.5.1 / 2.3.6.2     |                       |
|                       | Handoff State         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1081 Update Install   | Nov. 6, 2013          |
|                       | Table protocol to     |                       |
|                       | deal with duplicate   |                       |
|                       | tables                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1079 UEFI 2.4: Remove | Nov. 6, 2013          |
|                       | repetitive "the"      |                       |
|                       | (typo)                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1078 Adjust some text | Nov. 6, 2013          |
|                       | for handling          |                       |
|                       | EFI_BR                |                       |
|                       | OWSER_ACTION_CHANGING |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1077 Fix wording in   | Nov. 6, 2013          |
|                       | EVT_SIGN              |                       |
|                       | AL_EXIT_BOOT_SERVICES |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1076 typo in UEFI     | Nov. 6, 2013          |
|                       | v2.3.1d and v2.4      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1075Clarifications to | Nov. 6, 2013          |
|                       | Table 88. Device Node |                       |
|                       | Table (Device Node to |                       |
|                       | TextConversion)       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1074                  | Nov. 6, 2013          |
|                       | AddClarifications on  |                       |
|                       | DMA requirements for  |                       |
|                       | PCI_IO                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1073 Add requirement  | Nov. 6, 2013          |
|                       | for                   |                       |
|                       | EFI_USB_IO_PROTOCOL   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1066 Errata - ISCSI   | Nov. 6, 2013          |
|                       | IPV6 Root             |                       |
|                       | PathClarification     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1064 AIP Errata       | Nov. 6, 2013          |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1063Correction to GPT | Nov. 6, 2013          |
|                       | expression for        |                       |
|                       | SizeofPartitionEntry  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1062                  | Nov. 6, 2013          |
|                       | EFI_CERT_X509_GUID    |                       |
|                       | does not specify      |                       |
|                       | theCertificate        |                       |
|                       | encoding              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1061 UEFI 2.4 section | Nov. 6, 2013          |
|                       | 2.6.2 and 2.6.3 don't |                       |
|                       | use protocol          |                       |
|                       | h                     |                       |
|                       | yperlinksConsistently |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1060                  | Nov. 6, 2013          |
|                       | SlightClarification   |                       |
|                       | to FMP Authentication |                       |
|                       | Requirments           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1059Clarification of  | Nov. 6, 2013          |
|                       | a return statusCode   |                       |
|                       | of HASH protocol      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1058Correct mistake   | Nov. 6, 2013          |
|                       | in the system table   |                       |
|                       | revision              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1056 text             | Nov. 6, 2013          |
|                       | modification to       |                       |
|                       | definition of         |                       |
|                       | EFI_FIRMWARE_IMA      |                       |
|                       | GE_DESCRIPTOR_VERSION |                       |
|                       | 2                     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1055 Disk IO 2 errata | Nov. 6, 2013          |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1054 Deprecate 6 Hash | Nov. 6, 2013          |
|                       | Algorithms with       |                       |
|                       | inconsistent usage    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1053 Reduce Name      | Nov. 6, 2013          |
|                       | space ofCapsule       |                       |
|                       | Result variable to    |                       |
|                       | increase performance  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4 A                 | 1035 PCI Option ROM   | Nov. 6, 2013          |
|                       | Errata (five figures) |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 997 Driver Health     | April 25, 2013        |
|                       | Protocol errorCodes   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 993 (original         |                       |
|                       | ticket--supersededBy  |                       |
|                       | 1026)                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 992 Adapter           | April 25, 2013        |
|                       | Information Protocol  |                       |
|                       | (AIP)                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 991 Greater than 256  | April 25, 2013        |
|                       | NICs support on UNDI  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 968 HII Forms op-code | April 25, 2013        |
|                       | for displaying a      |                       |
|                       | warning message       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 966 Spec typos        | April 25, 2013        |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 964 Disk IO 2         | April 25, 2013        |
|                       | Protocol to support   |                       |
|                       | Async IO              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 963 Add new device    | April 25, 2013        |
|                       | path node NVM Express |                       |
|                       | devices               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 956 Require network   | April 25, 2013        |
|                       | drivers to return     |                       |
|                       | EFI_NO_MEDIA          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 946 ForbidCreation of | April 25, 2013        |
|                       | non-spec variables in |                       |
|                       | EFI_GLOBAL_VARIABLE   |                       |
|                       | namespace             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 920 Add a variable    | April 25, 2013        |
|                       | for indicating out    |                       |
|                       | ofBand key            |                       |
|                       | modification          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 905 Need more         | April 25, 2013        |
|                       | granularity in        |                       |
|                       | EFI_RESET_TYPE to     |                       |
|                       | support platform      |                       |
|                       | specific resets       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1052 UEFI 2.4 Draft   | May 16, 2013          |
|                       | April 25th            |                       |
|                       | -Corrections to ARM   |                       |
|                       | sections              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1050 2.4 Draft April  | May 16, 2013          |
|                       | 25 has missing text   |                       |
|                       | for ECR 1009          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1049 2.4 Draft April  | May 16, 2013          |
|                       | 25 has missing text   |                       |
|                       | for ECR 1008          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1048Comment against   | May 16, 2013          |
|                       | UEFI 2.4 - NVMe       |                       |
|                       | related               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1047Comment on Feb    | May 16, 2013          |
|                       | 25th draft - fix      |                       |
|                       | alignment issue       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1045 PCI OpROM Device | June 28, 2013         |
|                       | ListChanges to        |                       |
|                       | section 14.2          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1044Corrections to    | May 16, 2013          |
|                       | Mantis 1015,          |                       |
|                       | Interruptible driver  |                       |
|                       | diagnostics           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1037 Add 2.4 to the   | May 16, 2013          |
|                       | system table version  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1036Comments on April | May 16, 2013          |
|                       | 25 Draft              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1033                  | May 16, 2013          |
|                       | HiiConfig             |                       |
|                       | Access->ExtractConfig |                       |
|                       | StatusCodes Errata    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1032                  | May 16, 2013          |
|                       | HiiConfigR            |                       |
|                       | outing->ExtractConfig |                       |
|                       | StatusCodes Errata    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1031 NVMe             | April 25, 2013        |
|                       | subtypeConflict       |                       |
|                       | errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1029 Method for       | April 25, 2013        |
|                       | delivery ofCapsule on |                       |
|                       | disk; Method for      |                       |
|                       | reportingCapsule      |                       |
|                       | processing status     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1026 (supersedes 993) | April 25, 2013        |
|                       | Update to the AArch64 |                       |
|                       | proposedBindingChange |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1024Clarification to  | April 25, 2013        |
|                       | the NVMe Device Path  |                       |
|                       | text descriptions     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1023 Definition       | April 25, 2013        |
|                       | ofCapsule format to   |                       |
|                       | deliver update image  |                       |
|                       | to firmware           |                       |
|                       | management protocol   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1022 adapter          | April 25, 2013        |
|                       | information protocol  |                       |
|                       | for NIC iSCSI and     |                       |
|                       | FCoEBootCapabilities  |                       |
|                       | andCurrentBooot Mode. |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1017 AIP Instance -   | April 25, 2013        |
|                       | FCOE SAN MAC Address  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1016 AIP Instance -   | April 25, 2013        |
|                       | Image Update          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1015 Interruptible    | April 25, 2013        |
|                       | driver diagnostics    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1009 Enable hashes    | April 25, 2013        |
|                       | ofCertificates toBe   |                       |
|                       | used for revocation,  |                       |
|                       | and timestamp support |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1008 New Random       | April 25, 2013        |
|                       | Number Generator /    |                       |
|                       | Entropy Protocol      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1007Create a new      | April 25, 2013        |
|                       | Security Technologies |                       |
|                       | section to            |                       |
|                       | avoidBlurring with    |                       |
|                       | SecureBoot            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.4                   | 1002 Timestamp        | April 25, 2013        |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 996 UEFI 2.0 version  | April 3, 2013         |
|                       | number still in the   |                       |
|                       | 2.3.1C spec           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 995CSA linkChange     | April 3, 2013         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 994 Spec typos        | April 3, 2013         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 990 EFI_ATA_PASS_THRU | April 3, 2013         |
|                       | need oneClarification |                       |
|                       | if it supports ATAPI  |                       |
|                       | device                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 989Clarify hot-remove | April 3, 2013         |
|                       | responsibility of     |                       |
|                       | aBus Driver           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 988                   | April 3, 2013         |
|                       | EFI_BLOCK_IO          |                       |
|                       | 2_PROTOCOLBlocksChild |                       |
|                       | from stopping while   |                       |
|                       | doing non-blocking    |                       |
|                       | I/O                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 987                   | April 3, 2013         |
|                       | E                     |                       |
|                       | FI_BLOCK_IO2_PROTOCOL |                       |
|                       | has aCopy pasteBug    |                       |
|                       | describing the Token  |                       |
|                       | Parameter             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 980 Errata on SNP     | April 3, 2013         |
|                       | Media detect          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 978 Error Retun       | April 3, 2013         |
|                       | IndicatesCapsule      |                       |
|                       | requiresBoot Services |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 977 missing statement | April 3, 2013         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 976BrowserCallback    | April 3, 2013         |
|                       | text update to        |                       |
|                       | description           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 975 UNDI errata to    | April 3, 2013         |
|                       | add missing memory    |                       |
|                       | type definitions      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 974 UNDI IncorrectCPB | April 3, 2013         |
|                       | function names ECR    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 973 UNDI              | April 3, 2013         |
|                       | M                     |                       |
|                       | em_Map()Clarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 972 ISCSI DHCP6Boot   | April 3, 2013         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 971 typo              | April 3, 2013         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 970 Typo section      | April 3, 2013         |
|                       | 28.3.8.3.41           |                       |
|                       | EFI_IFR_MODAL_TAG     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 965 File IO Async     | April 3, 2013         |
|                       | extenstion            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 962 Remove 2.3 table  | April 3, 2013         |
|                       | revision number       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 960 Typo in netboot6  | April 3, 2013         |
|                       | description           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 959                   | April 3, 2013         |
|                       | InstallAcpiTable()    |                       |
|                       | does not say what to  |                       |
|                       | do when an attempt is |                       |
|                       | made to install a     |                       |
|                       | duplicate table       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 955Clearing The       | April 3, 2013         |
|                       | Platform Key Errata   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 954 LoadImage Errata  | April 3, 2013         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 953 Need text         | April 3, 2013         |
|                       | definitions for       |                       |
|                       | Device Path Media     |                       |
|                       | Type Subtype 6/7      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 952Clarification of   | April 3, 2013         |
|                       | requirements to       |                       |
|                       | update timestamp      |                       |
|                       | associated with       |                       |
|                       | authenticated         |                       |
|                       | variable              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 950                   | April 3, 2013         |
|                       | IndeterminateBehavior |                       |
|                       | for attribute         |                       |
|                       | modifications         |                       |
|                       | mayCause security     |                       |
|                       | issues                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 949 PCI               | April 3, 2013         |
|                       | IO.GetBarAttributes   |                       |
|                       | needs adjustment - -  |                       |
|                       | Address Space         |                       |
|                       | Granularity field     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 944 Errata - Replace  | April 3, 2013         |
|                       | RFC reference         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 943 Errata - Proposed | April 3, 2013         |
|                       | updates to required   |                       |
|                       | interfaces inChapter  |                       |
|                       | 2.6                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 942 ExportConfig()    | April 3, 2013         |
|                       | description does not  |                       |
|                       | make sense            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 941 Add OEM           | April 3, 2013         |
|                       | StatusCode ranges to  |                       |
|                       | EFI StatusCode Ranges |                       |
|                       | Table                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 938                   | April 3, 2013         |
|                       | InstallMultip         |                       |
|                       | leProtocolInterface() |                       |
|                       | is missing StatusCode |                       |
|                       | Returned values       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 935ClarifyChaining    | April 3, 2013         |
|                       | requirements with     |                       |
|                       | regards to the        |                       |
|                       | Platform Key          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 934 Missing Figures   | April 3, 2013         |
|                       | and typos             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 930Clarify usage of   | April 3, 2013         |
|                       | EFI Variable          |                       |
|                       | Varstores in HII      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 928Best Matching      | April 3, 2013         |
|                       | Language algorithm    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 926 UEFI Image        | April 3, 2013         |
|                       | Veri                  |                       |
|                       | ficationClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 924 New ErrorCode to  | April 3, 2013         |
|                       | handle reporting of   |                       |
|                       | IPV4 duplicate        |                       |
|                       | address detection     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 1021 ATA_PASS_THRU on | April 3, 2013         |
|                       | ATAPI device handle.  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 1020Clarify HII       | April 3, 2013         |
|                       | variable store        |                       |
|                       | definitions.          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 1019 Alignment        | April 3, 2013         |
|                       | Requ                  |                       |
|                       | irementsClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 1018 HII Font Errata  | April 3, 2013         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 1013 HII Errata       | April 3, 2013         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 1012 Touchup to text  | April 3, 2013         |
|                       | of GPT                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 1011 Typo regarding   | April 3, 2013         |
|                       | Debug Port in UEFI    |                       |
|                       | Spec                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 1003 Missing “(“ in   | April 3, 2013         |
|                       | section 11.7          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1D                | 1000Clarification to  | April 3, 2013         |
|                       | the IFR_REF4 opcode   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 921 Length of IPv6    | June 13, 2012         |
|                       | Device Path is        |                       |
|                       | incorrect             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 917 UNDI drive does   | June 13, 2012         |
|                       | not need toBe         |                       |
|                       | initialized as        |                       |
|                       | runtime driver        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 915 For x64,Change    | June 13, 2012         |
|                       | Floating Point        |                       |
|                       | DefaultConfiguration  |                       |
|                       | to Double-Extended    |                       |
|                       | Precision             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 914 Error Descriptor  | June 13, 2012         |
|                       | Reset                 |                       |
|                       | FlagClarification     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 913 Enum definition   | June 13, 2012         |
|                       | does not match what   |                       |
|                       | ourCurrentCompilers   |                       |
|                       | implement.            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 912 UEFI 2.3.1 Type   | June 13, 2012         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 909 Update to         | June 13, 2012         |
|                       | returnCodes for       |                       |
|                       | AllocatePool /        |                       |
|                       | AllocatePages         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 907 iSCSI Device Path | June 13, 2012         |
|                       | error                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 882 Indications       | June 13, 2012         |
|                       | Variable - OS/FW      |                       |
|                       | feature               |                       |
|                       | &Ca                   |                       |
|                       | pabilityCommunication |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 882 Indications       | June 13, 2012         |
|                       | Variable - OS/FW      |                       |
|                       | feature               |                       |
|                       | &Ca                   |                       |
|                       | pabilityCommunication |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 874 Provide a         | June 13, 2012         |
|                       | mechanism for         |                       |
|                       | providing keys in     |                       |
|                       | setup mode            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1C                | 831 PXEBootCSA Type   | June 13, 2012         |
|                       | definitionCleanup     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 896 StartImage        | April 10, 2012        |
|                       | andConnectController  |                       |
|                       | returnCodes           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 893 SMMCommunication  | April 10, 2012        |
|                       | ACPI Table Update     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 891Component Name     | April 10, 2012        |
|                       | Protocol References   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 890                   | April 10, 2012        |
|                       | DriveConfiguration    |                       |
|                       | Protocol Phantom.     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 888 typo in           | April 10, 2012        |
|                       | EFI_USB_HC Protocol   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 887 union is declared | April 10, 2012        |
|                       | twice in same section |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 885 Errata in the GPT | April 10, 2012        |
|                       | Table                 |                       |
|                       | structureComment      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 884 EFI_BOOT_KEY_DATA | April 10, 2012        |
|                       | relies on             |                       |
|                       | implement             |                       |
|                       | ation-definedBehavior |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 881 netboot6 -        | April 10, 2012        |
|                       | multicast versus      |                       |
|                       | unicast               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 880                   | April 10, 2012        |
|                       | netboot               |                       |
|                       | 6Clarification/errata |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 879 Reference to      | April 10, 2012        |
|                       | unsupported           |                       |
|                       | specification in      |                       |
|                       | SCSIChapter (14.1)    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 878 Updated HII       | April 10, 2012        |
|                       | "Selected             |                       |
|                       | Form"Behaviors to     |                       |
|                       | Reflect NewCallback   |                       |
|                       | Results               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 877 TableChecksum     | April 10, 2012        |
|                       | updateBy the          |                       |
|                       | ACPI_TABLE_PROT       |                       |
|                       | OCOL.InstallAcpiTable |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 876 ToClarify         | April 10, 2012        |
|                       | EDID_OVERRIDE         |                       |
|                       | attribute definitions |                       |
|                       | and expected          |                       |
|                       | operations            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 873 Section 9.3.7     | April 10, 2012        |
|                       | incorrectly assumes   |                       |
|                       | that all uses ofBBS   |                       |
|                       | device paths are      |                       |
|                       | non-UEFI              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 872Change to          | April 10, 2012        |
|                       | SIMP                  |                       |
|                       | LE_TEXT_INPUT_EX_PROT |                       |
|                       | OCOL.RegisterKeyNotif |                       |
|                       | y/UnregisterKeyNotify |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 871 Typo in           | April 10, 2012        |
|                       | InstallMulti          |                       |
|                       | pleProtocolInterfaces |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 870Clarify            | April 10, 2012        |
|                       | FrameBufferSize       |                       |
|                       | definition under      |                       |
|                       | EFI_GRAPHICS          |                       |
|                       | _OUTPUT_PROTOCOL_MODE |                       |
|                       | struct                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 869 Reference to FIPS | April 10, 2012        |
|                       | 180 inChapter 27.3 is |                       |
|                       | obsolete and          |                       |
|                       | incorrect             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 867Clarify requirment | April 10, 2012        |
|                       | for use of            |                       |
|                       | EFI_HASH_SER          |                       |
|                       | VICE_BINDING_PROTOCOL |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 866 PK, KEK, db, dbx  | April 10, 2012        |
|                       | r                     |                       |
|                       | elationsClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 865 Modify Protective | April 10, 2012        |
|                       | MBRBootIndicator      |                       |
|                       | definition            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 864 Typo in           | April 10, 2012        |
|                       | Question-Level        |                       |
|                       | Validation section    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 863 Attributes of the | April 10, 2012        |
|                       | Globally Defined      |                       |
|                       | Variables             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 862 User identity     | April 10, 2012        |
|                       | typo                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 861 Globally Defined  | April 10, 2012        |
|                       | Variables Errata      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 858 Superfluous and   | April 10, 2012        |
|                       | incorrect image hash  |                       |
|                       | description           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 857 Absolute pointer  | April 10, 2012        |
|                       | typo                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 855Clarification of   | April 10, 2012        |
|                       | UEFI driver           |                       |
|                       | signing/Code          |                       |
|                       | definitions           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 853 The               | April 10, 2012        |
|                       | EFI                   |                       |
|                       | _HASH_PROTOCOL.Hash() |                       |
|                       | description           |                       |
|                       | needsClarification on |                       |
|                       | padding               |                       |
|                       | responsibilities      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 852 Various           | April 10, 2012        |
|                       | EFI_IFR_REFRESH_ID    |                       |
|                       | errata.               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 851 For               | April 10, 2012        |
|                       | EFI_IFR_REFRESH       |                       |
|                       | opcode,Clarify        |                       |
|                       | RefreshInterval = 0   |                       |
|                       | means no              |                       |
|                       | auto-refresh.         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 850Clarification of   | April 10, 2012        |
|                       | responsibility for    |                       |
|                       | array allocation in   |                       |
|                       | EFI_HASH_PROTOCOL     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 849 IFR               | April 10, 2012        |
|                       | EFI_IFR_MODAL_TAG_OP  |                       |
|                       | is also valid under   |                       |
|                       | EFI_IFR_FORM_MAP_OP   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 848Clarification of   | April 10, 2012        |
|                       | semantics of          |                       |
|                       | SecureBoot variable   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 847 When enrolling a  | April 10, 2012        |
|                       | PK, the platform      |                       |
|                       | shall not require a   |                       |
|                       | reboot to leave       |                       |
|                       | SetupMode             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 845                   | April 10, 2012        |
|                       | EFI_SC                |                       |
|                       | SI_PASS_THRU_PROTOCOL |                       |
|                       | replacement           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 842 Text to explain   | April 10, 2012        |
|                       | how the UEFI revision |                       |
|                       | is referred           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 836 StructureComment  | April 10, 2012        |
|                       | for                   |                       |
|                       | EFI_IFR_TYPE_VALUE    |                       |
|                       | references unknown    |                       |
|                       | value type.           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 828 Network Driver    | April 10, 2012        |
|                       | Options               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 826Comments against   | April 10, 2012        |
|                       | Mantis 790            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 825 DMTF SMCLP errata | April 10, 2012        |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 819 Mantis 715 was    | April 10, 2012        |
|                       | not fully implemented |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 812 Errata -          | April 10, 2012        |
|                       | DUID-UUID usage       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 809 Errata -          | April 10, 2012        |
|                       | Messaging Device      |                       |
|                       | PathClarification     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 808 Errata -Boot File | April 10, 2012        |
|                       | URL                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 807 Give specific TPL | April 10, 2012        |
|                       | rules to Stall()Boot  |                       |
|                       | services              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1B                | 771 SHA1 and MD5      | April 10, 2012        |
|                       | references            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | MinorCorrections in   | September 7, 2011     |
|                       | toes to tickets 772,  |                       |
|                       | 785, 794, 804, also   |                       |
|                       | formattingCorrection  |                       |
|                       | for                   |                       |
|                       | \_WIN_                |                       |
|                       | CERTIFICATE_UEFI_GUID |                       |
|                       | typedef’s parameters  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 820 Driver Health     | August 17, 2011       |
|                       | Needs to have Mantis  |                       |
|                       | 0000169 implemented   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 819 ECR715 was not    | August 17, 2011       |
|                       | fully implemented     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 806 Text update to    | August 17, 2011       |
|                       | Driver Health         |                       |
|                       | Description -Clarify  |                       |
|                       | role of user          |                       |
|                       | interaction           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 805Correct Wrong      | August 17, 2011       |
|                       | Palette Information   |                       |
|                       | in 28.3.7.2.3 example |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 804ClarifyContraints  | August 17, 2011       |
|                       | and alternatives when |                       |
|                       | enrolling PK, KeK, db |                       |
|                       | or dbx keys           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 803 Fix AcpiExp       | August 17, 2011       |
|                       | device node text      |                       |
|                       | description.          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 801ClarifyIFR Opcode  | August 17, 2011       |
|                       | Summary and           |                       |
|                       | Description #4        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 800Clarify IFR Opcode | August 17, 2011       |
|                       | Summary and           |                       |
|                       | Description #3        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 797Clarify IFR Opcode | August 17, 2011       |
|                       | Summary and           |                       |
|                       | Description #2        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 796Clarify IFR Opcode | August 17, 2011       |
|                       | Summary and           |                       |
|                       | Description #1        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 795 Typo in           | August 17, 2011       |
|                       | ReadKeyStrokeEx()     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 794 Incomplete text   | August 17, 2011       |
|                       | describingClearing of |                       |
|                       | Platform Key          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 793 Inconsistent      | August 17, 2011       |
|                       | wording about         |                       |
|                       | RemainingDevicePath   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 790 Add warning to    | August 17, 2011       |
|                       | ReadKeyStrokeEx for   |                       |
|                       | partial key press     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 789Clarify HII opcode | August 17, 2011       |
|                       | definition            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 788 SasEx entry in    | August 17, 2011       |
|                       | Table 86-Device Node  |                       |
|                       | TableContains         |                       |
|                       | optional Reserved     |                       |
|                       | entry that does not   |                       |
|                       | exist in device path  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 786 PCI I/O Dual      | August 17, 2011       |
|                       | AddressCycle          |                       |
|                       | a                     |                       |
|                       | ttributeClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 785 Allowing more     | August 17, 2011       |
|                       | general use of UEFI   |                       |
|                       | 2.3.1 Variable        |                       |
|                       | time-based            |                       |
|                       | authentication        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 780 Errata in         | August 17, 2011       |
|                       | returnCode            |                       |
|                       | descriptions          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 778                   | August 17, 2011       |
|                       | EFI_HII_CONFIG_ACCES  |                       |
|                       | S_PROTOCOL.CallBack() |                       |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 777 Specified         | August 17, 2011       |
|                       | signature sizes       |                       |
|                       | incorrect in Section  |                       |
|                       | 27.6.1                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 776Clarifycomputation | August 17, 2011       |
|                       | of                    |                       |
|                       | EFI_VARI              |                       |
|                       | ABLE_AUTHENTICATION_2 |                       |
|                       | hash value            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 774 Define            | August 17, 2011       |
|                       | EFI_BLOCK_            |                       |
|                       | IO_PROTOCOL_REVISION3 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 773Clarify the value  | August 17, 2011       |
|                       | for opcode            |                       |
|                       | EFI_IFR_REFRESH_ID_OP |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 772 Definition of     | August 17, 2011       |
|                       | EFI_IMAGE_            |                       |
|                       | SECURITY_DATABAE_GUID |                       |
|                       | incorrect             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 770 Remove references | August 17, 2011       |
|                       | to UEFI 2.1 spec      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 767 The ReadBlocks    | August 17, 2011       |
|                       | function forBlockIO   |                       |
|                       | andBlockIO2 need      |                       |
|                       | synchronization       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1A                | 212 (revisit) final   | April 21, 2011        |
|                       | sentence section      |                       |
|                       | 28.2.15 missing final |                       |
|                       | words.                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 765 ECR to limit the  | April 5, 2011         |
|                       | hash and encryption   |                       |
|                       | algorithms used with  |                       |
|                       | PKCSCertificates      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 762 DevicePath in the | April 5, 2011         |
|                       | Image Execution       |                       |
|                       | Information Table.    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 761 Table 195.        | April 5, 2011         |
|                       | Information for Types |                       |
|                       | of Storage            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 760 SuggestedChanges  | April 5, 2011         |
|                       | to 2.3.1 final draft  |                       |
|                       | spec                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 759 UEFI Errata -     | April 5, 2011         |
|                       | wincerts for rest of  |                       |
|                       | hash algorithms       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 755 Errata in Legacy  | April 5, 2011         |
|                       | MBR table and Legacy  |                       |
|                       | MBR GUID              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 754 USB timeout       | April 5, 2011         |
|                       | parameter mismatch.   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 751 Fix USB HC2       | March 11, 2011        |
|                       | erroneous references  |                       |
|                       | to IsSlowDevice       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 750 Fix section       | March 11, 2011        |
|                       | 27.2.5 "related       |                       |
|                       | definitions" re: RSA  |                       |
|                       | public key exponent   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 749 Fix Table 10      | March 11, 2011        |
|                       | (Global Variables)    |                       |
|                       | WithCorrect           |                       |
|                       | Attributes            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 748Clarify Standard   | March 11, 2011        |
|                       | GUID Text             |                       |
|                       | Representation        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 744 ProcessorContext  | March 11, 2011        |
|                       | information structure |                       |
|                       | definition notClear   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 741 Errata:Corrected  | March 11, 2011        |
|                       | text for section      |                       |
|                       | 7.2.1.4 step 7        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 740 Errata:           | April 6, 2011         |
|                       | signatureheadersize   |                       |
|                       | inc                   |                       |
|                       | onsistencyCorrections |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 736 Insert            | April 5, 2011         |
|                       | SMMCommunication ACPI |                       |
|                       | Table and related     |                       |
|                       | data structures to    |                       |
|                       | the UEFI              |                       |
|                       | Specification         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 735Clarification on   | March 11, 2011        |
|                       | Tape Header Format    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 734 SecureBoot        | April 5, 2011         |
|                       | variable              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 733 Errata: 27.6.1    | March 11, 2011        |
|                       | signatureheadersize   |                       |
|                       | definition            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 732 Amendment to      | March 11, 2011        |
|                       | Mantis 711: section   |                       |
|                       | 7.2.1.6               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 729                   | March 11, 2011        |
|                       | Errata:Clarification  |                       |
|                       | of Microsoft          |                       |
|                       | references in         |                       |
|                       | appendix Q            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 728 Netboot 6 errata  | March 11, 2011        |
|                       | - DUID-UUID           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 727 Errata on         | March 11, 2011        |
|                       | returnCode for User   |                       |
|                       | Info Identity policy  |                       |
|                       | record                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 726 Errata/clean-up   | March 11, 2011        |
|                       | of                    |                       |
|                       | EFI_DHCP4_T           |                       |
|                       | RANSMIT_RECEIVE_TOKEN |                       |
|                       | definition            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 724 SetVariable       | March 11, 2011        |
|                       | Update 2              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 723 User              | April 5, 2011         |
|                       | Identification (UID)  |                       |
|                       | Errata - EFI User     |                       |
|                       | Manager Notify &      |                       |
|                       | EnrollClarification   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 722 User              | April 5, 2011         |
|                       | Identification (UID)  |                       |
|                       | Errata -Credential    |                       |
|                       | Provider              |                       |
|                       | EnrollClarification   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 721 User              | March 11, 2011        |
|                       | Identification (UID)  |                       |
|                       | Errata -              |                       |
|                       | SetInfoClarification  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 720 User              | March 11, 2011        |
|                       | Identification (UID)  |                       |
|                       | Errata -Credential    |                       |
|                       | Provider              |                       |
|                       | EnrollClarification   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 716                   | March 11, 2011        |
|                       | EFI_E                 |                       |
|                       | XT_SCSI_PASS_THRU_PRO |                       |
|                       | TOCOL.GetNextTarget() |                       |
|                       | IN OUT parameter      |                       |
|                       | Target input value    |                       |
|                       | shallBe 0xFFs         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 715CPER Record and    | March 11, 2011        |
|                       | section               |                       |
|                       | fieldClarification    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 713 Remove the errata | March 11, 2011        |
|                       | revision from the     |                       |
|                       | EFI_IFR_VERSION       |                       |
|                       | format.               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 711 SetVariable       | March 11, 2011        |
|                       | Update                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 709 NewCallback()     | Feb. 3, 2011          |
|                       | Action Requests       |                       |
|                       | Related To Individual |                       |
|                       | Forms.                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 708 Errata            | April 5, 2011         |
|                       | (non-blockingBLOCK    |                       |
|                       | IO)                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 707 Errata revision   | Feb. 3, 2011          |
|                       | in the                |                       |
|                       | EFI_IFR_VERSION       |                       |
|                       | format                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 705 REPC signature    | Feb. 3, 2011          |
|                       | definition            |                       |
|                       | stillConfusing        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 704 Unload()          | Feb. 3, 2011          |
|                       | definition is wrong   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 702Clarifications on  | Feb. 3, 2011          |
|                       | Variable Storage for  |                       |
|                       | Questions             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 696 Update System     | Feb. 3, 2011          |
|                       | Table with this new   |                       |
|                       | #define for           |                       |
|                       | EFI_                  |                       |
|                       | SYSTEM_TABLE_REVISION |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 695 Add Port          | Feb. 3, 2011          |
|                       | Ownership probing     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 687 Update System     | Jan. 17, 2011         |
|                       | Table with this new   |                       |
|                       | #define for 2.3.1     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 686 HII -Clarify      | Feb. 3, 2011          |
|                       | FormsBrowser          |                       |
|                       | 'standard' user       |                       |
|                       | interfactions.        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 685 HII - New op-code | Feb. 3, 2011          |
|                       | to enable event       |                       |
|                       | initiated refresh     |                       |
|                       | ofBrowserContext data |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 682 [UCST] Modal Form | Feb. 3, 2011          |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 681 Typo: Pg. 56      | Jan. 17, 2011         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 680 Netboot6          | Jan. 17, 2011         |
|                       | handleClarification   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 679 UEFI              | Jan. 17, 2011         |
|                       | Authenticated         |                       |
|                       | Variable & Signature  |                       |
|                       | Database Updates      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 678 Section 27.6.2:   | Jan. 17, 2011         |
|                       | Imagehash reference   |                       |
|                       | needs toBe removed    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 677 Section 27.2.5 &  | Jan. 17, 2011         |
|                       | 27.6.1: Typo in X509  |                       |
|                       | Signature Type        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 674 Section 3.2:      | Jan. 17, 2011         |
|                       | Missing variable type |                       |
|                       | for SetupMode         |                       |
|                       | variable              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 671 Errata: USB       | Jan. 17, 2011         |
|                       | device path example   |                       |
|                       | is incorrect          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 668 LUN               | Feb. 3, 2011          |
|                       | implementations are   |                       |
|                       | notConsistent         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 661 USB 3.0 Updates   | Oct. 29, 2010         |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 645 Non-blocking      | Oct. 29, 2010         |
|                       | interface forBLOCK    |                       |
|                       | oriented devices      |                       |
|                       | (BLOCK_IO_EX          |                       |
|                       | transition            |                       |
|                       | toBLOCK_IO_2)         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 634 FormsBrowser      | Jan. 17, 2011         |
|                       | DefaultBehavior       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 634 FormsBrowser      | Oct. 29, 2010         |
|                       | DefaultBehavior       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 616 Security          | Jan. 17, 2011         |
|                       | ProtocolCommand to    |                       |
|                       | support encrypted HDD |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 616 Security          | Oct. 29, 2010         |
|                       | ProtocolCommand to    |                       |
|                       | support encrypted HDD |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 612 UEFI system       | Oct. 29, 2010         |
|                       | Partition FAT32 data  |                       |
|                       | Region Alignment      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 484 Key Management    | Oct. 28, 2010         |
|                       | Service Protocol      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 484 Key Management    | Oct. 29, 2010         |
|                       | Service (KMS)         |                       |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3.1                 | 478 (REVISIT) Update  | March 11, 2011        |
|                       | to ALTCFG references  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 667Clarification to   | Oct. 28, 2010         |
|                       | the UEFIConfiguration |                       |
|                       | Table definition      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 664 Appendix update   | Oct. 28, 2010         |
|                       | for IPV6 networkBoot  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 663 Update ARM        | Nov. 10, 2010         |
|                       | PlatformBinding to    |                       |
|                       | allow OS loader to    |                       |
|                       | assume unaligned      |                       |
|                       | access support is     |                       |
|                       | enabled               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 662 ARM ABI errata    | Oct. 28, 2010         |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 659Clarify section    | Oct. 28, 2010         |
|                       | length definition in  |                       |
|                       | the error record      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 653 Errata to the     | Oct. 28, 2010         |
|                       | Appendix N (Common    |                       |
|                       | Platform Error        |                       |
|                       | Record)               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 652Clarification to   | Oct. 28, 2010         |
|                       | the TimeZone value    |                       |
|                       | usage                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 651 update to IPSec   | Oct. 28, 2010         |
|                       | for tunnel mode       |                       |
|                       | support               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 650 networking        | Oct. 28, 2010         |
|                       | support errata        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 638 Add facility for  | Oct. 28, 2010         |
|                       | dynamic IFR           |                       |
|                       | dy                    |                       |
|                       | namicCross-references |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3 D                 | 538 IPV6 PXE          | Oct. 28, 2010         |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 640 String            | July 14, 2010         |
|                       | ReferenceCleanup      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 639Callback() does    | July 14, 2010         |
|                       | not describe          |                       |
|                       | FORM_OP               |                       |
|                       | EN/FORM_CLOSEBehavior |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 637Clarification for  | July 14, 2010         |
|                       | Date/Time Question    |                       |
|                       | usage in IFR          |                       |
|                       | expressions.          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 636 Mistaken          | July 14, 2010         |
|                       | Reference to "Date"   |                       |
|                       | inside ofBoolean      |                       |
|                       | question description  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 635 Missing GUID      | July 14, 2010         |
|                       | label forConfig       |                       |
|                       | Access protocol       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 633 Explicitly        | July 14, 2010         |
|                       | Specify ACPI Table    |                       |
|                       | Signature Format      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 632ClarifyBlock IO    | July 14, 2010         |
|                       | ReadBlocks and        |                       |
|                       | WriteBlocks functions |                       |
|                       | handling of media     |                       |
|                       | stateChange events    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 625 Minor typo in     | July 14, 2010         |
|                       | surrogateCharacter    |                       |
|                       | description section   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 622 Identify()        | July 14, 2010         |
|                       | function errata       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 621 Typos in an       | July 14, 2010         |
|                       | EFI_HII_CONFIG_ACCES  |                       |
|                       | S_PROTOCOL.Callback() |                       |
|                       | member                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 620Carification of    | July 14, 2010         |
|                       | need for Path MTU     |                       |
|                       | support for IPV4 and  |                       |
|                       | IPV6                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 613 PAUSE Key         | July 14, 2010         |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 611                   | July 14, 2010         |
|                       | LanguageCorrection    |                       |
|                       | requested for         |                       |
|                       | Insta                 |                       |
|                       | llProtocolInterface() |                       |
|                       | and                   |                       |
|                       | Install               |                       |
|                       | ConfigurationTable(), |                       |
|                       | Ref# 583              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 610 RSA data          | July 14, 2010         |
|                       | s                     |                       |
|                       | tructureClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 609 StartImage        | July 14, 2010         |
|                       | returnCode update     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 583 How do we know an | July 14, 2010         |
|                       | EFI_HANDLE is         |                       |
|                       | Valid/Invalid         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3C                  | 508 Update networking | July 14, 2010         |
|                       | references, incl ipv6 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 608 more media        | Feb. 24, 2010         |
|                       | detectClean-up        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 605Clarify user       | Feb. 24, 2010         |
|                       | identity Find API     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 601 UNDI update as    | Feb. 24, 2010         |
|                       | part of media         |                       |
|                       | detectChanges         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 600 Update            | Feb. 24, 2010         |
|                       | toConfi               |                       |
|                       | gAccess/ConfigRouting |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 598 ARP is only an    | Feb. 24, 2010         |
|                       | IPV4Concept.          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 590 Media             | Feb. 24, 2010         |
|                       | detectClean-up        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 589 Device path       | Feb. 24, 2010         |
|                       | representation of     |                       |
|                       | IPv4/v6 text          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 588 UEFI User         | Feb. 24, 2010         |
|                       | Identity -            |                       |
|                       | ReturnCodes           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 587 UEFI User         | Feb. 24, 2010         |
|                       | Identity -            |                       |
|                       | NamingConsistency     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 586Clarification of   | Feb. 24, 2010         |
|                       | PXE2.1 specification  |                       |
|                       | for IPV4              |                       |
|                       | interoperability      |                       |
|                       | issues                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 585 Errata to         | Feb. 24, 2010         |
|                       | EFI_IFR_SET op-code   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 584                   | Feb. 24, 2010         |
|                       | EFI_PXE_BA            |                       |
|                       | SE_CODE_DHCPV6_PACKET |                       |
|                       | missing for pxeBc     |                       |
|                       | protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 583 How do we know an | Feb. 24, 2010         |
|                       | EFI_HANDLE is         |                       |
|                       | Valid/Invalid         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 580                   | Dec. 15, 2009         |
|                       | ACPI_SUPPORT_P        |                       |
|                       | ROTOCOLClarifications |                       |
|                       | related to FADT and   |                       |
|                       | the DSDT/FACS         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 578 ATA Passthrough   | Dec. 15, 2009         |
|                       | updates / questions   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 577Clarifications on  | Dec. 15, 2009         |
|                       | the user identity     |                       |
|                       | protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 576Clarifications in  | Dec. 15, 2009         |
|                       | the Routing Protocol  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 575 Machine           | Feb. 24, 2010         |
|                       | hand-off/MP state     |                       |
|                       | modification          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 574 Add an "OPTIONAL" | Dec. 15, 2009         |
|                       | tag to a parameter in |                       |
|                       | NewPackageList        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 573                   | Feb. 24, 2010         |
|                       | E                     |                       |
|                       | FI_DESCRIPTION_STRING |                       |
|                       | and                   |                       |
|                       | E                     |                       |
|                       | FI_DESCRIPTION_BUNDLE |                       |
|                       | adjustments           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 572 EFI_IFR_SECURITY  | Dec. 15, 2009         |
|                       | shouldBe              |                       |
|                       | EFI_IFR_SECURITY_OP   |                       |
|                       | in Table 194          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 568 ATA_STATUS_BLOCK  | Dec. 15, 2009         |
|                       | name errata           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 567 Various           | Feb. 24, 2010         |
|                       | miscellaneous         |                       |
|                       | typos/updates         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 566 Minor update to   | Dec. 15, 2009         |
|                       | HII->NewString        |                       |
|                       | function description  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 560Correct erroneous  | Dec. 15, 2009         |
|                       | example in            |                       |
|                       | ExtractConfig()       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 559 Extraneous        | Dec. 15, 2009         |
|                       | “default” tag in      |                       |
|                       | EFI_IFR_SECUITY       |                       |
|                       | grammar               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 558Clarify VLANConfig | Dec. 15, 2009         |
|                       | publication           |                       |
|                       | requirements          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 557Corrected Image    | Dec. 15, 2009         |
|                       | Execution Information |                       |
|                       | omission & ambiguity  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 556 additional IPSec  | Dec. 15, 2009         |
|                       | errata/issues         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 549Binary             | Dec. 15, 2009         |
|                       | prefixChange          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 547Clean-Up In HII    | Dec. 15, 2009         |
|                       | Sections              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 546 typo in GOP       | Dec. 15, 2009         |
|                       | definiton             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 545 Action parameter  | Dec. 15, 2009         |
|                       | of the                |                       |
|                       | EFI_HII_CONFIG_ACCES  |                       |
|                       | S_PROTOCOL.CallBack() |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 542 Device Path       | Dec. 15, 2009         |
|                       | DescriptionChanges    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 540 Register name     | Dec. 15, 2009         |
|                       | usage                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 539CHAP node fix for  | Dec. 15, 2009         |
|                       | iSCSI                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 537 Add missing ACPI  | Dec. 15, 2009         |
|                       | ADR Device Path       |                       |
|                       | Representation        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 536 IPSec errata      | Dec. 15, 2009         |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 534 Size of Partition | Dec. 15, 2009         |
|                       | Entry restriction     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 533 GPT               | Dec. 15, 2009         |
|                       | editorialCleanup      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 532                   | Dec. 15, 2009         |
|                       | “LegacyBIOSBootable”  |                       |
|                       | GPT attribute         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 531Clarify HII        | Dec. 15, 2009         |
|                       | Variable Storage      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 519 AddConsole table  | Dec. 15, 2009         |
|                       | (chapt 11) for        |                       |
|                       | EFI_SIMPLE_TE         |                       |
|                       | XST_INPUT_EX_PROTOCOL |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 518 Typos in the      | Feb. 24, 2010         |
|                       | UEFI2.3 specification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 515 Authenticated     | Feb. 24, 2010         |
|                       | V                     |                       |
|                       | ariablesClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 514 HIIConfiguration  | Feb. 24, 2010         |
|                       | String                |                       |
|                       | SyntaxClarification   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 507Clarify ACPI       | Dec. 15, 2009         |
|                       | Protocol’s position   |                       |
|                       | onChecksums           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 479 TPM guideline     | Dec. 15, 2009         |
|                       | added to section      |                       |
|                       | 2.6.2                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 476 Text adjustment   | Dec. 15, 2009         |
|                       | toConfigAccess        |                       |
|                       | &ConfigRouting        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 460 Section 2.6       | Dec. 15, 2009         |
|                       | languageChange        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 454 Dynamic support   | Dec. 15, 2009         |
|                       | of media dectection - |                       |
|                       | network stack         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 431 UEFI 2.3 Feb      | Feb. 24, 2010         |
|                       | Draft: Section 30.4   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 301 Errata to the     | Dec. 15, 2009         |
|                       | Authentication        |                       |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3B                  | 215 previously added  | Dec. 15, 2009         |
|                       | to Device Driver      |                       |
|                       | (wrong), nowBusDriver |                       |
|                       | (correct)             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3A                  | 522Bugs in            | Sept 15, 2009         |
|                       | EFI_CERT_B            |                       |
|                       | LOCK_RSA_2048_SHA256, |                       |
|                       | ISCSI device          |                       |
|                       | path,CHAP device path |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3A                  | 518 typos             | Sept 15, 2009         |
+-----------------------+-----------------------+-----------------------+
| 2.3A                  | 517 IP stack related  | Sept 15, 2009         |
|                       | protocol update       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3A                  | 516 User Identity     | Sept 15, 2009         |
|                       | ProtocolBugs          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3A                  | 513 add support for   | Sept 15, 2009         |
|                       | gateways in ipv4 &    |                       |
|                       | ipv6 device path      |                       |
|                       | nodes                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3A                  | 506 TCP6/MTFTP6       | Sept 15, 2009         |
|                       | StatusCode Definition |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3A                  | 505 TCP4/MTFTP4       | Sept 15, 2009         |
|                       | statusCodes           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3A                  | 490Correction         | Sept 15, 2009         |
|                       | 28.2.5.6, Table 185.  |                       |
|                       | Information for Types |                       |
|                       | of Storage            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3A                  | 478 Update to ALTCFG  | Sept 15, 2009         |
|                       | references            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3A                  | 477 Text adjustment   | Sept 15, 2009         |
|                       | toConfi               |                       |
|                       | gAccess/ConfigRouting |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 463 Update            | May 7, 2009           |
|                       | EFI_IP6               |                       |
|                       | _PROTOCOL.Neighbors() |                       |
|                       | API                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 462 ExitBootServices  | May 7, 2009           |
|                       | timers deavtivation   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 461IP4 Mode Data      | May 7, 2009           |
|                       | definition update     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 460Chapter 2.6        | May 7, 2009           |
|                       | language update       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 457Change             | May 7, 2009           |
|                       | KeyData.PackedValue   |                       |
|                       | to 0x40000200, page   |                       |
|                       | 63.                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 456 How to handle     | May 7, 2009           |
|                       | PXEBoot w/o NII       |                       |
|                       | Section 21.3          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 454 Dynamic support   | May 7, 2009           |
|                       | of media detection -  |                       |
|                       | network stack         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 453 Errata to support | May 7, 2009           |
|                       | dynamic media         |                       |
|                       | detection - UNDI      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 452 Support to        | May 7, 2009           |
|                       | dynamically detect    |                       |
|                       | media errata - SNP    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 450 Missing opcode    | May 7, 2009           |
|                       | headers and           |                       |
|                       | formatting, section   |                       |
|                       | 28.3.8.3.x.           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 449 Add missing       | May 7, 2009           |
|                       | EFI_IFR_GET,          |                       |
|                       | EFI_IFR_SET and       |                       |
|                       | EFI_IFR_MAP to the    |                       |
|                       | syntax.Section        |                       |
|                       | 28.2.5.7.             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 448 Section 28.2.5.4  | May 7, 2009           |
|                       | Questions, Syntax,    |                       |
|                       | Update                |                       |
|                       | question-option-tag;  |                       |
|                       | Add EFI_IFR_READ and  |                       |
|                       | EFI_IFR_WRITE in the  |                       |
|                       | question syntax.      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 447Section            | May 7, 2009           |
|                       | 28.2.5.11.2 Moving    |                       |
|                       | Forms, Update line    |                       |
|                       | that starts with      |                       |
|                       | EFI_IFR_FORM to:      |                       |
|                       | EFI_IFR_FORM or       |                       |
|                       | EFI_IFR_FORM_MAP (and |                       |
|                       | all references in     |                       |
|                       | EFI_IFR_REF)          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 446 Section 28.2.5.2  | May 7, 2009           |
|                       | Forms, Syntax,Change  |                       |
|                       | 3rd line to:          |                       |
|                       |                       |                       |
|                       | form := EFI_IFR_FORM  |                       |
|                       | form-tag-list \|      |                       |
|                       |                       |                       |
|                       | EFI_IFR_FORM_MAP      |                       |
|                       | form-tag-list         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 445 Table 194:        | May 7, 2009           |
|                       | EFI_IFR_FORM_MAP_OP,  |                       |
|                       | 2ndColumn shouldBe    |                       |
|                       | 0x5d (not 05xd)       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 444 Form Set Syntax:  | May 7, 2009           |
|                       | Section 28.2.5.1.1,   |                       |
|                       | section shouldBe      |                       |
|                       | subheading, not       |                       |
|                       | heading level 5;      |                       |
|                       | Section 28.2.5.1,     |                       |
|                       | Syntax, line 3, text  |                       |
|                       | after := is not       |                       |
|                       | aligned with other    |                       |
|                       | text on line 2, 4     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 443 Section           | May 7, 2009           |
|                       | 28.3.8.3.38,          |                       |
|                       | EFI_IFR_MAP,          |                       |
|                       | Prototype, line 4,    |                       |
|                       | outdent 2 spaces.     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 442 Section           | May 7, 2009           |
|                       | 28.3.8.3.64,          |                       |
|                       | EFI_IFR_SET,          |                       |
|                       | Prototype, lines 3-8, |                       |
|                       | indentBy 2 spaces     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 440Change the defined | May 7, 2009           |
|                       | type of EFI_STATUs    |                       |
|                       | from INTN to UINTN    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 439 Incorrect         | Feb 25, 2009          |
|                       | definitions of        |                       |
|                       | UEFI_CONFIG_LANG and  |                       |
|                       | UEFI_CONFIG_LANG_2 in |                       |
|                       | UEFI 2.3 Feb18 draft  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 438 UEFI 2.3 Feb 13   | Feb 18, 2009          |
|                       | Draft:Chapter 28      |                       |
|                       | Formatting Issues     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 437 Errata to 2.3     | Feb 18, 2009          |
|                       | draft material from   |                       |
|                       | UEFI Spec             |                       |
|                       | 2_3_Draft_Jan29       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 436 UEFI 2.3 split    | Feb. 12, 2009         |
|                       | Figure 88 into 3      |                       |
|                       | figures               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 435 Partition         | Feb. 12, 2009         |
|                       | S                     |                       |
|                       | ignatureClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 434 UEFI 2.3 Feb      | Feb. 12, 2009         |
|                       | Draft: 28.3.8.3.58    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 432 UEFI 2.3 Feb      | Feb. 12, 2009         |
|                       | Draft: Appendix M.    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 431 UEFI 2.3 Feb      | Feb. 12, 2009         |
|                       | Draft: Section 30.4   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 418Change Appendix O  | Feb 18, 2009          |
|                       | from "UEFI ACPI       |                       |
|                       | Table" to "UEFI ACPI  |                       |
|                       | Data                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 413Correct the        | Feb 18, 2009          |
|                       | definition of         |                       |
|                       | UEFI_CONFIG_LANG      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 410 UNDIBuffer usage  | Feb 18, 2009          |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 408                   | Feb. 12, 2009         |
|                       | ARMBindingCorrections |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 406 Missing EFI       | Feb. 12, 2009         |
|                       | System Table Revision |                       |
|                       | In UEFI 2.3 Draft     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 395 New               | Feb. 12, 2009         |
|                       | "Non-removable        |                       |
|                       | MediaBootBehavior"    |                       |
|                       | section               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 394 Omission in       | Feb. 12, 2009         |
|                       | EFI_USB2_HC_PROTOCOL  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 388 Add HIICallback   | Feb. 12, 2009         |
|                       | types (FORM_OPEN,     |                       |
|                       | FORM_CLOSE) when a    |                       |
|                       | form is opened        |                       |
|                       | orClosed.             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 376 Add ARM           | Jan. 12, 2009         |
|                       | processorBinding to   |                       |
|                       | UEFI                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.3                   | 326 Add Firmware      | Feb. 12, 2009         |
|                       | Management Protocol   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 429                   | Feb. 12, 2009         |
|                       | EFI_HASH_SER          |                       |
|                       | VICE_BINDING_PROTOCOL |                       |
|                       | GUID define misses    |                       |
|                       | \_GUID                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 404 RemoveConstraint  | Feb. 12, 2009         |
|                       | form                  |                       |
|                       | EFI_TIME.YearComment  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 400 FreePool()        | Feb. 12, 2009         |
|                       | description error     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 393 UEFI 2.1/2.2Boot  | Feb. 12, 2009         |
|                       | Manager               |                       |
|                       | BehaviorClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 392 MBR errata in     | Feb. 12, 2009         |
|                       | UEFI 2.2              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 391 Polarity of       | Feb. 12, 2009         |
|                       | INCONSISTENT_IF and   |                       |
|                       | NO_SUBMIT_IF IFR      |                       |
|                       | opcodes wrong         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 390 UEFI 2.2          | Feb. 12, 2009         |
|                       | Miscellaneous         |                       |
|                       | HII-related errata    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 389 UEFI 2.2          | Feb. 12, 2009         |
|                       | HII-Related           |                       |
|                       | Formatting Issues     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 387 UEFI 2.1/UEFI     | Feb. 12, 2009         |
|                       | 2.2A (ch. 12)         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 384 Fix HII package   | Feb. 12, 2009         |
|                       | description omission. |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 379 UEFI 2.1/UEFI 2.2 | Feb. 12, 2009         |
|                       | HII-Related Errata    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 378 UEFI 2.1 & UEFI   | Feb. 12, 2009         |
|                       | 2.2                   |                       |
|                       | HIIC                  |                       |
|                       | allbackClarifications |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 377 MissingBLTBuffer  | Feb. 12, 2009         |
|                       | figure.               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 375 Extra periods     | Feb. 12, 2009         |
|                       | errata in UEFI 2.2    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 374 UEFI 2.1 & UEFI   | Feb. 12, 2009         |
|                       | 2.2A (10.7-10.10)     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 373 UEFI 2.2,Chs. 9.5 | Feb. 12, 2009         |
|                       | & 9.6.2 & 9.6.3       |                       |
|                       | (Device Path) Errata  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 372 UEFI 2.2 remove   | Feb. 12, 2009         |
|                       | "Draft for Review”    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 371 UEFI 2.1 & UEFI   | Feb. 12, 2009         |
|                       | 2.2 Typos (ch. 10)    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 370 EFI_SYSTEM_TABLE  | Feb. 12, 2009         |
|                       | Errata (UEFI 2.1/UEFI |                       |
|                       | 2.2)                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 368                   | Feb. 12, 2009         |
|                       | EFI_FONT_             |                       |
|                       | DISPLAY_INFO.FontInfo |                       |
|                       | description incorrect |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 366 UEFI 2.x:         | Feb. 12, 2009         |
|                       | Erroneous references  |                       |
|                       | to                    |                       |
|                       | EFI                   |                       |
|                       | _BOOT_SERVICES_TABLE, |                       |
|                       | EFI_R                 |                       |
|                       | UNTIME_SERVICES_TABLE |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 364 UEFI 2.2 Typos &  | Feb. 12, 2009         |
|                       | Formatting Issues     |                       |
|                       | (ch. 9)               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 362 UEFI 2.2 Typos    | Feb. 12, 2009         |
|                       | (Next)                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 361 UEFI 2.2 Typos &  | Feb. 12, 2009         |
|                       | Formatting Issues     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 359 TPL Table         | Feb. 12, 2009         |
+-----------------------+-----------------------+-----------------------+
| 2.2A                  | 358 Missing signature | Feb. 12, 2009         |
|                       | for UEFI 2.2.         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 398 Update to M348 to | Jan. 11, 2009         |
|                       | fix small typo        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 397 PCICopyMem()      | Jan. 11, 2009         |
|                       | misspelling           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 394 Omission in       | Jan. 11, 2009         |
|                       | EFI_USB2_HC_PROTOCOL  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 357Clarify            | Jan. 11, 2009         |
|                       | EFI_I                 |                       |
|                       | FR_DISABLE_IFBehavior |                       |
|                       | with regard to        |                       |
|                       | dynamic values        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 351 Fix an unaligned  | Jan. 11, 2009         |
|                       | field in a device     |                       |
|                       | path                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 350                   | Jan. 11, 2009         |
|                       | EF                    |                       |
|                       | I_HII_STRING_PROTOCOL |                       |
|                       | Typos                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 348                   | Jan. 11, 2009         |
|                       | EFI_IFR_RESET_BUTTON  |                       |
|                       | is incorrectly listed |                       |
|                       | as a question         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 347 Replace first     | Sept. 25, 2008        |
|                       | paragraph of the      |                       |
|                       | “Description” section |                       |
|                       | for the               |                       |
|                       | ExitBootServices()    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 346 Nest, Sections    | Sept. 25, 2008        |
|                       | 10.11 & 10.12 Under   |                       |
|                       | 10.10                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 344Correct missing    | Sept. 25, 2008        |
|                       | statusCodes returned  |                       |
|                       | section for Form() in |                       |
|                       | EFI_USER              |                       |
|                       | _CREDENTIAL_PROTOCOL. |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 343Correct missing    | Sept. 25, 2008        |
|                       | parameter for User()  |                       |
|                       | function in           |                       |
|                       | EFI_USE               |                       |
|                       | R_CREDENTIAL_PROTOCOL |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 340 UEFI 2.2          | Sept. 25, 2008        |
|                       | Editorial /           |                       |
|                       | Formatting Issues     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 339 Update missing    | Sept. 25, 2008        |
|                       | TPL restrictions      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 337 Replace the       | Sept. 25, 2008        |
|                       | EFI_CRYPT_HANDLE      |                       |
|                       | reference (in the     |                       |
|                       | IPSsec API)with a     |                       |
|                       | self-contained,       |                       |
|                       | independent           |                       |
|                       | definition.           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 335 User              | Sept. 25, 2008        |
|                       | Authentication errata |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 334 Standardized      | Jan. 11, 2009         |
|                       | "Unicode" References  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 333Correct the        | Sept. 25, 2008        |
|                       | incorrect ';' at the  |                       |
|                       | end of EFI_GUID       |                       |
|                       | #defines              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 332Correct SendForm   | Sept. 25, 2008        |
|                       | description Type,     |                       |
|                       | PackageGuid and       |                       |
|                       | FormsetGuid           |                       |
|                       | parameters            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 331 Definition for    | Sept. 25, 2008        |
|                       | EFI_BROWSER_ACTION    |                       |
|                       | and the related       |                       |
|                       | #defines were not     |                       |
|                       | present--Insert.      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 330                   | Sept. 25, 2008        |
|                       | EF                    |                       |
|                       | I_IFR_REF:ChangeCross |                       |
|                       | reference to a        |                       |
|                       | question              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 327Clarify the        | Sept. 25, 2008        |
|                       | support in DHCP4      |                       |
|                       | protocol for "Inform" |                       |
|                       | (DHCPINFORM)          |                       |
|                       | messages.             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 325 MinorCorrection   | July 25, 2008         |
|                       | 28.3.8.3.20           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 324 ATA Pass-Thru ECR | July 25, 2008         |
|                       | Update                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 323 VLAN              | July 25, 2008         |
|                       | modificationBecause   |                       |
|                       | of IPV6               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 322Chapter 2 updates  | July 25, 2008         |
|                       | for IP6 net stack     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 321Enable PCIe 2.0    | July 25, 2008         |
|                       | andBeyond support in  |                       |
|                       | the UEFI error        |                       |
|                       | records               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 320Clarifcation for   | July 25, 2008         |
|                       | WIN_CERTIFICATE types |                       |
|                       | & relationship with   |                       |
|                       | signature database    |                       |
|                       | types                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 319 UEFI IPSec        | July 25, 2008         |
|                       | protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 315 EFI TCP6 Protocol | July 25, 2008         |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 314 EFI MTFTP6        | July 25, 2008         |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 313 EFI               | July 25, 2008         |
|                       | IPv6Configuration     |                       |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 312 EFI IPv6 Protocol | July 25, 2008         |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 311EFI DHCPv6         | July 25, 2008         |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 310 EFI UDPv6         | July 25, 2008         |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 309 IPv6 Address      | July 25, 2008         |
|                       | display               |                       |
|                       | formatClarification   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 306 Some errata to    | July 25, 2008         |
|                       | the animation support |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 304 Errata to         | July 25, 2008         |
|                       | UpdateCapsule()       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 303 Add ability to    | July 25, 2008         |
|                       | have aCapsule that    |                       |
|                       | initiates a reset &   |                       |
|                       | doesn’t return to     |                       |
|                       | theCaller             |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 301 Errata to the     | July 25, 2008         |
|                       | Authentication        |                       |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 300 MTFTP errata      | July 25, 2008         |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 299 PIWG Firmware     | July 25, 2008         |
|                       | File/Firmware Volume  |                       |
|                       | Typo Errata           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 294 LocateDevicePath  | July 25, 2008         |
|                       | with multi-instance   |                       |
|                       | device path           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 291 HII Errata /      | July 25, 2008         |
|                       | Update                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 288 Additional        | July 25, 2008         |
|                       | wording fixes for GPT |                       |
|                       | Entry AttributeBit 1  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 282 Updated           | July 25, 2008         |
|                       | Requirements Section  |                       |
|                       | For ATA Pass Through  |                       |
|                       | (M242)                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 279 Firmware/OS       | July 25, 2008         |
|                       | Trusted Key Exchange  |                       |
|                       | and Image Validation  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 242 UEFI ATA          | July 25, 2008         |
|                       | Pass-Through Protocol |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 237 UEFI User         | July 25, 2008         |
|                       | Identification        |                       |
|                       | Proposal (from USST)  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 215 new Start()       | July 25, 2008         |
|                       | RemainingDevicePath   |                       |
|                       | Syntax                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 212 UEFI HII          | July 25, 2008         |
|                       | Standards Mapping     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 211UEFI Setup         | July 25, 2008         |
|                       | Question / Form       |                       |
|                       | Access Update         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 210 UEFI HII          | July 25, 2008         |
|                       | Animation addition    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 202 EAP Management    | July 25, 2008         |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 201EAP                | July 25, 2008         |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 200 VLAN              | July 25, 2008         |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 199 FTP API           | July 25, 2008         |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 198 GUID Partition    | July 25, 2008         |
|                       | Entry                 |                       |
|                       | At                    |                       |
|                       | tributesClarification |                       |
|                       | and Definition        |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 169 EFI Driver Health | July 25, 2008         |
|                       | Protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.2                   | 157 Floating-Point    | July 25, 2008         |
|                       | ABIChanges For X86,   |                       |
|                       | X64 & Itanium         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | Re-format Revision    | June 5, 2008          |
|                       | History fromBulleted  |                       |
|                       | lists to one row per  |                       |
|                       | Mantis ticket/        |                       |
|                       | EngineeringChange     |                       |
|                       | Request               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 60 iSCSI Device Path  | June 5, 2008          |
|                       | Update                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 59 Add returnCode to  | June 5, 2008          |
|                       | Diagnostics Protocol  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 58 Language update    | June 5, 2008          |
|                       | for EfiReservedMemory |                       |
|                       | type usage            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 57Clarify text for    | June 5, 2008          |
|                       | Extended SCSI Pass    |                       |
|                       | Thru                  |                       |
|                       | Protoc                |                       |
|                       | ol.GetNextTargetLun() |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 56Clarification on    | June 5, 2008          |
|                       | ResetSystem           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 55Clarification on    | June 5, 2008          |
|                       | UpdateCapsule         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 54 ACPI Table         | June 5, 2008          |
|                       | Protocol GUID Update  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 52 New GUID for       | June 5, 2008          |
|                       | Driver Diagnostics    |                       |
|                       | and                   |                       |
|                       | DriverConfiguration   |                       |
|                       | Protocols with new    |                       |
|                       | GUID                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 283 Minor update      | June 5, 2008          |
|                       | toClarify a           |                       |
|                       | typedef/returnCode in |                       |
|                       | HII                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 281 Runtime memory    | June 5, 2008          |
|                       | allocation            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 280 Some minor errata | June 5, 2008          |
|                       | to keyboard related   |                       |
|                       | topics                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 278Change references  | June 5, 2008          |
|                       | to                    |                       |
|                       | EFI_                  |                       |
|                       | SIMPLE_INPUT_PROTOCOL |                       |
|                       | into                  |                       |
|                       | EFI_SIMPL             |                       |
|                       | E_TEXT_INPUT_PROTOCOL |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 266 PKCS11.5          | June 5, 2008          |
|                       | structure does        |                       |
|                       | notCorrectly specify  |                       |
|                       | the portion of        |                       |
|                       | theCited RFC that     |                       |
|                       | pertains to           |                       |
|                       | theCertificate        |                       |
|                       | struct/algorithm      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 249 Latest update to  | June 5, 2008          |
|                       | UCST Errata list      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 248Correction to text | June 5, 2008          |
|                       | inChapter 8.2 of UEFI |                       |
|                       | 2.1B                  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 246 New returnCode    | June 5, 2008          |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 245 Remove extraneous | June 5, 2008          |
|                       | text inChapter 29     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 244 Replace           | June 5, 2008          |
|                       | references to         |                       |
|                       | EFI_FIR               |                       |
|                       | MWARE_VOLUME_INFO_PPI |                       |
|                       | with                  |                       |
|                       | EFI_PEI_FIR           |                       |
|                       | MWARE_VOLUME_INFO_PPI |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 221ImageBlock         | June 5, 2008          |
|                       | Structure name typos  |                       |
|                       | in 27.3.7.2           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 220 Replace           | June 5, 2008          |
|                       | references to RFC     |                       |
|                       | 3066 to RFC 4646      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 219 IA-32 and x64     | June 5, 2008          |
|                       | stack need toBe       |                       |
|                       | 16-byte aligned       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 218 SATA update to    | June 5, 2008          |
|                       | section 9.3.5.6       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 217                   | June 5, 2008          |
|                       | EFI_PLATFOR           |                       |
|                       | M_TO_DRIVER_CONFIGURA |                       |
|                       | TION_PROTOCOL.Query() |                       |
|                       | Update                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 216 UEFI 2.1          | June 5, 2008          |
|                       | textCorrections       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 214 Device_IO + typos | June 5, 2008          |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 213 UEFI HII Errata   | June 5, 2008          |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 209 ESP               | June 5, 2008          |
|                       | number/l              |                       |
|                       | ocationClarifications |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 208 Driver Protocol   | June 5, 2008          |
|                       | Names and GUIDs       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 207 Updated Wording   | June 5, 2008          |
|                       | for the File Path     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 206Clarify return     | June 5, 2008          |
|                       | values for extended   |                       |
|                       | scsi passthru         |                       |
|                       | protocol              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 203 Platform Error    | June 5, 2008          |
|                       | Record - x64 register |                       |
|                       | state errata          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 193 Loaded Image      | June 5, 2008          |
|                       | device paths for EFI  |                       |
|                       | Drivers loaded from   |                       |
|                       | PCI Option ROMs       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1C                  | 189 Graphics Output   | June 5, 2008          |
|                       | ProtocolClarification |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 51 Long               | December 11, 2007     |
|                       | physicalBlocks        |                       |
|                       | updates               |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 205Change LoadImage() | December 11, 2007     |
|                       | parameter name from   |                       |
|                       | FilePath to           |                       |
|                       | DevicePath;           |                       |
|                       | endsConfusion with    |                       |
|                       | EFI_                  |                       |
|                       | LOADED_IMAGE_PROTOCOL |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 197 EFI Loaded Image  | December 11, 2007     |
|                       | Device Path Protocol  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 190 Extensive errata  | December 11, 2007     |
|                       | form UCST including   |                       |
|                       | OPCodesChanges ro     |                       |
|                       | resolveConflicts.     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 187Clarify input      | December 11, 2007     |
|                       | protocols.            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 186Change PCIR struct | December 11, 2007     |
|                       | to match PCI FW Spec  |                       |
|                       | 3.0                   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 185Change EFI term to | December 11, 2007     |
|                       | UEFI forConsistency   |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 184 SNIA/DDF Wording  | December 11, 2007     |
|                       | Update                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 182Clarify            | December 11, 2007     |
|                       | EFI_MTFTP4_TOKEN      |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 181Correct MNP        | December 11, 2007     |
|                       | GUIDCollision         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 177 remove ending     | December 11, 2007     |
|                       | paragraph (editing    |                       |
|                       | text) in section 9.6  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 175 Update to         | December 11, 2007     |
|                       | SendForm API          |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 174 Error record      | December 11, 2007     |
|                       | addition for dma      |                       |
|                       | remapping units       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 173 MinorChanges to   | December 11, 2007     |
|                       | the description of    |                       |
|                       | two of the fields in  |                       |
|                       | theCommon Platform    |                       |
|                       | Error Record, in      |                       |
|                       | Appendix N            |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 172 Typo for          | December 11, 2007     |
|                       | ResetSystem()         |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 170 (Addition of)     | December 11, 2007     |
|                       | Driver Family         |                       |
|                       | Override Protocol     |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 168 Remove            | December 11, 2007     |
|                       | LOAD_OPTION_GRAPHICS  |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 165 Fix               | December 11, 2007     |
|                       | EFI_                  |                       |
|                       | GRAPHICS_OUTPUT_PIXEL |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 164 Update to         | December 11, 2007     |
|                       | USB2_HC_PROTOCOL      |                       |
|                       | Table                 |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 162 UEFI PIWG Device  | December 11, 2007     |
|                       | Path Errata           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 160Clean up           | December 11, 2007     |
|                       | references to PCIR    |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 158 Errata to the     | December 11, 2007     |
|                       | UEFI 2.1Configuration |                       |
|                       | sections              |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 156 SendForm API      | December 11, 2007     |
|                       | Errata                |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1B                  | 159 Adjust some of    | December 11, 2007     |
|                       | the #define names in  |                       |
|                       | the Simple Text Input |                       |
|                       | Ex protocol           |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1A                  | UEFI 2.1              | April 27, 2007        |
|                       | incorporating Errata  |                       |
|                       | through 4-27-07       |                       |
+-----------------------+-----------------------+-----------------------+
| 2.1                   | Second release        | January 23, 2007      |
+-----------------------+-----------------------+-----------------------+
| 2.0                   | First release of      | January 31, 2006      |
|                       | specification.        |                       |
+-----------------------+-----------------------+-----------------------+
