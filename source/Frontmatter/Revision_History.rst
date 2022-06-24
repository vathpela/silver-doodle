.. only:: html
   
   Revision History
   ------------------

.. only:: latex
   
   **Revision History**


**Changes in this release**

.. csv-table::
   :delim: |
   :class: longtable
   :widths: 10 58 32

   **Revision** | **Mantis# - Description** | **Affected Content**
   2.10 | 2205 - Enabling SHA-384/SHA-512 signing scheme for Authenticated Variables | :numref:`using-the-efi-variable-authentication-2-descriptor`
   2.10 | 2207 - EFI_SECURITY_VIOLATION can't be returned by EFI_FIRMWARE_MANAGEMENT_PROTOCOL.GetImage() | :numref:`efi-firmware-management-protocol-getimage`
   2.10 | 2217 - Device Authentication Signature Database | :numref:`globally-defined-variables`, :numref:`signature-database`, :numref:`device-authentication`, :numref:`uefi-device-signature-variable-guid-and-variable-name`
   2.10 | 2229 - Support ISA-specific memory attributes in descriptors | :numref:`memory-types`, :numref:`efi-boot-services-getmemorymap`
   2.10 | 2247 - Support crypto agile | :numref:`cryptographic-algorithm-requirement`, :numref:`using-the-efi-variable-authentication-3-descriptor`, :numref:`using-the-efi-variable-authentication-2-descriptor`, :numref:`eap-protocol`, :numref:`efi-tls-protocols`, :numref:`firmware-os-key-exchange-creating-trust-relationships`, :numref:`authorization-process`, :numref:`pkcs7-verify-protocol`
   2.10 | 2271 - Introduce UEFI Conformance Profiles | :numref:`requirements`, :numref:`efi_conformance_profile_table`
   2.10 | 2278 - AARCH64 binding requirement for an OS calling RT services on platforms with SME | :numref:`aarch64-platforms`, :numref:`detailed-calling-convention-1`
   2.10 | 2291 - Support crypto agile - Address crypto agile compatibility | :numref:`globally-defined-variables`, :numref:`firmware-os-crypto-algorithm-exchange`
   2.10 | 2292 - Forward Control Flow Guard Instruction runtime indicator | :numref:`efi-memory-attributes-table`
   2.10 | 2313 - Add LoongArch architecture support to UEFI specification | :numref:`loongarch-platforms`
   2.10 | 2315 - Add NVM Express over Fabrics messaging device path AND NVMe Trademark updates | :numref:`block-translation-table-btt-background`, :numref:`nvme-over-fabric-namespace-device-path-format`, :numref:`nvme-over-fabric-namespace-device-path`, :numref:`nvme-over-fabric-namespace-device-path-example`, :numref:`device-node-table`, :numref:`efi-nvm-express-pass-thru-protocol-passthru`
   2.10 | 2317 - Add confidential computing extension for UEFI | :numref:`confidential-computing`
   2.10 | 2318 - Update boot requirement for RISC-V platform | :numref:`handoff-state-5`
   2.10 | 2320 - Remove EBBR Conformance profile | :numref:`efi_conformance_profile_table`
   2.10 | 2336 - Feedback on UEFI 2.10 draft | *sections throughout*


**Changes in previous releases**

.. csv-table:: 
   :delim: |
   :class: longtable
   :widths: 10 58 32

   **Revision** | **Mantis # / Description** | **Affected Content**
   2.9A | 2225 - Clarify the specification requirements around processing Boot#### variable | :numref:`required-system-preparation-applications`, :numref:`global-variables`, :numref:`efi-boot-services-createeventex`
   2.9A | 2227 - Clarify NVMe device path EUI-64 byte order | :numref:`nvm-express-namespace-messaging-device-path-node`
   2.9A | 2235 - Clarify EFI_LOAD_OPTION.FilePathList[] device path definition | :numref:`load-options`
   2.9A | 2243 - Removing old references to Wired for Management (WfM) | :numref:`network-booting`, :numref:`driver-model-boot-services`, :numref:`pxe-tag-definitions-for-efi`, :ref:`referenced-specifications`, :ref:`appendix-r-glossary`
   2.9A | 2249 - Cleanup of the SI & Binary Prefixes section | :numref:`si-binary-prefixes`
   2.9A | 2251 - Clarification of DevicePath examples using 0xFF for End of HW DP | :numref:`1394-device-path`, :numref:`ps2-mouse-device-path`, :numref:`pci-root-bridge-device-path-for-a-desktop-system`, :numref:`scsi-device-path-examples`, :ref:`legacy-floppy`
   2.9A | 2252 - Clarify OS dependency on UEFI vs PI interfaces | :numref:`introduction-goals`
   2.9A | 2263 - CXL CPER updates | :numref:`cxl-protocol-error-section`
   2.9A | 2270 - Add "CPER" acronym to Appendix N | :ref:`common-platform-error-record-cper`
   2.9A | 2286 - Section header for *CHAP (using RADIUS) Authentication Node* | :numref:`chap-using-radius-authentication-node`
   2.9A | 2306 - Define Arm CPER Processor Error Types | :ref:`arm-processor-error-information-structure`
   2.9A | 2311 - Define the DevicePath argument from LoadImage as optional | :numref:`efi_boot_services-loadimage`
   2.9A | 2327 - Correcting subtype value for *REST Service Device Path* | :numref:`rest-service-device-path`
   2.9A | 2330 - Principle of Inclusive Terminology statement | :numref:`principle-of-inclusive-terminology`

+----------+-------------------------------------+-------------------+
| Revision | Mantis # - Description              | Release Date      |
+----------+-------------------------------------+-------------------+
| 2.9      | 1866 GetInfo() of Adapter           | March 2021        |
|          | Information Protocol should have a  |                   |
|          | provision for IHV to return no data |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 1982 Clarify the PKCS#7 SignedData  | March 2021        |
|          | structure of                        |                   |
|          | EFI_VARIABLE_AUTHENTICATION         |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 1986 Need a mechanism using which   | March 2021        |
|          | browser to exit out of IHV formset  |                   |
|          | silently without any popup          |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 1989 NVDIMM SPA Location Cookie     | March 2021        |
+----------+-------------------------------------+-------------------+
| 2.9      | 2024 CXL CPER Records               | March 2021        |
+----------+-------------------------------------+-------------------+
| 2.9      | 2042 New Event Group                | March 2021        |
|          | EFI_EVENT_GROUP_AFTER_READY_TO_BOOT |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2043 New Event Group                | March 2021        |
|          | EFI_EV                              |                   |
|          | ENT_GROUP_BEFORE_EXIT_BOOT_SERVICES |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2046 Add support for Key 14 & 56    | March 2021        |
|          | for Japanese keyboard layout        |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2053 Figure/Table Numbers are       | March 2021        |
|          | Duplicated in Appendices            |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2062 Table numbering to restart for | March 2021        |
|          | each chapter                        |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2065 CXL proposal for CDAT table    | March 2021        |
|          | extraction from devices             |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2093 UpdateCapsule                  | March 2021        |
|          | ScatterGatherList cache maintenance |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2129 Add DTB Configuration Table    | March 2021        |
|          | standard GUID                       |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2131 Clarify Console requirements   | March 2021        |
+----------+-------------------------------------+-------------------+
| 2.9      | 2134 Introduce unaccepted memory    | March 2021        |
|          | type                                |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2155 Typo in Arm Processor CPER     | March 2021        |
|          | Error Section                       |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2167 CPER for CXL Component Events  | March 2021        |
+----------+-------------------------------------+-------------------+
| 2.9      | 2185 Declaration for UEFI 2.9       | March 2021        |
|          | specification in the System Table   |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2190 Misc. spec review feedback     | March 2021        |
+----------+-------------------------------------+-------------------+
| 2.9      | 2199 EFI_IMAGE_EXECUTION_INFO_TABLE | March 2021        |
|          | references                          |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2200 Config tables references from  | March 2021        |
|          | section 4.6                         |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2204 Typo in GUID definition for    | March 2021        |
|          | EFI_MANAG                           |                   |
|          | ED_NETWORK_SERVICE_BINDING_PROTOCOL |                   |
+----------+-------------------------------------+-------------------+
| 2.9      | 2212 Incorrect cross reference to   | March 2021        |
|          | User Information Table              |                   |
+----------+-------------------------------------+-------------------+
| 2.8 C    | 2117 -                              | Jan. 2021         |
|          | E                                   |                   |
|          | FI_BROWSER_ACTION_REQUEST_RECONNECT |                   |
|          | - perform the action when user      |                   |
|          | exits out of formset                |                   |
+----------+-------------------------------------+-------------------+
| 2.8 C    | 2139 Update RISC-V UEFI             | Jan. 2021         |
|          | corresponding spec to align with    |                   |
|          | latest RISC-V spec                  |                   |
+----------+-------------------------------------+-------------------+
| 2.8 C    | 2155 Typo in Arm Processor CPER     | Jan. 2021         |
|          | Error Section                       |                   |
+----------+-------------------------------------+-------------------+
| 2.8 C    | 2158                                | Jan. 2021         |
|          | EFI_DRIVE                           |                   |
|          | R_HEALTH_PROTOCOL.GetHealthStatus() |                   |
|          | - Driver not managing any           |                   |
|          | controller                          |                   |
+----------+-------------------------------------+-------------------+
| 2.8 C    | 2172 Revise                         | Jan. 2021         |
|          | EFI_REDFISH_DICOVER_PROTOCOL        |                   |
|          | definitions to match the            |                   |
|          | implementation.                     |                   |
+----------+-------------------------------------+-------------------+
| 2.8 C    | 2173 Question on EFI_CAPSULE_HEADER | Jan. 2021         |
|          | Flags definition                    |                   |
+----------+-------------------------------------+-------------------+
| 2.8 C    | 2184                                | Jan. 2021         |
|          | FI_BOOT_MANAGER_POLICY_PROTOCOL     |                   |
|          | typos                               |                   |
+----------+-------------------------------------+-------------------+
| 2.8 C    | 2190 EFI_SUCCESS misspelled in five | Jan. 2021         |
|          | places                              |                   |
+----------+-------------------------------------+-------------------+
|          |                                     |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 1926 update: corrected              | May 2020          |
|          | EFI_SYSTEM_TABLE entries from 2_8   |                   |
|          | to 2_80                             |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 1935 update: removed a space from   | May 2020          |
|          | several references to the           |                   |
|          | EFI_JSON_CAPSULE_ID_GUID            |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 2073 Modify definition of "DPA" for | May 2020          |
|          | use with CXL based devices          |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 2074 Memory Range typo              | May 2020          |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 2080 Typo in N.2.2 Section          | May 2020          |
|          | Descriptor Table 56                 |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 2083 Typo in guid definition of     | May 2020          |
|          | CCIX PER Log Error Section          |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 2088 Clarifications on caller-freed | May 2020          |
|          | buffers                             |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 2091 Inconsistency in description   | May 2020          |
|          | of                                  |                   |
|          | EFI_FIRMW                           |                   |
|          | ARE_MANAGEMENT_CAPSULE_IMAGE_HEADER |                   |
|          | structure                           |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 2092 Typo in definition of PEI      | May 2020          |
|          | Notification type in Table 269.     |                   |
|          | Error record header                 |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 2095 PCI I/O attribute typos in     | May 2020          |
|          | section 14.4 "EFI PCI I/O Protocol" |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | UEFI Runtime Service Table          | May 2020          |
|          | correction                          |                   |
+----------+-------------------------------------+-------------------+
| 2.8 B    | 2096 Typo in definition of          | May 2020          |
|          | EFI_JSON_CONFIG_DATA_ITEM           |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 1970 Security Command Protocol      | February 2020     |
|          | change for OPAL RAID devices        |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 1998 Update RISC-V related spec     | February 2020     |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2000 JSON Capsule clarification     | February 2020     |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2002 Memory allocations between     | February 2020     |
|          | ExitBootServices calls              |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2009 DMTF references in UEFI spec   | February 2020     |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2013 Correct                        | February 2020     |
|          | EFI                                 |                   |
|          | _BOOT_SERVICES.DisconnectController |                   |
|          | contradicting info in Description   |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2018                                | February 2020     |
|          | EFI_EDID_OVERRIDE_PROTOCOL_GET_EDID |                   |
|          | should take an EFI_HANDLE as        |                   |
|          | ChildHandle                         |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2020                                | February 2020     |
|          | EF                                  |                   |
|          | I_LOADED_IMAGE_PROTOCOL.LoadOptions |                   |
|          | does not mention it is related to   |                   |
|          | Load Options.                       |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2025 Capsule Depex Length           | February 2020     |
|          | Declaration                         |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2026 FMP Capsule Image Header       | February 2020     |
|          | extension                           |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2029 Add missing GUIDs in Appendix  | February 2020     |
|          | N                                   |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2030 Fix spec index to show the     | February 2020     |
|          | Appendix chapters                   |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2034 Depex added description        | February 2020     |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2035 Fix OUT parameters marked as   | February 2020     |
|          | IN OUT                              |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2036 SetVariable errata: clarify    | February 2020     |
|          | that in-place variable update is    |                   |
|          | supported                           |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2038 Configuration Tables Errata    | February 2020     |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2041                                | February 2020     |
|          | EFI_EVENT_GROUP_EXIT_BOOT_SERVICES  |                   |
|          | Errata                              |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2050 Incomplete list of             | February 2020     |
|          | EFI_SERVICE_BINDING_PROTOCOL        |                   |
|          | protocols                           |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2049 RuntimeServicesSupported EFI   | February 2020     |
|          | variable should be a config table   |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2051 Typo in Table - CPER IA32/X64  | February 2020     |
|          | Bus Check Structure                 |                   |
+----------+-------------------------------------+-------------------+
| 2.8 A    | 2053 Figure/Table Numbers are       | February 2020     |
|          | Duplicated in Appendices            |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1832 Extend SERIAL_IO with          | March 2019        |
|          | DeviceTypeGuid                      |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1834 UEFI REST EX Protocol          | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.8      | 1853 Adding support for a REST      | March 2019        |
|          | style formset                       |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1858 New Device Path for bootable   | March 2019        |
|          | NVDIMM namespaces                   |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1861 New EFI_MEMORY_RANGE_CAPSULE   | March 2019        |
|          | Descriptor                          |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1866 GetInfo() of Adapter           | March 2019        |
|          | Information Protocol should have a  |                   |
|          | provision for IHV to return no data |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1872 Peripheral-attached Memory     | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.8      | 1876 Remove the EBC support         | March 2019        |
|          | requirement                         |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1879 Clarification of REST (EX)     | March 2019        |
|          | protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1908 Update of uncommitted data in  | March 2019        |
|          | the FOROM_OPEN callback             |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1919 Memory Cryptography Attribute  | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.8      | 1920 Redfish Discover Protocol      | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.8      | 1921 HTTPS hostname validation      | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.8      | 1924 Update to                      | March 2019        |
|          | EF                                  |                   |
|          | I_REST_EX_PROTOCOL.AsyncSendReceive |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1925 Clarify requirement of REST    | March 2019        |
|          | related protocols                   |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1926 New UEFI Spec Revision --> 2.8 | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.8      | 1935 UEFI JSON Capsule Support      | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.8      | 1936 ResetSystem - support          | March 2019        |
|          | ResetData for all status scenarios. |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1937 Behavior of default values     | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.8      | 1941 New EFI REST JSON Structure    | March 2019        |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1942 Adding dependency expression   | March 2019        |
|          | capability into FMP type capsules   |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1947 Keyword strings of             | March 2019        |
|          | Configuration Keyword Handler       |                   |
|          | Protocol Enhancements               |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1953 Add document version#          | March 2019        |
|          | conventions                         |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1954 set (\*Attributes) when        | March 2019        |
|          | GetVariable() returns               |                   |
|          | EFI_BUFFER_TOO_SMALL and Attributes |                   |
|          | is non-NULL                         |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1956 Platform to honor              | March 2019        |
|          | ActionRequest for Action changing   |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1961 Add EFI_UNSUPPORTED to         | March 2019        |
|          | EFI_RUNTIME_SERVICES calls          |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1966 Add new capsule processing     | March 2019        |
|          | error codes                         |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1974 Add new CCIX PER Log Error     | March 2019        |
|          | Section to appendix                 |                   |
+----------+-------------------------------------+-------------------+
| 2.8      | 1996 Firmware Processing of the     | March 2019        |
|          | Capsule Identified by               |                   |
|          | EFI_JSON_CAPSULE_ID_GUID            |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1773 Clarify The EFI System Table   | March 2019        |
|          | entry for capsule image             |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1801 ExtractConfig() format may     | March 2019        |
|          | change when called multiple times   |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1835 Misleading / unclear statement | March 2019        |
|          | about EFI-bootability of UDF media  |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1838 RGB/BGR Contradiction in 2.7   | March 2019        |
|          | GOP                                 |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1841 BluetoothLE ECR - support      | March 2019        |
|          | autoreconnect                       |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1842 BluetoothLE ECR - Add missing  | March 2019        |
|          | ConnectionCompleteCallback          |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1843 HTTP Example Code Update       | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1844 Replace obsoleted RFC number   | March 2019        |
|          | with new number for TCP             |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1845 Clarification on AIP types     | March 2019        |
|          | "Network boot" and "SAN MAC         |                   |
|          | Address"                            |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1846 EFI_LOAD_FILE2 requirement     | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1865 Adding clarification in        | March 2019        |
|          | EFI_NOT_READY for ReadKeyStrokeEx() |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1869 Clarify FMP buffer too small   | March 2019        |
|          | behavior                            |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1874 Add RFC3021 to reference in    | March 2019        |
|          | uefi.org                            |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1875 Clarify platform specific      | March 2019        |
|          | elements in chapter 2.6.2           |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1878 Errata - Make DHCP server      | March 2019        |
|          | optional for HTTP boot              |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1880 Arm binding EL2 register state | March 2019        |
|          | clarification                       |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1890 EfiMemoryMappedIO Usage        | March 2019        |
|          | Clarification                       |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1897 Clarification on mapping of    | March 2019        |
|          | UEFI memory attributes to ARM       |                   |
|          | memory types and paging attributes  |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1899 Errata: Clarify                | March 2019        |
|          | EFI_INVALID_PARAMETER for           |                   |
|          | FMP->GetImageInfo()                 |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1901 GPT Protective MBR description | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1902 CapsuleImageSize Clarification | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1903 Root Directory File Name       | March 2019        |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1906 ACPI Table Pointer             | March 2019        |
|          | Installation                        |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1908 Update of uncommitted data in  | March 2019        |
|          | the FOROM_OPEN callback             |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1923 Syntax error in EFI iSCSI      | March 2019        |
|          | Initiator Name Protocol             |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1957 Request to add status code     | March 2019        |
|          | EFI_DEVICE_ERROR for ExtractConfig  |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1964 Print disclaimer for all       | March 2019        |
|          | future UEFI specs                   |                   |
+----------+-------------------------------------+-------------------+
| 2.7B     | 1987 incorrect VLAN_CONFIG_SET      | March 2019        |
|          | function definition                 |                   |
+----------+-------------------------------------+-------------------+
| 2.7A     | 1830 Label Protocol -               | August 2017       |
|          | EFI_NVDIMM_LABEL_FLAGS_LOCAL        |                   |
|          | definition needs to be updated      |                   |
+----------+-------------------------------------+-------------------+
| 2.7A     | 1829 Label Protocol Section -       | August 2017       |
|          | Missing define for                  |                   |
|          | EFI_NVDIMM_LABEL_FLAGS_UPDATING     |                   |
+----------+-------------------------------------+-------------------+
| 2.7A     | 1823 Modifications to the examples  | August 2017       |
|          | of the PCI Option ROM image         |                   |
|          | combinations                        |                   |
+----------+-------------------------------------+-------------------+
| 2.7A     | 1822 UEFI 2.7 Organization chapter  | August 2017       |
|          | duplicated                          |                   |
+----------+-------------------------------------+-------------------+
| 2.7A     | 1821 Modify the requirement to      | August 2017       |
|          | enable PCI Bus Mastering            |                   |
+----------+-------------------------------------+-------------------+
| 2.7A     | 1817 NVDIMM Label Protocol -        | August 2017       |
|          | SetCookie SerialNumber needs to be  |                   |
|          | UINT32 NOT UINT64                   |                   |
+----------+-------------------------------------+-------------------+
| 2.7A     | 1816 Clarification of Using         | August 2017       |
|          | HttpConfigData in HTTP protocol     |                   |
+----------+-------------------------------------+-------------------+
| 2.7A     | 1815 OpenProtocol() /               | August 2017       |
|          | EFI_ALREADY_STARTED should output   |                   |
|          | existent Interface                  |                   |
+----------+-------------------------------------+-------------------+
| 2.7A     | 1808 Clarification of using option  | August 2017       |
|          | 43 in PXE v2.1                      |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1779 Adjusting UEFI version to UEFI | April 2017        |
|          | 2.7                                 |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1771BluetoothLE minor fix           | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1762 UEFI UFS DEVICECONFIG Protocol | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1751 Update DNS Device Path         | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1750 Add new data type to EFI       | April 2017        |
|          | Supplicant Protocol                 |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1745 NVDIMM Label Protocol          | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1744 NVDIMMBlock Translation Table  | April 2017        |
|          | (BTT) Protocol {NewChapter}         |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1730 HII Popup Protocol             | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1726 Host and I/O defense           | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1720 Have Partition driver publish  | April 2017        |
|          | addition information for MBR/GPT    |                   |
|          | partition types.                    |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1719 Add EFI HTTP Boot Callback     | April 2017        |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1718 Allow SetData to clear         | April 2017        |
|          | configuration in                    |                   |
|          | Ip4Config2/Ip6Config Protocol       |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1716 Add BluetoothLE ECR            | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1711 Firmware Error Record Update   | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1707 Clarification of Private       | April 2017        |
|          | Authenticated Variables             |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1701 Add wildcard support to        | April 2017        |
|          | RegisterKeyNotify                   |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1690 Reset Notification Protocol    | April 2017        |
|          | Update                              |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1689 Secure Boot with Externally    | April 2017        |
|          | Managed Configuration               |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1685 Key Management Services (KMS)  | April 2017        |
|          | Protocol Enhancement                |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1672 UEFI Variable Enhancements     | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1654 New AIP Information block for  | April 2017        |
|          | wireless NIC                        |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1652 Add DNS device path node       | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1647 UEFI binding for RISC-V        | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.7      | 1641 Simplify SecureBoot Revocation | April 2017        |
|          | and Usage of VerifySignature        |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1641 Simplify Secure Boot           | April 2017        |
|          | Revocation and Usage of             |                   |
|          | VerifySignature                     |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1627 Support ASCII RegEx Patterns   | April 2017        |
|          | in EFI_REGULAR_EXPRESSION_PROTOCOL  |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1627 EFI regular expression syntax  | April 2017        |
|          | type definitions                    |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1623 New EFI_HTTP_STATUS_CODE enum  | April 2017        |
|          | for 308 Permanent Redirect          |                   |
+----------+-------------------------------------+-------------------+
| 2.7      | 1623 New EFI_HTTP_STATUS_CODE enum  | April 2017        |
|          | for 308 Permanent Redirect          |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1772 Clarify EFI_NOT_READY in Media | April 2017        |
|          | State of AIP                        |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1767 Incorrect structure definition | April 2017        |
|          | for EFI_IFR_RESET_BUTTON_OP         |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1742 Clairfy PK enrolling in user   | April 2017        |
|          | mode                                |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1741 The memory map                 | April 2017        |
|          | returnedByBS->GetMemoryMap()        |                   |
|          | mayContain impossible values.       |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1739 typos -Broken references link. | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1729Cleanup of ACPI 2.0 references  | April 2017        |
|          | in UEFI spec                        |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1708 Typos in Imge Decode and Image | April 2017        |
|          | Ex Protocols                        |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1700 Align ACPI descriptor          | April 2017        |
|          | definitions in PCI I/O and PCI      |                   |
|          | RootBridge I/O                      |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1698 Update to Mantis 1613 -        | April 2017        |
|          | GetNextVariable                     |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1691 Remove/Deprecate SMM           | April 2017        |
|          | Communication ACPI Table            |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1682 HII Protocol StatusCodes       | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1678 Simplify the ACPI Table GUID   | April 2017        |
|          | declarations                        |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1675 section 30.5.1 typo            | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1668 Duplicate GUID issue -         | April 2017        |
|          | mustChange the Image Decoder        |                   |
|          | Protocol GUID                       |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1655 HTTP errata inConfigure()      | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1653 Incorrect errorCode value in   | April 2017        |
|          | MTFTP6                              |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1634 Update to the                  | April 2017        |
|          | EFI_SIMPLE_TEXT_INPUT_PROTOCOL TPL  |                   |
|          | restriction                         |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1629 Errata in GetVariable          | April 2017        |
|          | description                         |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1625 Clarification of HTTPBoot wire | April 2017        |
|          | protocol "HTTPClient" VendorClass   |                   |
|          | Option                              |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1624 Fix spelling typo in           | April 2017        |
|          | EFI_HTTP_STATUS_CODE                |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1613 GetNextVariableName Errata     | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1612 ResetSystem Errata             | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1609 UEFI Errata - Address Security | April 2017        |
|          | problems in the Pkcs7Verify         |                   |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1608 Enhance EFI_IFR_NUMERIC (Step) | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1586 Errors in appendix N for ARM   | April 2017        |
|          | ProcessorContext Information        |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1584 WIFI errata                    | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1580 Correct some typos             | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1559 Clarify return value for NULL  | April 2017        |
|          | pointer in LocateProtocol() API     |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1557 secureBoot and auth variable   | April 2017        |
|          | errata                              |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1556 HTTPv6Boot DHCP Options Errata | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1555 USB Function port protocol     | April 2017        |
|          | errata                              |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1554 fix to ecr 1539                | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1553 os recoveryBoot option errata  | April 2017        |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1551 EFIBluetoothConfiguration      | April 2017        |
|          | Protocol Errata                     |                   |
+----------+-------------------------------------+-------------------+
| 2.6B     | 1550 Replace FTP4 dataCallback      | April 2017        |
|          | pointer-to-function-pointer with    |                   |
|          | regular function pointer            |                   |
+----------+-------------------------------------+-------------------+
| 2.6A     | SameContent as version 2.6,But with | December 2016     |
|          | the Adobe "accessibility" feature   |                   |
|          | activated so text-to-speech will    |                   |
|          | work.                               |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1548ClarifyBoot procedure when file | January, 2016     |
|          | name is absent2.                    |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1547Clarify requirements for        | January, 2016     |
|          | setting the PK variable.            |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1544 DNS lookup API spelling        | January, 2016     |
+----------+-------------------------------------+-------------------+
| 2.6      | 1543 ip4/6Config policy errata/2.6  | January, 2016     |
|          | update                              |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1542 UEFI 2.6 supplicant errata     | January, 2016     |
+----------+-------------------------------------+-------------------+
| 2.6      | 1539 New EFI_HTTP_ERROR StatusCode  | December, 2015    |
+----------+-------------------------------------+-------------------+
| 2.6      | 1538 UEFI TLS errata                | December, 2015    |
+----------+-------------------------------------+-------------------+
| 2.6      | 1536 UEFI 2.6 Errata : IMAGE EX     | December, 2015    |
|          | Protocol and EFI HII Image Decoder  |                   |
|          | protocol Errata                     |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1534 EditorialComments against 2.6  | December, 2015    |
|          | Final Draft                         |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1533Bugs in the HTTP usage example  | December, 2015    |
+----------+-------------------------------------+-------------------+
| 2.6      | 1523Comments against 2.6 Draft      | December, 2015    |
+----------+-------------------------------------+-------------------+
| 2.6      | 1522 AArch64Bindings AlignmentBit   | December, 2015    |
|          | errata                              |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1521Comment against UEFI.next draft | December, 2015    |
|          | - M1479                             |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1519 Version for the next UEFI spec | December, 2015    |
|          | is...                               |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1518Comments against 2.6 Draft      | December, 2015    |
+----------+-------------------------------------+-------------------+
| 2.6      | 1516 EditorialComments against 2.6  | December, 2015    |
|          | Draft                               |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1509                                | December, 2015    |
|          | EFI_PLATFO                          |                   |
|          | RM_TO_DRIVER_CONFIGURATION_PROTOCOL |                   |
|          | Response to unsupported             |                   |
|          | ParameterTypeGuid                   |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1508 Lack of flexibility and        | December, 2015    |
|          | realism in exception levelChoice    |                   |
|          | whenCalling runtime services        |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1507 Insufficient qualification of  | December, 2015    |
|          | page attributes for AArch64         |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1502 PCI IO Define how to use the   | November, 2015    |
|          | Address Translation Offset for      |                   |
|          | systems that are not mapped 1:1     |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1501 Define the usage of the        | November, 2015    |
|          | "Address Space Granularity" field   |                   |
|          | is defined in the PCI Root IO       |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1496Bad table reference in 13.2     | November, 2015    |
|          | EFI_PCI_ROOT                        |                   |
|          | _BRIDGE_IO_PROTOCOL.Configuration() |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1494 Errata against UEFI 2.5        | November, 2015    |
|          | Properties Table                    |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1493 Updates to the                 | November, 2015    |
|          | SD_MMC_PASS_THRU interface          |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1492 wireless macConnection         | November, 2015    |
|          | protocol II errata                  |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1491 supplicant errata              | November, 2015    |
+----------+-------------------------------------+-------------------+
| 2.6      | 1480 Refine Progress description in | November, 2015    |
|          | EFI_KEYWORD_HANDLER_PROTOCOL        |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1479 UEFI Properties                | November, 2015    |
|          | TableClarification                  |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1471 SD/eMMC PassThru Protocol      | November, 2015    |
|          | update (follow up to mantis 1376)   |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1467 New API -                      | November, 2015    |
|          | EFI\_                               |                   |
|          | WIRELESS_MAC_CONNECTION_II_PROTOCOL |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1466 UEFI Ram disk protocol         | November, 2015    |
+----------+-------------------------------------+-------------------+
| 2.6      | 1452 Minor edits to 0001409         | November, 2015    |
+----------+-------------------------------------+-------------------+
| 2.6      | 1414 Generalisation ofCommunication | November, 2015    |
|          | method in Appendix O                |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1409 EFI HII ImageEX protocol and   | November, 2015    |
|          | EFI HII Image Decoder protocols     |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1408 EFI HII Font EX protocol and   | November, 2015    |
|          | EFI HII Font Glyph Generator        |                   |
|          | protocols                           |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1402 Add                            | November, 2015    |
|          | EFI_BROWSER_ACTION_SUBMITTED        |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1383 Adding an EraseBlocks()        | November, 2015    |
|          | function to a new protocol          |                   |
+----------+-------------------------------------+-------------------+
| 2.6      | 1376 SD/eMMC PassThru Protocol      | November, 2015    |
+----------+-------------------------------------+-------------------+
| 2.6      | 1357 ARMCPER extensions             | November, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1481 new networkConfig2 protocol    | October 2015      |
|          | data structure has a magic number   |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1477 AllowCloseEvent toBeCalled     | October 2015      |
|          | within the Notification Function    |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1476 Update to Indicate             | October 2015      |
|          | thatCloseEvent                      |                   |
|          | UnregistersCorresponding Protocol   |                   |
|          | Notification Registrations          |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1472 ATA Pass Thru Errata           | October 2015      |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1469 UNDI Errata - add more         | October 2015      |
|          | statistics                          |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1468 Errata on UEFI Supplicant      | October 2015      |
|          | protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1451 Memory MapConsistency          | October 2015      |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1441 UEFI2.5A – UNDI                | October 2015      |
|          | ProtocolClarification               |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1426 UEFI 2.5 typo                  | October 2015      |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1424 Incorrect link in Section 22.1 | October 2015      |
|          | FMP GetImageInfo()                  |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1421 Misc HTTP API typos            | October 2015      |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1420                                | October 2015      |
|          | Get                                 |                   |
|          | NextHighMonotonicCountClarification |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1419 Supplicant protocol using same | October 2015      |
|          | GUID as TLS protocol                |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1418 Inconsistent issues in DNS     | October 2015      |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1417 Add HttpMethodMax to           | October 2015      |
|          | EFI_HTTP_METHOD enum                |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1410Clarifications in appendix O    | October 2015      |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1407 Networking errata -            | October 2015      |
|          | EFI_HTTP_STATUS typos               |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1405 Errata in table 271 in         | October 2015      |
|          | Appendix O                          |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1399Clarification for               | October 2015      |
|          | E                                   |                   |
|          | FI_BROWSER_ACTION_REQUEST_RECONNECT |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1398 Errata update to the runtime   | October 2015      |
|          | GetVariable operation documentation |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1388 Missed memory type fixes       | October 2015      |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1381 Remove informativeContent in   | October 2015      |
|          | 12.6.1                              |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1365 7.4 Virtual Memory Services    | October 2015      |
|          | lists Section 2.3.2 through Section |                   |
|          | 2.3.4. incorrectly                  |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1363 Short form URI device path     | October 2015      |
+----------+-------------------------------------+-------------------+
| 2.5A     | 1209 UEFI networking APIChapter 2.6 | October 2015      |
|          | requirements errors                 |                   |
+----------+-------------------------------------+-------------------+
| 2.5A     |                                     | October 2015      |
+----------+-------------------------------------+-------------------+
| 2.5      | 1364 Extend supplicant data type    | April, 2015       |
|          | for EAP                             |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1362 HTTPBoot typos/bugs            | April, 2015       |
+----------+-------------------------------------+-------------------+
| 2.5      | 1360 Vendor Range for UEFI memory   | April, 2015       |
|          | Types                               |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1358 v2.5 amendment and v2.4 errata | April, 2015       |
|          | (missed implementation of Mantis    |                   |
|          | 1089)                               |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1353 SATA Device Path Node Errata   | April, 2015       |
+----------+-------------------------------------+-------------------+
| 2.5      | 1352 Errata for 1263 and 1227       |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1350 Keyword Strings Errata         | April, 2015       |
+----------+-------------------------------------+-------------------+
| 2.5      | 1348 ERRATA - Section 10.12         | April, 2015       |
|          | EFI                                 |                   |
|          | _ADAPTER_INFORMATION_PROTOCOLCustom |                   |
|          | Types                               |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1347Boot Manager Policy Errata      | April, 2015       |
+----------+-------------------------------------+-------------------+
| 2.5      | 1346 Mantis 1288 Errata             | April, 2015       |
+----------+-------------------------------------+-------------------+
| 2.5      | 1345 EFI_USB2_HC_PROTOCOL Errata    | April, 2015       |
+----------+-------------------------------------+-------------------+
| 2.5      | 1342 DNS6 - friendly amendment for  | April, 2015       |
|          | reviewBy USWG                       |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1341 DNS4 - friendly amendment toBe | April, 2015       |
|          | reviewedBy USWG                     |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1339 Errata in section 7.2.3.2      | April, 2015       |
|          | Hardware Error Record Variables     |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1309 Disallow                       | April, 2015       |
|          | EFI_VARIABLE_AUTHENTICATION from    |                   |
|          | SecureBoot Policy Variables         |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1308 Fix typo's found in the        | February, 2015    |
|          | final/published UEFI 2.4 ErrataB    |                   |
|          | spec                                |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1304 Add                            | February, 2015    |
|          | IMA                                 |                   |
|          | GE_UPDATABLE_VALID_WITH_VENDOR_CODE |                   |
|          | to FMPCheck image                   |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1303 Update the UEFI version to     | February, 2015    |
|          | reflect new revision                |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1288 The Macro definitionConflict   | February, 2015    |
|          | in                                  |                   |
|          | EFI_SIMPLE\_                        |                   |
|          | TEXT_OUTPUT_PROTOCOL.SetAttribute() |                   |
|          | in UEFI 2.4B                        |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1287 Errata: EFI Driver Supported   | February, 2015    |
|          | EFI Version not matching the spec   |                   |
|          | revision                            |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1269Configuration Routing Protocol  | February, 2015    |
|          | andConfiguration String Updates     |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1268 RAM Disk UEFI Device Path Node | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1266 UEFI.Next Feature - IP_CONFIG2 | February, 2015    |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1263Customized Deployment of        | February, 2015    |
|          | SecureBoot                          |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1257Correct the typedef definitions | February, 2015    |
|          | for                                 |                   |
|          | EFI_BOOT_SERVI                      |                   |
|          | CES/EFI_RUNTIME_SERVICES--Reiterate |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1255 UFS Device Path Node Length    | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1254 SD Device Path                 | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1251                                | February, 2015    |
|          | EFI_REGULAR_EXPRESSION_PROTOCOL and |                   |
|          | EFI_IFR_MATCH2 HII op-code          |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1244 sections of the spec           | February, 2015    |
|          | mis-arranged                        |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1234 UEFI.Next feature - SmartCard  | February, 2015    |
|          | edge protocol                       |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1227 UEFI.Next feature - Platform   | February, 2015    |
|          | recovery                            |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1224 UEFI.Next - Adding support for | February, 2015    |
|          | No executable data areas            |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1223 UEFI.Next networking features  | February, 2015    |
|          | -Chapter 2.6 requirements           |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1222 UEFI.Next feature -BMC/Service | February, 2015    |
|          | Processor Device Path               |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1221 UEFI.Next feature - REST       | February, 2015    |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1220 UEFI.Next feature -Bluetooth   | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1219 UEFI.Next Feature - UEFI TLS   | February, 2015    |
|          | API                                 |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1218 UEFI.Next feature - EAP2       | February, 2015    |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1217 UEFI.Next feature - WIFI       | February, 2015    |
|          | support                             |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1216 UEFI.next feature - DNS        | February, 2015    |
|          | version 6                           |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1215 UEFI.Next feature - DNS        | February, 2015    |
|          | version 4                           |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1214 UEFI.Next feature - HTTPBoot   | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1213 UEFI.Next feature - HTTP       | February, 2015    |
|          | helper API                          |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1212 UEFI.Next feature - HTTP API   | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1204 new UEFI USB Function I/O      | February, 2015    |
|          | Protocol addition to the UEFI spec  |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1201 Exposing Memory Redundancy to  | February, 2015    |
|          | OSPM                                |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1199 Add NVM Express Pass Thru      | February, 2015    |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1191 Add new SMBIOS3_TABLE_GUID in  | February, 2015    |
|          | EFI_CONFIGURATION_TABLE             |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1186 AArch64BindingClarifications   | February, 2015    |
|          | and errata                          |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1183 New Protocol with 2 Function   | February, 2015    |
|          | for PKCS7 Signature Verification    |                   |
|          | Services                            |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1174 errata - Error in              | February, 2015    |
|          | EFI_IFR_PASSWORD logic flowchart    |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1167 Persistent Memory Type support | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1166 hash 2 protocol errata         | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1163 InlineCryptographic Interface  | February, 2015    |
|          | Protocol proposal                   |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1159 Proposal for System Prep       | February, 2015    |
|          | Applications                        |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1158 errata -Boot                   | February, 2015    |
|          | managerClarification                |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1147--REDACT                        | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1121 IPV6 support from UNDI         | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1109 SmartCard Reader               | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.5      | 1103 Longer term NewCPER Memory     | February, 2015    |
|          | Section                             |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1091Clarification of handle to host | February, 2015    |
|          | FMP                                 |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1090 ESRT: EFI System Resource      | February, 2015    |
|          | Table andComponent firmware updates |                   |
+----------+-------------------------------------+-------------------+
| 2.5      | 1071 New EFI_HASH2_PROTOCOL         | February, 2015    |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1308 Fix typo's found in the        | January 2015      |
|          | final/published UEFI 2.4 ErrataB    |                   |
|          | spec                                |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1287 Errata: EFI Driver Supported   | January 2015      |
|          | EFI Version not matching the spec   |                   |
|          | revision                            |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1257Correct the typedef definitions | January 2015      |
|          | for                                 |                   |
|          | EFI\_                               |                   |
|          | _BOOT_SERVICES/EFI_RUNTIME_SERVICES |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1244 sections of the spec           | January 2015      |
|          | misarranged                         |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1211 EFI_LOAD_OPTION Definition     | January 2015      |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1209 Errata - UEFI networking       | January 2015      |
|          | APIChapter 2.6 requirements         |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1205 Errata for Hii Set item        | January 2015      |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1200 Universal Flash Storage (UFS)  | January 2015      |
|          | Device Path                         |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1198                                | January 2015      |
|          | EFI\_                               |                   |
|          | ATA_PASS_THRU_PROTOCOLClarification |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1194 Add                            | January 2015      |
|          | EFI_IFR_FLAG_RECONNECT_REQUIRED     |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1192Cleanup GUID formatting issues  | January 2015      |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1186 AArch64BindingClarifications   | January 2015      |
|          | and errata                          |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1185 errata - tcp api               | January 2015      |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1184 errata - snp modeClarification | January 2015      |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1182 Errata - UEFI URI Device path  | January 2015      |
|          | issue                               |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1174 errata - Error in              | January 2015      |
|          | EFI_IFR_PASSWORD logic flowchart    |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1173 EFI_IFR_NUMERIC Errata         | July 11, 2014     |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1172 EfiACPIMemoryNVS definition    | July 11, 2014     |
|          | missing S4                          |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1170 Errata pxeBc apiClarifiation   | July 11, 2014     |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1169 Errata - volatile networking   | July 11, 2014     |
|          | variableCleanup                     |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1168 MTFTP Errata                   | July 11, 2014     |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1165 Option rom layout errata       | July 11, 2014     |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1162 Typo in                        | July 11, 2014     |
|          | ReinstallProtocolInterface() EFI    |                   |
|          | 1.10 Extension section              |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1150 Missing LineBreakCharacter     | July 11, 2014     |
|          | (HII Errata)                        |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1147                                | July 11, 2014     |
|          | EFI_USB2_H                          |                   |
|          | C_PROTOCOL.AsyncInterruptTransfer() |                   |
|          | Errata                              |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1141 UEFI errata - ia32/x64 vector  | July 11, 2014     |
|          | register management                 |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1140UEFI Errata - image execution   | July 11, 2014     |
|          | info table                          |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1139 UEFI Errata on the storage     | July 11, 2014     |
|          | securityCommand protocol            |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1066 Errata--reference to missing   | July 11, 2014     |
|          | table (90) removed                  |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1043 Ability to refresh the entire  | July 11, 2014     |
|          | form [newContent]                   |                   |
+----------+-------------------------------------+-------------------+
| 2.4C     | 1042 AddBrowser Action Request      | July 11, 2014     |
|          | "reconnect"                         |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1146 Typos andBroken links          | April 17, 2014    |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1137 Typographic errors in the 2.4  | April 16, 2014    |
|          | ErrataB draft                       |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1128 URI device path node           | April 4, 2014     |
|          | redux--supersedes (defunct) 1119    |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1127 USB Errata - unnecessary       | March 27, 2014    |
|          | restriction on UEFI interrupt       |                   |
|          | transfer types                      |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1124 Adding text description for    | March 27, 2014    |
|          | NVMe device node                    |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1122Correct misleading language in  | March 27, 2014    |
|          | the UEFI 2.4a specification about   |                   |
|          | the                                 |                   |
|          | EFI_ADAPTER_INFORMATION_PROTOCOL.E  |                   |
|          | FI_ADAPTER_INFO_GET_SUPPORTED_TYPES |                   |
|          | function                            |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1120 Make time stamp                | March 27, 2014    |
|          | handlingConsistent around all of    |                   |
|          | the networking API’s                |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1118 Network Performance            | March 27, 2014    |
|          | EnhancementsConcerning Volatile     |                   |
|          | Variables                           |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1115Clarification on the usage of   | March 27, 2014    |
|          | XMM/FPU instructions from within a  |                   |
|          | UEFI Runtime Service on an x64      |                   |
|          | processor                           |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1111 Errors in                      | March 27, 2014    |
|          | DisconnectController() returnCode   |                   |
|          | descriptions                        |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1101 Errata –                       | March 27, 2014    |
|          | ReinstallProtocolInterface          |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1092Clarification to PCI Option ROM | March 27, 2014    |
|          | Driver Loading Description          |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1085 Error--added in missing text   | April 17, 2014    |
|          | approved for 2.4A                   |                   |
+----------+-------------------------------------+-------------------+
| 2.4B     | 1014 HIIConfig Access Protocol      | April 3, 2014     |
|          | Errata                              |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1089 Short-termCPER Memory Section  | Nov. 14, 2013     |
|          | errata                              |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1088 Add revision #define to        | Nov. 6, 2013      |
|          | EFI_FILE_PROTOCOL                   |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1085 Issues with Interactive        | Nov.14, 2013      |
|          | password                            |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1082 Mistake in 2.3.5.1 / 2.3.6.2   | Nov. 6, 2013      |
|          | Handoff State                       |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1081 Update Install Table protocol  | Nov. 6, 2013      |
|          | to deal with duplicate tables       |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1079 UEFI 2.4: Remove repetitive    | Nov. 6, 2013      |
|          | "the" (typo)                        |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1078 Adjust some text for handling  | Nov. 6, 2013      |
|          | EFI_BROWSER_ACTION_CHANGING         |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1077 Fix wording in                 | Nov. 6, 2013      |
|          | EVT_SIGNAL_EXIT_BOOT_SERVICES       |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1076 typo in UEFI v2.3.1d and v2.4  | Nov. 6, 2013      |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1075Clarifications to Table 88.     | Nov. 6, 2013      |
|          | Device Node Table (Device Node to   |                   |
|          | TextConversion)                     |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1074 AddClarifications on DMA       | Nov. 6, 2013      |
|          | requirements for PCI_IO             |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1073 Add requirement for            | Nov. 6, 2013      |
|          | EFI_USB_IO_PROTOCOL                 |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1066 Errata - ISCSI IPV6 Root       | Nov. 6, 2013      |
|          | PathClarification                   |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1064 AIP Errata                     | Nov. 6, 2013      |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1063Correction to GPT expression    | Nov. 6, 2013      |
|          | for SizeofPartitionEntry            |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1062 EFI_CERT_X509_GUID does not    | Nov. 6, 2013      |
|          | specify theCertificate encoding     |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1061 UEFI 2.4 section 2.6.2 and     | Nov. 6, 2013      |
|          | 2.6.3 don't use protocol            |                   |
|          | hyperlinksConsistently              |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1060 SlightClarification to FMP     | Nov. 6, 2013      |
|          | Authentication Requirments          |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1059Clarification of a return       | Nov. 6, 2013      |
|          | statusCode of HASH protocol         |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1058Correct mistake in the system   | Nov. 6, 2013      |
|          | table revision                      |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1056 text modification to           | Nov. 6, 2013      |
|          | definition of                       |                   |
|          | EF                                  |                   |
|          | I_FIRMWARE_IMAGE_DESCRIPTOR_VERSION |                   |
|          | 2                                   |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1055 Disk IO 2 errata               | Nov. 6, 2013      |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1054 Deprecate 6 Hash Algorithms    | Nov. 6, 2013      |
|          | with inconsistent usage             |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1053 Reduce Name space ofCapsule    | Nov. 6, 2013      |
|          | Result variable to increase         |                   |
|          | performance                         |                   |
+----------+-------------------------------------+-------------------+
| 2.4 A    | 1035 PCI Option ROM Errata          | Nov. 6, 2013      |
|          |                                     |                   |
|          | (five figures)                      |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 997 Driver Health Protocol          | April 25, 2013    |
|          | errorCodes                          |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 993 (original ticket--supersededBy  |                   |
|          | 1026)                               |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 992 Adapter Information Protocol    | April 25, 2013    |
|          | (AIP)                               |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 991 Greater than 256 NICs support   | April 25, 2013    |
|          | on UNDI                             |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 968 HII Forms op-code for           | April 25, 2013    |
|          | displaying a warning message        |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 966 Spec typos                      | April 25, 2013    |
+----------+-------------------------------------+-------------------+
| 2.4      | 964 Disk IO 2 Protocol to support   | April 25, 2013    |
|          | Async IO                            |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 963 Add new device path node NVM    | April 25, 2013    |
|          | Express devices                     |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 956 Require network drivers to      | April 25, 2013    |
|          | return EFI_NO_MEDIA                 |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 946 ForbidCreation of non-spec      | April 25, 2013    |
|          | variables in EFI_GLOBAL_VARIABLE    |                   |
|          | namespace                           |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 920 Add a variable for indicating   | April 25, 2013    |
|          | out ofBand key modification         |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 905 Need more granularity in        | April 25, 2013    |
|          | EFI_RESET_TYPE to support platform  |                   |
|          | specific resets                     |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1052 UEFI 2.4 Draft April 25th      | May 16, 2013      |
|          | -Corrections to ARM sections        |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1050 2.4 Draft April 25 has missing | May 16, 2013      |
|          | text for ECR 1009                   |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1049 2.4 Draft April 25 has missing | May 16, 2013      |
|          | text for ECR 1008                   |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1048Comment against UEFI 2.4 - NVMe | May 16, 2013      |
|          | related                             |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1047Comment on Feb 25th draft - fix | May 16, 2013      |
|          | alignment issue                     |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1045 PCI OpROM Device ListChanges   | June 28, 2013     |
|          | to section 14.2                     |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1044Corrections to Mantis 1015,     | May 16, 2013      |
|          | Interruptible driver diagnostics    |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1037 Add 2.4 to the system table    | May 16, 2013      |
|          | version                             |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1036Comments on April 25 Draft      | May 16, 2013      |
+----------+-------------------------------------+-------------------+
| 2.4      | 1033 HiiConfigAccess->ExtractConfig | May 16, 2013      |
|          | StatusCodes Errata                  |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1032                                | May 16, 2013      |
|          | HiiConfigRouting->ExtractConfig     |                   |
|          | StatusCodes Errata                  |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1031 NVMe subtypeConflict errata    | April 25, 2013    |
+----------+-------------------------------------+-------------------+
| 2.4      | 1029 Method for delivery ofCapsule  | April 25, 2013    |
|          | on disk; Method for                 |                   |
|          | reportingCapsule processing status  |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1026 (supersedes 993) Update to the | April 25, 2013    |
|          | AArch64 proposedBindingChange       |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1024Clarification to the NVMe       | April 25, 2013    |
|          | Device Path text descriptions       |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1023 Definition ofCapsule format to | April 25, 2013    |
|          | deliver update image to firmware    |                   |
|          | management protocol                 |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1022 adapter information protocol   | April 25, 2013    |
|          | for NIC iSCSI and                   |                   |
|          | FCoEBootCapabilities                |                   |
|          | andCurrentBooot Mode.               |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1017 AIP Instance - FCOE SAN MAC    | April 25, 2013    |
|          | Address                             |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1016 AIP Instance - Image Update    | April 25, 2013    |
+----------+-------------------------------------+-------------------+
| 2.4      | 1015 Interruptible driver           | April 25, 2013    |
|          | diagnostics                         |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1009 Enable hashes ofCertificates   | April 25, 2013    |
|          | toBe used for revocation, and       |                   |
|          | timestamp support                   |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1008 New Random Number Generator /  | April 25, 2013    |
|          | Entropy Protocol                    |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1007Create a new Security           | April 25, 2013    |
|          | Technologies section to             |                   |
|          | avoidBlurring with SecureBoot       |                   |
+----------+-------------------------------------+-------------------+
| 2.4      | 1002 Timestamp Protocol             | April 25, 2013    |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 996 UEFI 2.0 version number still   | April 3, 2013     |
|          | in the 2.3.1C spec                  |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 995CSA linkChange                   | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 994 Spec typos                      | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 990 EFI_ATA_PASS_THRU need          | April 3, 2013     |
|          | oneClarification if it supports     |                   |
|          | ATAPI device                        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 989Clarify hot-remove               | April 3, 2013     |
|          | responsibility of aBus Driver       |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 988                                 | April 3, 2013     |
|          | EFI_BLOCK_IO2_PROTOCOLBlocksChild   |                   |
|          | from stopping while doing           |                   |
|          | non-blocking I/O                    |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 987 EFI_BLOCK_IO2_PROTOCOL has      | April 3, 2013     |
|          | aCopy pasteBug describing the Token |                   |
|          | Parameter                           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 980 Errata on SNP Media detect      | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 978 Error Retun IndicatesCapsule    | April 3, 2013     |
|          | requiresBoot Services               |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 977 missing statement               | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 976BrowserCallback text update to   | April 3, 2013     |
|          | description                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 975 UNDI errata to add missing      | April 3, 2013     |
|          | memory type definitions             |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 974 UNDI IncorrectCPB function      | April 3, 2013     |
|          | names ECR                           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 973 UNDI Mem_Map()Clarification     | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 972 ISCSI DHCP6Boot                 | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 971 typo                            | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 970 Typo section 28.3.8.3.41        | April 3, 2013     |
|          | EFI_IFR_MODAL_TAG                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 965 File IO Async extenstion        | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 962 Remove 2.3 table revision       | April 3, 2013     |
|          | number                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 960 Typo in netboot6 description    | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 959 InstallAcpiTable() does not say | April 3, 2013     |
|          | what to do when an attempt is made  |                   |
|          | to install a duplicate table        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 955Clearing The Platform Key Errata | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 954 LoadImage Errata                | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 953 Need text definitions for       | April 3, 2013     |
|          | Device Path Media Type Subtype 6/7  |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 952Clarification of requirements to | April 3, 2013     |
|          | update timestamp associated with    |                   |
|          | authenticated variable              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 950 IndeterminateBehavior for       | April 3, 2013     |
|          | attribute modifications mayCause    |                   |
|          | security issues                     |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 949 PCI IO.GetBarAttributes needs   | April 3, 2013     |
|          | adjustment - - Address Space        |                   |
|          | Granularity field                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 944 Errata - Replace RFC reference  | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 943 Errata - Proposed updates to    | April 3, 2013     |
|          | required interfaces inChapter 2.6   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 942 ExportConfig() description does | April 3, 2013     |
|          | not make sense                      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 941 Add OEM StatusCode ranges to    | April 3, 2013     |
|          | EFI StatusCode Ranges Table         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 938                                 | April 3, 2013     |
|          | InstallMultipleProtocolInterface()  |                   |
|          | is missing StatusCode Returned      |                   |
|          | values                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 935ClarifyChaining requirements     | April 3, 2013     |
|          | with regards to the Platform Key    |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 934 Missing Figures and typos       | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 930Clarify usage of EFI Variable    | April 3, 2013     |
|          | Varstores in HII                    |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 928Best Matching Language algorithm | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 926 UEFI Image                      | April 3, 2013     |
|          | VerificationClarification           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 924 New ErrorCode to handle         | April 3, 2013     |
|          | reporting of IPV4 duplicate address |                   |
|          | detection                           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 1021 ATA_PASS_THRU on ATAPI device  | April 3, 2013     |
|          | handle.                             |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 1020Clarify HII variable store      | April 3, 2013     |
|          | definitions.                        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 1019 Alignment                      | April 3, 2013     |
|          | RequirementsClarification           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 1018 HII Font Errata                | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 1013 HII Errata                     | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 1012 Touchup to text of GPT         | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 1011 Typo regarding Debug Port in   | April 3, 2013     |
|          | UEFI Spec                           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 1003 Missing "(" in section 11.7    | April 3, 2013     |
+----------+-------------------------------------+-------------------+
| 2.3.1D   | 1000Clarification to the IFR_REF4   | April 3, 2013     |
|          | opcode                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 921 Length of IPv6 Device Path is   | June 13, 2012     |
|          | incorrect                           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 917 UNDI drive does not need toBe   | June 13, 2012     |
|          | initialized as runtime driver       |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 915 For x64,Change Floating Point   | June 13, 2012     |
|          | DefaultConfiguration to             |                   |
|          | Double-Extended Precision           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 914 Error Descriptor Reset          | June 13, 2012     |
|          | FlagClarification                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 913 Enum definition does not match  | June 13, 2012     |
|          | what ourCurrentCompilers implement. |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 912 UEFI 2.3.1 Type                 | June 13, 2012     |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 909 Update to returnCodes for       | June 13, 2012     |
|          | AllocatePool / AllocatePages        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 907 iSCSI Device Path error         | June 13, 2012     |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 882 Indications Variable - OS/FW    | June 13, 2012     |
|          | feature &CapabilityCommunication    |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 882 Indications Variable - OS/FW    | June 13, 2012     |
|          | feature &CapabilityCommunication    |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 874 Provide a mechanism for         | June 13, 2012     |
|          | providing keys in setup mode        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1C   | 831 PXEBootCSA Type                 | June 13, 2012     |
|          | definitionCleanup                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 896 StartImage andConnectController | April 10, 2012    |
|          | returnCodes                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 893 SMMCommunication ACPI Table     | April 10, 2012    |
|          | Update                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 891Component Name Protocol          | April 10, 2012    |
|          | References                          |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 890 DriveConfiguration Protocol     | April 10, 2012    |
|          | Phantom.                            |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 888 typo in EFI_USB_HC Protocol     | April 10, 2012    |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 887 union is declared twice in same | April 10, 2012    |
|          | section                             |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 885 Errata in the GPT Table         | April 10, 2012    |
|          | structureComment                    |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 884 EFI_BOOT_KEY_DATA relies on     | April 10, 2012    |
|          | implementation-definedBehavior      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 881 netboot6 - multicast versus     | April 10, 2012    |
|          | unicast                             |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 880 netboot6Clarification/errata    | April 10, 2012    |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 879 Reference to unsupported        | April 10, 2012    |
|          | specification in SCSIChapter (14.1) |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 878 Updated HII "Selected           | April 10, 2012    |
|          | Form"Behaviors to Reflect           |                   |
|          | NewCallback Results                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 877 TableChecksum updateBy the      | April 10, 2012    |
|          | A                                   |                   |
|          | CPI_TABLE_PROTOCOL.InstallAcpiTable |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 876 ToClarify EDID_OVERRIDE         | April 10, 2012    |
|          | attribute definitions and expected  |                   |
|          | operations                          |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 873 Section 9.3.7 incorrectly       | April 10, 2012    |
|          | assumes that all uses ofBBS device  |                   |
|          | paths are non-UEFI                  |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 872Change to                        | April 10, 2012    |
|          | SIMPLE_TEXT_INPUT_EX_PROTOCOL.Re    |                   |
|          | gisterKeyNotify/UnregisterKeyNotify |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 871 Typo in                         | April 10, 2012    |
|          | InstallMultipleProtocolInterfaces   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 870Clarify FrameBufferSize          | April 10, 2012    |
|          | definition under                    |                   |
|          | EFI_GRAPHICS_OUTPUT_PROTOCOL_MODE   |                   |
|          | struct                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 869 Reference to FIPS 180 inChapter | April 10, 2012    |
|          | 27.3 is obsolete and incorrect      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 867Clarify requirment for use of    | April 10, 2012    |
|          | EFI_HASH_SERVICE_BINDING_PROTOCOL   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 866 PK, KEK, db, dbx                | April 10, 2012    |
|          | relationsClarification              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 865 Modify Protective               | April 10, 2012    |
|          | MBRBootIndicator definition         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 864 Typo in Question-Level          | April 10, 2012    |
|          | Validation section                  |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 863 Attributes of the Globally      | April 10, 2012    |
|          | Defined Variables                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 862 User identity typo              | April 10, 2012    |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 861 Globally Defined Variables      | April 10, 2012    |
|          | Errata                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 858 Superfluous and incorrect image | April 10, 2012    |
|          | hash description                    |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 857 Absolute pointer typo           | April 10, 2012    |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 855Clarification of UEFI driver     | April 10, 2012    |
|          | signing/Code definitions            |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 853 The EFI_HASH_PROTOCOL.Hash()    | April 10, 2012    |
|          | description needsClarification on   |                   |
|          | padding responsibilities            |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 852 Various EFI_IFR_REFRESH_ID      | April 10, 2012    |
|          | errata.                             |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 851 For EFI_IFR_REFRESH             | April 10, 2012    |
|          | opcode,Clarify RefreshInterval = 0  |                   |
|          | means no auto-refresh.              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 850Clarification of responsibility  | April 10, 2012    |
|          | for array allocation in             |                   |
|          | EFI_HASH_PROTOCOL                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 849 IFR EFI_IFR_MODAL_TAG_OP is     | April 10, 2012    |
|          | also valid under                    |                   |
|          | EFI_IFR_FORM_MAP_OP                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 848Clarification of semantics of    | April 10, 2012    |
|          | SecureBoot variable                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 847 When enrolling a PK, the        | April 10, 2012    |
|          | platform shall not require a reboot |                   |
|          | to leave SetupMode                  |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 845 EFI_SCSI_PASS_THRU_PROTOCOL     | April 10, 2012    |
|          | replacement                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 842 Text to explain how the UEFI    | April 10, 2012    |
|          | revision is referred                |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 836 StructureComment for            | April 10, 2012    |
|          | EFI_IFR_TYPE_VALUE references       |                   |
|          | unknown value type.                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 828 Network Driver Options          | April 10, 2012    |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 826Comments against Mantis 790      | April 10, 2012    |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 825 DMTF SMCLP errata               | April 10, 2012    |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 819 Mantis 715 was not fully        | April 10, 2012    |
|          | implemented                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 812 Errata – DUID-UUID usage        | April 10, 2012    |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 809 Errata – Messaging Device       | April 10, 2012    |
|          | PathClarification                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 808 Errata –Boot File URL           | April 10, 2012    |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 807 Give specific TPL rules to      | April 10, 2012    |
|          | Stall()Boot services                |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1B   | 771 SHA1 and MD5 references         | April 10, 2012    |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | MinorCorrections in toes to tickets | September 7, 2011 |
|          | 772, 785, 794, 804, also            |                   |
|          | formattingCorrection for            |                   |
|          | \_WIN_CERTIFICATE_UEFI_GUID         |                   |
|          | typedef’s parameters                |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 820 Driver Health Needs to have     | August 17, 2011   |
|          | Mantis 0000169 implemented          |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 819 ECR715 was not fully            | August 17, 2011   |
|          | implemented                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 806 Text update to Driver Health    | August 17, 2011   |
|          | Description -Clarify role of user   |                   |
|          | interaction                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 805Correct Wrong Palette            | August 17, 2011   |
|          | Information in 28.3.7.2.3 example   |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 804ClarifyContraints and            | August 17, 2011   |
|          | alternatives when enrolling PK,     |                   |
|          | KeK, db or dbx keys                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 803 Fix AcpiExp device node text    | August 17, 2011   |
|          | description.                        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 801ClarifyIFR Opcode Summary and    | August 17, 2011   |
|          | Description #4                      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 800Clarify IFR Opcode Summary and   | August 17, 2011   |
|          | Description #3                      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 797Clarify IFR Opcode Summary and   | August 17, 2011   |
|          | Description #2                      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 796Clarify IFR Opcode Summary and   | August 17, 2011   |
|          | Description #1                      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 795 Typo in ReadKeyStrokeEx()       | August 17, 2011   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 794 Incomplete text                 | August 17, 2011   |
|          | describingClearing of Platform Key  |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 793 Inconsistent wording about      | August 17, 2011   |
|          | RemainingDevicePath                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 790 Add warning to ReadKeyStrokeEx  | August 17, 2011   |
|          | for partial key press               |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 789Clarify HII opcode definition    | August 17, 2011   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 788 SasEx entry in Table 86-Device  | August 17, 2011   |
|          | Node TableContains optional         |                   |
|          | Reserved entry that does not exist  |                   |
|          | in device path                      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 786 PCI I/O Dual AddressCycle       | August 17, 2011   |
|          | attributeClarification              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 785 Allowing more general use of    | August 17, 2011   |
|          | UEFI 2.3.1 Variable time-based      |                   |
|          | authentication                      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 780 Errata in returnCode            | August 17, 2011   |
|          | descriptions                        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 778                                 | August 17, 2011   |
|          | EFI_HI                              |                   |
|          | I_CONFIG_ACCESS_PROTOCOL.CallBack() |                   |
|          | Errata                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 777 Specified signature sizes       | August 17, 2011   |
|          | incorrect in Section 27.6.1         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 776Clarifycomputation of            | August 17, 2011   |
|          | EFI_VARIABLE_AUTHENTICATION_2 hash  |                   |
|          | value                               |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 774 Define                          | August 17, 2011   |
|          | EFI_BLOCK_IO_PROTOCOL_REVISION3     |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 773Clarify the value for opcode     | August 17, 2011   |
|          | EFI_IFR_REFRESH_ID_OP               |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 772 Definition of                   | August 17, 2011   |
|          | EFI_IMAGE_SECURITY_DATABAE_GUID     |                   |
|          | incorrect                           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 770 Remove references to UEFI 2.1   | August 17, 2011   |
|          | spec                                |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 767 The ReadBlocks function         | August 17, 2011   |
|          | forBlockIO andBlockIO2 need         |                   |
|          | synchronization                     |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1A   | 212 (revisit) final sentence        | April 21, 2011    |
|          | section 28.2.15 missing final       |                   |
|          | words.                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 765 ECR to limit the hash and       | April 5, 2011     |
|          | encryption algorithms used with     |                   |
|          | PKCSCertificates                    |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 762 DevicePath in the Image         | April 5, 2011     |
|          | Execution Information Table.        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 761 Table 195. Information for      | April 5, 2011     |
|          | Types of Storage                    |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 760 SuggestedChanges to 2.3.1 final | April 5, 2011     |
|          | draft spec                          |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 759 UEFI Errata - wincerts for rest | April 5, 2011     |
|          | of hash algorithms                  |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 755 Errata in Legacy MBR table and  | April 5, 2011     |
|          | Legacy MBR GUID                     |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 754 USB timeout parameter mismatch. | April 5, 2011     |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 751 Fix USB HC2 erroneous           | March 11, 2011    |
|          | references to IsSlowDevice          |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 750 Fix section 27.2.5 "related     | March 11, 2011    |
|          | definitions" re: RSA public key     |                   |
|          | exponent                            |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 749 Fix Table 10 (Global Variables) | March 11, 2011    |
|          | WithCorrect Attributes              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 748Clarify Standard GUID Text       | March 11, 2011    |
|          | Representation                      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 744 ProcessorContext information    | March 11, 2011    |
|          | structure definition notClear       |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 741 Errata:Corrected text for       | March 11, 2011    |
|          | section 7.2.1.4 step 7              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 740 Errata: signatureheadersize     | April 6, 2011     |
|          | inconsistencyCorrections            |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 736 Insert SMMCommunication ACPI    | April 5, 2011     |
|          | Table and related data structures   |                   |
|          | to the UEFI Specification           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 735Clarification on Tape Header     | March 11, 2011    |
|          | Format                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 734 SecureBoot variable             | April 5, 2011     |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 733 Errata: 27.6.1                  | March 11, 2011    |
|          | signatureheadersize definition      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 732 Amendment to Mantis 711:        | March 11, 2011    |
|          | section 7.2.1.6                     |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 729 Errata:Clarification of         | March 11, 2011    |
|          | Microsoft references in appendix Q  |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 728 Netboot 6 errata - DUID-UUID    | March 11, 2011    |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 727 Errata on returnCode for User   | March 11, 2011    |
|          | Info Identity policy record         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 726 Errata/clean-up of              | March 11, 2011    |
|          | EFI_DHCP4_TRANSMIT_RECEIVE_TOKEN    |                   |
|          | definition                          |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 724 SetVariable Update 2            | March 11, 2011    |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 723 User Identification (UID)       | April 5, 2011     |
|          | Errata – EFI User Manager Notify &  |                   |
|          | EnrollClarification                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 722 User Identification (UID)       | April 5, 2011     |
|          | Errata –Credential Provider         |                   |
|          | EnrollClarification                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 721 User Identification (UID)       | March 11, 2011    |
|          | Errata – SetInfoClarification       |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 720 User Identification (UID)       | March 11, 2011    |
|          | Errata –Credential Provider         |                   |
|          | EnrollClarification                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 716                                 | March 11, 2011    |
|          | EFI_EXT_SCSI                        |                   |
|          | _PASS_THRU_PROTOCOL.GetNextTarget() |                   |
|          | IN OUT parameter Target input value |                   |
|          | shallBe 0xFFs                       |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 715CPER Record and section          | March 11, 2011    |
|          | fieldClarification                  |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 713 Remove the errata revision from | March 11, 2011    |
|          | the EFI_IFR_VERSION format.         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 711 SetVariable Update              | March 11, 2011    |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 709 NewCallback() Action Requests   | Feb. 3, 2011      |
|          | Related To Individual Forms.        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 708 Errata (non-blockingBLOCK IO)   | April 5, 2011     |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 707 Errata revision in the          | Feb. 3, 2011      |
|          | EFI_IFR_VERSION format              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 705 REPC signature definition       | Feb. 3, 2011      |
|          | stillConfusing                      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 704 Unload() definition is wrong    | Feb. 3, 2011      |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 702Clarifications on Variable       | Feb. 3, 2011      |
|          | Storage for Questions               |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 696 Update System Table with this   | Feb. 3, 2011      |
|          | new #define for                     |                   |
|          | EFI_SYSTEM_TABLE_REVISION           |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 695 Add Port Ownership probing      | Feb. 3, 2011      |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 687 Update System Table with this   | Jan. 17, 2011     |
|          | new #define for 2.3.1               |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 686 HII -Clarify FormsBrowser       | Feb. 3, 2011      |
|          | 'standard' user interfactions.      |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 685 HII - New op-code to enable     | Feb. 3, 2011      |
|          | event initiated refresh             |                   |
|          | ofBrowserContext data               |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 682 [UCST] Modal Form               | Feb. 3, 2011      |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 681 Typo: Pg. 56                    | Jan. 17, 2011     |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 680 Netboot6 handleClarification    | Jan. 17, 2011     |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 679 UEFI Authenticated Variable &   | Jan. 17, 2011     |
|          | Signature Database Updates          |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 678 Section 27.6.2: Imagehash       | Jan. 17, 2011     |
|          | reference needs toBe removed        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 677 Section 27.2.5 & 27.6.1: Typo   | Jan. 17, 2011     |
|          | in X509 Signature Type              |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 674 Section 3.2: Missing variable   | Jan. 17, 2011     |
|          | type for SetupMode variable         |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 671 Errata: USB device path example | Jan. 17, 2011     |
|          | is incorrect                        |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 668 LUN implementations are         | Feb. 3, 2011      |
|          | notConsistent                       |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 661 USB 3.0 Updates                 | Oct. 29, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 645 Non-blocking interface forBLOCK | Oct. 29, 2010     |
|          | oriented devices (BLOCK_IO_EX       |                   |
|          | transition toBLOCK_IO_2)            |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 634 FormsBrowser DefaultBehavior    | Jan. 17, 2011     |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 634 FormsBrowser DefaultBehavior    | Oct. 29, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 616 Security ProtocolCommand to     | Jan. 17, 2011     |
|          | support encrypted HDD               |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 616 Security ProtocolCommand to     | Oct. 29, 2010     |
|          | support encrypted HDD               |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 612 UEFI system Partition FAT32     | Oct. 29, 2010     |
|          | data Region Alignment               |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 484 Key Management Service Protocol | Oct. 28, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 484 Key Management Service (KMS)    | Oct. 29, 2010     |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.3.1    | 478 (REVISIT) Update to ALTCFG      | March 11, 2011    |
|          | references                          |                   |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 667Clarification to the             | Oct. 28, 2010     |
|          | UEFIConfiguration Table definition  |                   |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 664 Appendix update for IPV6        | Oct. 28, 2010     |
|          | networkBoot                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 663 Update ARM PlatformBinding to   | Nov. 10, 2010     |
|          | allow OS loader to assume unaligned |                   |
|          | access support is enabled           |                   |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 662 ARM ABI errata                  | Oct. 28, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 659Clarify section length           | Oct. 28, 2010     |
|          | definition in the error record      |                   |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 653 Errata to the Appendix N        | Oct. 28, 2010     |
|          | (Common Platform Error Record)      |                   |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 652Clarification to the TimeZone    | Oct. 28, 2010     |
|          | value usage                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 651 update to IPSec for tunnel mode | Oct. 28, 2010     |
|          | support                             |                   |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 650 networking support errata       | Oct. 28, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 638 Add facility for dynamic IFR    | Oct. 28, 2010     |
|          | dynamicCross-references             |                   |
+----------+-------------------------------------+-------------------+
| 2.3 D    | 538 IPV6 PXE                        | Oct. 28, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3C     | 640 String ReferenceCleanup         | July 14, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3C     | 639Callback() does not describe     | July 14, 2010     |
|          | FORM_OPEN/FORM_CLOSEBehavior        |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 637Clarification for Date/Time      | July 14, 2010     |
|          | Question usage in IFR expressions.  |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 636 Mistaken Reference to "Date"    | July 14, 2010     |
|          | inside ofBoolean question           |                   |
|          | description                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 635 Missing GUID label forConfig    | July 14, 2010     |
|          | Access protocol                     |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 633 Explicitly Specify ACPI Table   | July 14, 2010     |
|          | Signature Format                    |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 632ClarifyBlock IO ReadBlocks and   | July 14, 2010     |
|          | WriteBlocks functions handling of   |                   |
|          | media stateChange events            |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 625 Minor typo in                   | July 14, 2010     |
|          | surrogateCharacter description      |                   |
|          | section                             |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 622 Identify() function errata      | July 14, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3C     | 621 Typos in an                     | July 14, 2010     |
|          | EFI_HI                              |                   |
|          | I_CONFIG_ACCESS_PROTOCOL.Callback() |                   |
|          | member                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 620Carification of need for Path    | July 14, 2010     |
|          | MTU support for IPV4 and IPV6       |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 613 PAUSE Key                       | July 14, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3C     | 611 LanguageCorrection requested    | July 14, 2010     |
|          | for InstallProtocolInterface() and  |                   |
|          | InstallConfigurationTable(), Ref#   |                   |
|          | 583                                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 610 RSA data structureClarification | July 14, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3C     | 609 StartImage returnCode update    | July 14, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3C     | 583 How do we know an EFI_HANDLE is | July 14, 2010     |
|          | Valid/Invalid                       |                   |
+----------+-------------------------------------+-------------------+
| 2.3C     | 508 Update networking references,   | July 14, 2010     |
|          | incl ipv6                           |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 608 more media detectClean-up       | Feb. 24, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 605Clarify user identity Find API   | Feb. 24, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 601 UNDI update as part of media    | Feb. 24, 2010     |
|          | detectChanges                       |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 600 Update                          | Feb. 24, 2010     |
|          | toConfigAccess/ConfigRouting        |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 598 ARP is only an IPV4Concept.     | Feb. 24, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 590 Media detectClean-up            | Feb. 24, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 589 Device path representation of   | Feb. 24, 2010     |
|          | IPv4/v6 text                        |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 588 UEFI User Identity -            | Feb. 24, 2010     |
|          | ReturnCodes                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 587 UEFI User Identity -            | Feb. 24, 2010     |
|          | NamingConsistency                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 586Clarification of PXE2.1          | Feb. 24, 2010     |
|          | specification for IPV4              |                   |
|          | interoperability issues             |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 585 Errata to EFI_IFR_SET op-code   | Feb. 24, 2010     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 584 EFI_PXE_BASE_CODE_DHCPV6_PACKET | Feb. 24, 2010     |
|          | missing for pxeBc protocol          |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 583 How do we know an EFI_HANDLE is | Feb. 24, 2010     |
|          | Valid/Invalid                       |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 580                                 | Dec. 15, 2009     |
|          | ACPI_SUPPORT_PROTOCOLClarifications |                   |
|          | related to FADT and the DSDT/FACS   |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 578 ATA Passthrough updates /       | Dec. 15, 2009     |
|          | questions                           |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 577Clarifications on the user       | Dec. 15, 2009     |
|          | identity protocol                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 576Clarifications in the Routing    | Dec. 15, 2009     |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 575 Machine hand-off/MP state       | Feb. 24, 2010     |
|          | modification                        |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 574 Add an "OPTIONAL" tag to a      | Dec. 15, 2009     |
|          | parameter in NewPackageList         |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 573 EFI_DESCRIPTION_STRING and      | Feb. 24, 2010     |
|          | EFI_DESCRIPTION_BUNDLE adjustments  |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 572 EFI_IFR_SECURITY shouldBe       | Dec. 15, 2009     |
|          | EFI_IFR_SECURITY_OP in Table 194    |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 568 ATA_STATUS_BLOCK name errata    | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 567 Various miscellaneous           | Feb. 24, 2010     |
|          | typos/updates                       |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 566 Minor update to HII->NewString  | Dec. 15, 2009     |
|          | function description                |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 560Correct erroneous example in     | Dec. 15, 2009     |
|          | ExtractConfig()                     |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 559 Extraneous "default" tag in     | Dec. 15, 2009     |
|          | EFI_IFR_SECUITY grammar             |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 558Clarify VLANConfig publication   | Dec. 15, 2009     |
|          | requirements                        |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 557Corrected Image Execution        | Dec. 15, 2009     |
|          | Information omission & ambiguity    |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 556 additional IPSec errata/issues  | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 549Binary prefixChange              | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 547Clean-Up In HII Sections         | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 546 typo in GOP definiton           | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 545 Action parameter of the         | Dec. 15, 2009     |
|          | EFI_HI                              |                   |
|          | I_CONFIG_ACCESS_PROTOCOL.CallBack() |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 542 Device Path DescriptionChanges  | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 540 Register name usage             | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 539CHAP node fix for iSCSI          | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 537 Add missing ACPI ADR Device     | Dec. 15, 2009     |
|          | Path Representation                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 536 IPSec errata                    | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 534 Size of Partition Entry         | Dec. 15, 2009     |
|          | restriction                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 533 GPT editorialCleanup            | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 532 "LegacyBIOSBootable" GPT        | Dec. 15, 2009     |
|          | attribute                           |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 531Clarify HII Variable Storage     | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 519 AddConsole table (chapt 11) for | Dec. 15, 2009     |
|          | EFI_SIMPLE_TEXST_INPUT_EX_PROTOCOL  |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 518 Typos in the UEFI2.3            | Feb. 24, 2010     |
|          | specification                       |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 515 Authenticated                   | Feb. 24, 2010     |
|          | VariablesClarification              |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 514 HIIConfiguration String         | Feb. 24, 2010     |
|          | SyntaxClarification                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 507Clarify ACPI Protocol’s position | Dec. 15, 2009     |
|          | onChecksums                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 479 TPM guideline added to section  | Dec. 15, 2009     |
|          | 2.6.2                               |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 476 Text adjustment toConfigAccess  | Dec. 15, 2009     |
|          | &ConfigRouting                      |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 460 Section 2.6 languageChange      | Dec. 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3B     | 454 Dynamic support of media        | Dec. 15, 2009     |
|          | dectection - network stack          |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 431 UEFI 2.3 Feb Draft: Section     | Feb. 24, 2010     |
|          | 30.4                                |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 301 Errata to the Authentication    | Dec. 15, 2009     |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.3B     | 215 previously added to Device      | Dec. 15, 2009     |
|          | Driver (wrong), nowBusDriver        |                   |
|          | (correct)                           |                   |
+----------+-------------------------------------+-------------------+
| 2.3A     | 522Bugs in                          | Sept 15, 2009     |
|          | EFI_CERT_BLOCK_RSA_2048_SHA256,     |                   |
|          | ISCSI device path,CHAP device path  |                   |
+----------+-------------------------------------+-------------------+
| 2.3A     | 518 typos                           | Sept 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3A     | 517 IP stack related protocol       | Sept 15, 2009     |
|          | update                              |                   |
+----------+-------------------------------------+-------------------+
| 2.3A     | 516 User Identity ProtocolBugs      | Sept 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3A     | 513 add support for gateways in     | Sept 15, 2009     |
|          | ipv4 & ipv6 device path nodes       |                   |
+----------+-------------------------------------+-------------------+
| 2.3A     | 506 TCP6/MTFTP6 StatusCode          | Sept 15, 2009     |
|          | Definition                          |                   |
+----------+-------------------------------------+-------------------+
| 2.3A     | 505 TCP4/MTFTP4 statusCodes         | Sept 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3A     | 490Correction 28.2.5.6, Table 185.  | Sept 15, 2009     |
|          | Information for Types of Storage    |                   |
+----------+-------------------------------------+-------------------+
| 2.3A     | 478 Update to ALTCFG references     | Sept 15, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3A     | 477 Text adjustment                 | Sept 15, 2009     |
|          | toConfigAccess/ConfigRouting        |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 463 Update                          | May 7, 2009       |
|          | EFI_IP6_PROTOCOL.Neighbors() API    |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 462 ExitBootServices timers         | May 7, 2009       |
|          | deavtivation                        |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 461IP4 Mode Data definition update  | May 7, 2009       |
+----------+-------------------------------------+-------------------+
| 2.3      | 460Chapter 2.6 language update      | May 7, 2009       |
+----------+-------------------------------------+-------------------+
| 2.3      | 457Change KeyData.PackedValue to    | May 7, 2009       |
|          | 0x40000200, page 63.                |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 456 How to handle PXEBoot w/o NII   | May 7, 2009       |
|          | Section 21.3                        |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 454 Dynamic support of media        | May 7, 2009       |
|          | detection - network stack           |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 453 Errata to support dynamic media | May 7, 2009       |
|          | detection - UNDI                    |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 452 Support to dynamically detect   | May 7, 2009       |
|          | media errata - SNP                  |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 450 Missing opcode headers and      | May 7, 2009       |
|          | formatting, section 28.3.8.3.x.     |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 449 Add missing EFI_IFR_GET,        | May 7, 2009       |
|          | EFI_IFR_SET and EFI_IFR_MAP to the  |                   |
|          | syntax.Section 28.2.5.7.            |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 448 Section 28.2.5.4 Questions,     | May 7, 2009       |
|          | Syntax, Update question-option-tag; |                   |
|          | Add EFI_IFR_READ and EFI_IFR_WRITE  |                   |
|          | in the question syntax.             |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 447Section 28.2.5.11.2 Moving       | May 7, 2009       |
|          | Forms, Update line that starts with |                   |
|          | EFI_IFR_FORM to: EFI_IFR_FORM or    |                   |
|          | EFI_IFR_FORM_MAP (and all           |                   |
|          | references in EFI_IFR_REF)          |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 446 Section 28.2.5.2 Forms,         | May 7, 2009       |
|          | Syntax,Change 3rd line to:          |                   |
|          |                                     |                   |
|          | form := EFI_IFR_FORM form-tag-list  |                   |
|          | \|                                  |                   |
|          |                                     |                   |
|          | EFI_IFR_FORM_MAP form-tag-list      |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 445 Table 194: EFI_IFR_FORM_MAP_OP, | May 7, 2009       |
|          | 2ndColumn shouldBe 0x5d (not 05xd)  |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 444 Form Set Syntax: Section        | May 7, 2009       |
|          | 28.2.5.1.1, section shouldBe        |                   |
|          | subheading, not heading level 5;    |                   |
|          | Section 28.2.5.1, Syntax, line 3,   |                   |
|          | text after := is not aligned with   |                   |
|          | other text on line 2, 4             |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 443 Section 28.3.8.3.38,            | May 7, 2009       |
|          | EFI_IFR_MAP, Prototype, line 4,     |                   |
|          | outdent 2 spaces.                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 442 Section 28.3.8.3.64,            | May 7, 2009       |
|          | EFI_IFR_SET, Prototype, lines 3-8,  |                   |
|          | indentBy 2 spaces                   |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 440Change the defined type of       | May 7, 2009       |
|          | EFI_STATUs from INTN to UINTN       |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 439 Incorrect definitions of        | Feb 25, 2009      |
|          | UEFI_CONFIG_LANG and                |                   |
|          | UEFI_CONFIG_LANG_2 in UEFI 2.3      |                   |
|          | Feb18 draft                         |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 438 UEFI 2.3 Feb 13 Draft:Chapter   | Feb 18, 2009      |
|          | 28 Formatting Issues                |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 437 Errata to 2.3 draft material    | Feb 18, 2009      |
|          | from UEFI Spec 2_3_Draft_Jan29      |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 436 UEFI 2.3 split Figure 88 into 3 | Feb. 12, 2009     |
|          | figures                             |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 435 Partition                       | Feb. 12, 2009     |
|          | SignatureClarification              |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 434 UEFI 2.3 Feb Draft: 28.3.8.3.58 | Feb. 12, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3      | 432 UEFI 2.3 Feb Draft: Appendix M. | Feb. 12, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3      | 431 UEFI 2.3 Feb Draft: Section     | Feb. 12, 2009     |
|          | 30.4                                |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 418Change Appendix O from "UEFI     | Feb 18, 2009      |
|          | ACPI Table" to "UEFI ACPI Data      |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 413Correct the definition of        | Feb 18, 2009      |
|          | UEFI_CONFIG_LANG                    |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 410 UNDIBuffer usage                | Feb 18, 2009      |
+----------+-------------------------------------+-------------------+
| 2.3      | 408 ARMBindingCorrections           | Feb. 12, 2009     |
+----------+-------------------------------------+-------------------+
| 2.3      | 406 Missing EFI System Table        | Feb. 12, 2009     |
|          | Revision In UEFI 2.3 Draft          |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 395 New "Non-removable              | Feb. 12, 2009     |
|          | MediaBootBehavior" section          |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 394 Omission in                     | Feb. 12, 2009     |
|          | EFI_USB2_HC_PROTOCOL                |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 388 Add HIICallback types           | Feb. 12, 2009     |
|          | (FORM_OPEN, FORM_CLOSE) when a form |                   |
|          | is opened orClosed.                 |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 376 Add ARM processorBinding to     | Jan. 12, 2009     |
|          | UEFI                                |                   |
+----------+-------------------------------------+-------------------+
| 2.3      | 326 Add Firmware Management         | Feb. 12, 2009     |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 429                                 | Feb. 12, 2009     |
|          | EFI_HASH_SERVICE_BINDING_PROTOCOL   |                   |
|          | GUID define misses \_GUID           |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 404 RemoveConstraint form           | Feb. 12, 2009     |
|          | EFI_TIME.YearComment                |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 400 FreePool() description error    | Feb. 12, 2009     |
+----------+-------------------------------------+-------------------+
| 2.2A     | 393 UEFI 2.1/2.2Boot                | Feb. 12, 2009     |
|          | ManagerBehaviorClarification        |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 392 MBR errata in UEFI 2.2          | Feb. 12, 2009     |
+----------+-------------------------------------+-------------------+
| 2.2A     | 391 Polarity of INCONSISTENT_IF and | Feb. 12, 2009     |
|          | NO_SUBMIT_IF IFR opcodes wrong      |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 390 UEFI 2.2 Miscellaneous          | Feb. 12, 2009     |
|          | HII-related errata                  |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 389 UEFI 2.2 HII-Related Formatting | Feb. 12, 2009     |
|          | Issues                              |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 387 UEFI 2.1/UEFI 2.2A (ch. 12)     | Feb. 12, 2009     |
+----------+-------------------------------------+-------------------+
| 2.2A     | 384 Fix HII package description     | Feb. 12, 2009     |
|          | omission.                           |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 379 UEFI 2.1/UEFI 2.2 HII-Related   | Feb. 12, 2009     |
|          | Errata                              |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 378 UEFI 2.1 & UEFI 2.2             | Feb. 12, 2009     |
|          | HIICallbackClarifications           |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 377 MissingBLTBuffer figure.        | Feb. 12, 2009     |
+----------+-------------------------------------+-------------------+
| 2.2A     | 375 Extra periods errata in UEFI    | Feb. 12, 2009     |
|          | 2.2                                 |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 374 UEFI 2.1 & UEFI 2.2A            | Feb. 12, 2009     |
|          | (10.7-10.10)                        |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 373 UEFI 2.2,Chs. 9.5 & 9.6.2 &     | Feb. 12, 2009     |
|          | 9.6.3 (Device Path) Errata          |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 372 UEFI 2.2 remove "Draft for      | Feb. 12, 2009     |
|          | Review"                             |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 371 UEFI 2.1 & UEFI 2.2 Typos (ch.  | Feb. 12, 2009     |
|          | 10)                                 |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 370 EFI_SYSTEM_TABLE Errata (UEFI   | Feb. 12, 2009     |
|          | 2.1/UEFI 2.2)                       |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 368 EFI_FONT_DISPLAY_INFO.FontInfo  | Feb. 12, 2009     |
|          | description incorrect               |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 366 UEFI 2.x: Erroneous references  | Feb. 12, 2009     |
|          | to EFI_BOOT_SERVICES_TABLE,         |                   |
|          | EFI_RUNTIME_SERVICES_TABLE          |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 364 UEFI 2.2 Typos & Formatting     | Feb. 12, 2009     |
|          | Issues (ch. 9)                      |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 362 UEFI 2.2 Typos (Next)           | Feb. 12, 2009     |
+----------+-------------------------------------+-------------------+
| 2.2A     | 361 UEFI 2.2 Typos & Formatting     | Feb. 12, 2009     |
|          | Issues                              |                   |
+----------+-------------------------------------+-------------------+
| 2.2A     | 359 TPL Table                       | Feb. 12, 2009     |
+----------+-------------------------------------+-------------------+
| 2.2A     | 358 Missing signature for UEFI 2.2. | Feb. 12, 2009     |
+----------+-------------------------------------+-------------------+
| 2.2      | 398 Update to M348 to fix small     | Jan. 11, 2009     |
|          | typo                                |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 397 PCICopyMem() misspelling        | Jan. 11, 2009     |
+----------+-------------------------------------+-------------------+
| 2.2      | 394 Omission in                     | Jan. 11, 2009     |
|          | EFI_USB2_HC_PROTOCOL                |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 357Clarify                          | Jan. 11, 2009     |
|          | EFI_IFR_DISABLE_IFBehavior with     |                   |
|          | regard to dynamic values            |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 351 Fix an unaligned field in a     | Jan. 11, 2009     |
|          | device path                         |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 350 EFI_HII_STRING_PROTOCOL Typos   | Jan. 11, 2009     |
+----------+-------------------------------------+-------------------+
| 2.2      | 348 EFI_IFR_RESET_BUTTON is         | Jan. 11, 2009     |
|          | incorrectly listed as a question    |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 347 Replace first paragraph of the  | Sept. 25, 2008    |
|          | "Description" section for the       |                   |
|          | ExitBootServices()                  |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 346 Nest, Sections 10.11 & 10.12    | Sept. 25, 2008    |
|          | Under 10.10                         |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 344Correct missing statusCodes      | Sept. 25, 2008    |
|          | returned section for Form() in      |                   |
|          | EFI_USER_CREDENTIAL_PROTOCOL.       |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 343Correct missing parameter for    | Sept. 25, 2008    |
|          | User() function in                  |                   |
|          | EFI_USER_CREDENTIAL_PROTOCOL        |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 340 UEFI 2.2 Editorial / Formatting | Sept. 25, 2008    |
|          | Issues                              |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 339 Update missing TPL restrictions | Sept. 25, 2008    |
+----------+-------------------------------------+-------------------+
| 2.2      | 337 Replace the EFI_CRYPT_HANDLE    | Sept. 25, 2008    |
|          | reference (in the IPSsec API)with a |                   |
|          | self-contained, independent         |                   |
|          | definition.                         |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 335 User Authentication errata      | Sept. 25, 2008    |
+----------+-------------------------------------+-------------------+
| 2.2      | 334 Standardized "Unicode"          | Jan. 11, 2009     |
|          | References                          |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 333Correct the incorrect ';' at the | Sept. 25, 2008    |
|          | end of EFI_GUID #defines            |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 332Correct SendForm description     | Sept. 25, 2008    |
|          | Type, PackageGuid and FormsetGuid   |                   |
|          | parameters                          |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 331 Definition for                  | Sept. 25, 2008    |
|          | EFI_BROWSER_ACTION and the related  |                   |
|          | #defines were not present--Insert.  |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 330 EFI_IFR_REF:ChangeCross         | Sept. 25, 2008    |
|          | reference to a question             |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 327Clarify the support in DHCP4     | Sept. 25, 2008    |
|          | protocol for "Inform" (DHCPINFORM)  |                   |
|          | messages.                           |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 325 MinorCorrection 28.3.8.3.20     | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 324 ATA Pass-Thru ECR Update        | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 323 VLAN modificationBecause of     | July 25, 2008     |
|          | IPV6                                |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 322Chapter 2 updates for IP6 net    | July 25, 2008     |
|          | stack                               |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 321Enable PCIe 2.0 andBeyond        | July 25, 2008     |
|          | support in the UEFI error records   |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 320Clarifcation for WIN_CERTIFICATE | July 25, 2008     |
|          | types & relationship with signature |                   |
|          | database types                      |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 319 UEFI IPSec protocol             | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 315 EFI TCP6 Protocol               | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 314 EFI MTFTP6 Protocol             | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 313 EFI IPv6Configuration Protocol  | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 312 EFI IPv6 Protocol               | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 311EFI DHCPv6 Protocol              | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 310 EFI UDPv6 Protocol              | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 309 IPv6 Address display            | July 25, 2008     |
|          | formatClarification                 |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 306 Some errata to the animation    | July 25, 2008     |
|          | support                             |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 304 Errata to UpdateCapsule()       | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 303 Add ability to have aCapsule    | July 25, 2008     |
|          | that initiates a reset & doesn’t    |                   |
|          | return to theCaller                 |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 301 Errata to the Authentication    | July 25, 2008     |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 300 MTFTP errata                    | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 299 PIWG Firmware File/Firmware     | July 25, 2008     |
|          | Volume Typo Errata                  |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 294 LocateDevicePath with           | July 25, 2008     |
|          | multi-instance device path          |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 291 HII Errata / Update             | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 288 Additional wording fixes for    | July 25, 2008     |
|          | GPT Entry AttributeBit 1            |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 282 Updated Requirements Section    | July 25, 2008     |
|          | For ATA Pass Through (M242)         |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 279 Firmware/OS Trusted Key         | July 25, 2008     |
|          | Exchange and Image Validation       |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 242 UEFI ATA Pass-Through Protocol  | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 237 UEFI User Identification        | July 25, 2008     |
|          | Proposal (from USST)                |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 215 new Start() RemainingDevicePath | July 25, 2008     |
|          | Syntax                              |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 212 UEFI HII Standards Mapping      | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 211UEFI Setup Question / Form       | July 25, 2008     |
|          | Access Update                       |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 210 UEFI HII Animation addition     | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 202 EAP Management                  | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 201EAP                              | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 200 VLAN                            | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 199 FTP API                         | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 198 GUID Partition Entry            | July 25, 2008     |
|          | AttributesClarification and         |                   |
|          | Definition                          |                   |
+----------+-------------------------------------+-------------------+
| 2.2      | 169 EFI Driver Health Protocol      | July 25, 2008     |
+----------+-------------------------------------+-------------------+
| 2.2      | 157 Floating-Point ABIChanges For   | July 25, 2008     |
|          | X86, X64 & Itanium                  |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | Re-format Revision History          | June 5, 2008      |
|          | fromBulleted lists to one row per   |                   |
|          | Mantis ticket/ EngineeringChange    |                   |
|          | Request                             |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 60 iSCSI Device Path Update         | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 59 Add returnCode to Diagnostics    | June 5, 2008      |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 58 Language update for              | June 5, 2008      |
|          | EfiReservedMemory type usage        |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 57Clarify text for Extended SCSI    | June 5, 2008      |
|          | Pass Thru                           |                   |
|          | Protocol.GetNextTargetLun()         |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 56Clarification on ResetSystem      | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 55Clarification on UpdateCapsule    | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 54 ACPI Table Protocol GUID Update  | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 52 New GUID for Driver Diagnostics  | June 5, 2008      |
|          | and DriverConfiguration Protocols   |                   |
|          | with new GUID                       |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 283 Minor update toClarify a        | June 5, 2008      |
|          | typedef/returnCode in HII           |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 281 Runtime memory allocation       | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 280 Some minor errata to keyboard   | June 5, 2008      |
|          | related topics                      |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 278Change references to             | June 5, 2008      |
|          | EFI_SIMPLE_INPUT_PROTOCOL into      |                   |
|          | EFI_SIMPLE_TEXT_INPUT_PROTOCOL      |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 266 PKCS11.5 structure does         | June 5, 2008      |
|          | notCorrectly specify the portion of |                   |
|          | theCited RFC that pertains to       |                   |
|          | theCertificate struct/algorithm     |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 249 Latest update to UCST Errata    | June 5, 2008      |
|          | list                                |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 248Correction to text inChapter 8.2 | June 5, 2008      |
|          | of UEFI 2.1B                        |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 246 New returnCode                  | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 245 Remove extraneous text          | June 5, 2008      |
|          | inChapter 29                        |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 244 Replace references to           | June 5, 2008      |
|          | EFI_FIRMWARE_VOLUME_INFO_PPI with   |                   |
|          | EFI_PEI_FIRMWARE_VOLUME_INFO_PPI    |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 221ImageBlock Structure name typos  | June 5, 2008      |
|          | in 27.3.7.2                         |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 220 Replace references to RFC 3066  | June 5, 2008      |
|          | to RFC 4646                         |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 219 IA-32 and x64 stack need toBe   | June 5, 2008      |
|          | 16-byte aligned                     |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 218 SATA update to section 9.3.5.6  | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 217                                 | June 5, 2008      |
|          | EFI_PLATFORM_TO_DR                  |                   |
|          | IVER_CONFIGURATION_PROTOCOL.Query() |                   |
|          | Update                              |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 216 UEFI 2.1 textCorrections        | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 214 Device_IO + typos               | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 213 UEFI HII Errata                 | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 209 ESP                             | June 5, 2008      |
|          | number/locationClarifications       |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 208 Driver Protocol Names and GUIDs | June 5, 2008      |
+----------+-------------------------------------+-------------------+
| 2.1C     | 207 Updated Wording for the File    | June 5, 2008      |
|          | Path                                |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 206Clarify return values for        | June 5, 2008      |
|          | extended scsi passthru protocol     |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 203 Platform Error Record - x64     | June 5, 2008      |
|          | register state errata               |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 193 Loaded Image device paths for   | June 5, 2008      |
|          | EFI Drivers loaded from PCI Option  |                   |
|          | ROMs                                |                   |
+----------+-------------------------------------+-------------------+
| 2.1C     | 189 Graphics Output                 | June 5, 2008      |
|          | ProtocolClarification               |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 51 Long physicalBlocks updates      | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 205Change LoadImage() parameter     | December 11, 2007 |
|          | name from FilePath to DevicePath;   |                   |
|          | endsConfusion with                  |                   |
|          | EFI_LOADED_IMAGE_PROTOCOL           |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 197 EFI Loaded Image Device Path    | December 11, 2007 |
|          | Protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 190 Extensive errata form UCST      | December 11, 2007 |
|          | including OPCodesChanges ro         |                   |
|          | resolveConflicts.                   |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 187Clarify input protocols.         | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 186Change PCIR struct to match PCI  | December 11, 2007 |
|          | FW Spec 3.0                         |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 185Change EFI term to UEFI          | December 11, 2007 |
|          | forConsistency                      |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 184 SNIA/DDF Wording Update         | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 182Clarify EFI_MTFTP4_TOKEN         | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 181Correct MNP GUIDCollision        | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 177 remove ending paragraph         | December 11, 2007 |
|          | (editing text) in section 9.6       |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 175 Update to SendForm API          | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 174 Error record addition for dma   | December 11, 2007 |
|          | remapping units                     |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 173 MinorChanges to the description | December 11, 2007 |
|          | of two of the fields in theCommon   |                   |
|          | Platform Error Record, in Appendix  |                   |
|          | N                                   |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 172 Typo for ResetSystem()          | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 170 (Addition of) Driver Family     | December 11, 2007 |
|          | Override Protocol                   |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 168 Remove LOAD_OPTION_GRAPHICS     | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 165 Fix EFI_GRAPHICS_OUTPUT_PIXEL   | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 164 Update to USB2_HC_PROTOCOL      | December 11, 2007 |
|          | Table                               |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 162 UEFI PIWG Device Path Errata    | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 160Clean up references to PCIR      | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 158 Errata to the UEFI              | December 11, 2007 |
|          | 2.1Configuration sections           |                   |
+----------+-------------------------------------+-------------------+
| 2.1B     | 156 SendForm API Errata             | December 11, 2007 |
+----------+-------------------------------------+-------------------+
| 2.1B     | 159 Adjust some of the #define      | December 11, 2007 |
|          | names in the Simple Text Input Ex   |                   |
|          | protocol                            |                   |
+----------+-------------------------------------+-------------------+
| 2.1A     | UEFI 2.1 incorporating Errata       | April 27, 2007    |
|          | through 4-27-07                     |                   |
+----------+-------------------------------------+-------------------+
| 2.1      | Second release                      | January 23, 2007  |
+----------+-------------------------------------+-------------------+
| 2.0      | First release of specification.     | January 31, 2006  |
+----------+-------------------------------------+-------------------+


.. raw:: latex

   \newpage
