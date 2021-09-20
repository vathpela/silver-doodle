**



.. figure:: Images/TOC-1.png

Acknowledgments ii :ref:`TODO LINK pgfId-1165930 in FrontMatter.rst`
`Revision History iii <FrontMatter.htm#pgfId-1169799>`__
Table of Contents xxviii :ref:`TODO LINK pgfId-539662 in TOC.rst`
`List of Tables lxiv <LOT.htm#pgfId-244161>`__
List of Figures lxxii :ref:`TODO LINK pgfId-572554 in LOF.rst`
:name: introduction-1
:class: Heading-1TOC
`1.1 UEFI Driver Model Extensions
1 :ref:`TODO LINK pgfId-998862 in Introduction.rst`
`1.2 Organization 2 <Introduction.htm#pgfId-1350898>`__
1.3 Goals 4 :ref:`TODO LINK pgfId-999123 in Introduction.rst`
`1.4 Target Audience 6 <Introduction.htm#pgfId-999166>`__
1.5 UEFI Design Overview 7 :ref:`TODO LINK pgfId-999178 in Introduction.rst`
`1.6 UEFI Driver Model 8 <Introduction.htm#pgfId-999221>`__
`1.6.1 UEFI Driver Model Goals
8 :ref:`TODO LINK pgfId-999231 in Introduction.rst`
`1.6.2 Legacy Option ROM Issues
9 :ref:`TODO LINK pgfId-999249 in Introduction.rst`
`1.7 Migration Requirements 9 <Introduction.htm#pgfId-999256>`__
`1.7.1 Legacy Operating System Support
9 :ref:`TODO LINK pgfId-999268 in Introduction.rst`
`1.7.2 Supporting the UEFI Specification on a Legacy Platform
10 :ref:`TODO LINK pgfId-999279 in Introduction.rst`
`1.8 Conventions Used in this Document
10 :ref:`TODO LINK pgfId-999288 in Introduction.rst`
`1.8.1 Data Structure Descriptions
10 :ref:`TODO LINK pgfId-999301 in Introduction.rst`
`1.8.2 Protocol Descriptions 10 <Introduction.htm#pgfId-999313>`__
`1.8.3 Procedure Descriptions
10 :ref:`TODO LINK pgfId-1212250 in Introduction.rst`
`1.8.4 Instruction Descriptions
11 :ref:`TODO LINK pgfId-999347 in Introduction.rst`
`1.8.5 Pseudo-Code Conventions
11 :ref:`TODO LINK pgfId-999359 in Introduction.rst`
`1.8.6 Typographic Conventions
11 :ref:`TODO LINK pgfId-999368 in Introduction.rst`
`1.8.7 Number formats 12 <Introduction.htm#pgfId-1344524>`__
1.8.8 Binary prefixes 13 :ref:`TODO LINK pgfId-1344269 in Introduction.rst`
`1.8.9 Revision Numbers 13 <Introduction.htm#pgfId-1358395>`__
:name: overview-14
:class: Heading-1TOC
2.1 Boot Manager 14 :ref:`TODO LINK pgfId-999416 in Overview.rst`
`2.1.1 UEFI Images 15 <Overview.htm#pgfId-999432>`__
2.1.2 UEFI Applications 16 :ref:`TODO LINK pgfId-999491 in Overview.rst`
`2.1.3 UEFI OS Loaders 16 <Overview.htm#pgfId-999508>`__
2.1.4 UEFI Drivers 17 :ref:`TODO LINK pgfId-999523 in Overview.rst`
`2.2 Firmware Core 17 <Overview.htm#pgfId-999535>`__
2.2.1 UEFI Services 17 :ref:`TODO LINK pgfId-999549 in Overview.rst`
`2.2.2 Runtime Services 18 <Overview.htm#pgfId-999572>`__
2.3 Calling Conventions 19 :ref:`TODO LINK pgfId-999697 in Overview.rst`
`2.3.1 Data Types 20 <Overview.htm#pgfId-999718>`__
2.3.2 IA-32 Platforms 21 :ref:`TODO LINK pgfId-999903 in Overview.rst`
`2.3.3 Intel <Overview.htm#pgfId-1346527>`__ *®* Itanium *®*
-Based Platforms 24
2.3.4 x64 Platforms 27 :ref:`TODO LINK pgfId-1000024 in Overview.rst`
`2.3.5 AArch32 Platforms 31 <Overview.htm#pgfId-1360607>`__
2.3.6 AArch64 Platforms 34 :ref:`TODO LINK pgfId-1359294 in Overview.rst`
`2.3.7 RISC-V Platforms 39 <Overview.htm#pgfId-1364738>`__
2.4 Protocols 45 :ref:`TODO LINK pgfId-1349029 in Overview.rst`
`2.5 UEFI Driver Model 50 <Overview.htm#pgfId-1351950>`__
2.5.1 Legacy Option ROM Issues 52 :ref:`TODO LINK pgfId-1000615 in Overview.rst`
`2.5.2 Driver Initialization 54 <Overview.htm#pgfId-1000666>`__
2.5.3 Host Bus Controllers 55 :ref:`TODO LINK pgfId-1000708 in Overview.rst`
`2.5.4 Device Drivers 57 <Overview.htm#pgfId-1000737>`__
2.5.5 Bus Drivers 58 :ref:`TODO LINK pgfId-1000776 in Overview.rst`
`2.5.6 Platform Components 59 <Overview.htm#pgfId-1000816>`__
2.5.7 Hot-Plug Events 60 :ref:`TODO LINK pgfId-1000830 in Overview.rst`
`2.5.8 EFI Services Binding 60 <Overview.htm#pgfId-1000849>`__
2.6 Requirements 62 :ref:`TODO LINK pgfId-1000876 in Overview.rst`
`2.6.1 Required Elements 62 <Overview.htm#pgfId-1000888>`__
`2.6.2 Platform-Specific Elements
63 :ref:`TODO LINK pgfId-1000963 in Overview.rst`
`2.6.3 Driver-Specific Elements 66 <Overview.htm#pgfId-1001103>`__
`2.6.4 Extensions to this Specification published elsewhere
68 :ref:`TODO LINK pgfId-1358078 in Overview.rst`
70 <Boot%20Manager.htm#pgfId-1001195>`__
:name: boot-manager-70
:class: Heading-1TOC
`3.1 Firmware Boot Manager
70 :ref:`TODO LINK pgfId-1001216 in Boot_Manager.rst`
`3.1.1 Boot Manager Programming
71 :ref:`TODO LINK pgfId-1001218 in Boot_Manager.rst`
`3.1.2 Load Option Processing
72 :ref:`TODO LINK pgfId-1001226 in Boot_Manager.rst`
`3.1.3 Load Options 73 <Boot%20Manager.htm#pgfId-1344647>`__
`3.1.4 Boot Manager Capabilities
75 :ref:`TODO LINK pgfId-1344918 in Boot_Manager.rst`
`3.1.5 Launching Boot#### Applications
75 :ref:`TODO LINK pgfId-1344928 in Boot_Manager.rst`
`3.1.6 Launching Boot#### Load Options Using Hot Keys
76 :ref:`TODO LINK pgfId-1344932 in Boot_Manager.rst`
`3.1.7 Required System Preparation Applications
78 :ref:`TODO LINK pgfId-1351407 in Boot_Manager.rst`
`3.2 Boot Manager Policy Protocol
78 :ref:`TODO LINK pgfId-1349324 in Boot_Manager.rst`
`EFI_BOOT_MANAGER_POLICY_PROTOCOL
78 :ref:`TODO LINK pgfId-1349326 in Boot_Manager.rst`
`EFI_BOOT_MANAGER_POLICY_PROTOCOL.ConnectDevicePath()
79 :ref:`TODO LINK pgfId-1349352 in Boot_Manager.rst`
`EFI_BOOT_MANAGER_POLICY_PROTOCOL.ConnectDeviceClass()
80 :ref:`TODO LINK pgfId-1349402 in Boot_Manager.rst`
`3.3 Globally Defined Variables
81 :ref:`TODO LINK pgfId-1344914 in Boot_Manager.rst`
`3.4 Boot Option Recovery 87 <Boot%20Manager.htm#pgfId-1347711>`__
`3.4.1 OS-Defined Boot Option Recovery
87 :ref:`TODO LINK pgfId-1350448 in Boot_Manager.rst`
`3.4.2 Platform-Defined Boot Option Recovery
88 :ref:`TODO LINK pgfId-1350454 in Boot_Manager.rst`
`3.4.3 Boot Option Variables Default Boot Behavior
88 :ref:`TODO LINK pgfId-1350456 in Boot_Manager.rst`
`3.5 Boot Mechanisms 88 <Boot%20Manager.htm#pgfId-1001482>`__
`3.5.1 Boot via the Simple File Protocol
88 :ref:`TODO LINK pgfId-1001493 in Boot_Manager.rst`
`3.5.2 Boot via the Load File Protocol
89 :ref:`TODO LINK pgfId-1001574 in Boot_Manager.rst`
91 <EFI%20System%20Table.htm#pgfId-1001623>`__
:name: efi-system-table-91
:class: Heading-1TOC
`4.1 UEFI Image Entry Point
91 :ref:`TODO LINK pgfId-1001637 in EFI_System_Table.rst`
`EFI_IMAGE_ENTRY_POINT
91 :ref:`TODO LINK pgfId-1001648 in EFI_System_Table.rst`
`4.2 EFI Table Header
92 :ref:`TODO LINK pgfId-1001722 in EFI_System_Table.rst`
`EFI_TABLE_HEADER 92 <EFI%20System%20Table.htm#pgfId-1001729>`__
`4.3 EFI System Table
93 :ref:`TODO LINK pgfId-1001756 in EFI_System_Table.rst`
`EFI_SYSTEM_TABLE 94 <EFI%20System%20Table.htm#pgfId-1001773>`__
`4.4 EFI Boot Services Table
95 :ref:`TODO LINK pgfId-1001829 in EFI_System_Table.rst`
`EFI_BOOT_SERVICES 95 <EFI%20System%20Table.htm#pgfId-1001843>`__
`4.5 EFI Runtime Services Table
99 :ref:`TODO LINK pgfId-1001994 in EFI_System_Table.rst`
`EFI_RUNTIME_SERVICES
100 :ref:`TODO LINK pgfId-1002011 in EFI_System_Table.rst`
`4.6 EFI Configuration Table & Properties Table
101 :ref:`TODO LINK pgfId-1002081 in EFI_System_Table.rst`
`EFI_CONFIGURATION_TABLE
102 :ref:`TODO LINK pgfId-1002089 in EFI_System_Table.rst`
`EFI_RT \_PROPERTIES_TABLE
104 :ref:`TODO LINK pgfId-1356350 in EFI_System_Table.rst`
`EFI_PROPERTIES_TABLE (deprecated)
105 :ref:`TODO LINK pgfId-1345780 in EFI_System_Table.rst`
`EFI_MEMORY_ATTRIBUTES_TABLE
106 :ref:`TODO LINK pgfId-1346388 in EFI_System_Table.rst`
`4.7 Image Entry Point Examples
108 :ref:`TODO LINK pgfId-1002122 in EFI_System_Table.rst`
`4.7.1 Image Entry Point Examples
108 :ref:`TODO LINK pgfId-1002127 in EFI_System_Table.rst`
`4.7.2 UEFI Driver Model Example
110 :ref:`TODO LINK pgfId-1002228 in EFI_System_Table.rst`
`4.7.3 UEFI Driver Model Example (Unloadable)
111 :ref:`TODO LINK pgfId-1002281 in EFI_System_Table.rst`
`4.7.4 EFI Driver Model Example (Multiple Instances)
112 :ref:`TODO LINK pgfId-1002357 in EFI_System_Table.rst`
115 <GUID%20Partition%20Table%20Format.htm#pgfId-1002453>`__
:name: guid-partition-table-gpt-disk-layout-115
:class: Heading-1TOC
`5.1 GPT and MBR disk layout comparison
115 :ref:`TODO LINK pgfId-1002458 in GUID_Partition_Table_Format.rst`
`5.2 LBA 0 Format
115 :ref:`TODO LINK pgfId-1002475 in GUID_Partition_Table_Format.rst`
`5.2.1 Legacy Master Boot Record (MBR)
115 :ref:`TODO LINK pgfId-1002488 in GUID_Partition_Table_Format.rst`
`5.2.2 OS Types
118 :ref:`TODO LINK pgfId-1346003 in GUID_Partition_Table_Format.rst`
`5.2.3 Protective MBR
118 :ref:`TODO LINK pgfId-1346135 in GUID_Partition_Table_Format.rst`
`5.2.4 Partition Information
120 :ref:`TODO LINK pgfId-1349707 in GUID_Partition_Table_Format.rst`
`5.3 GUID Partition Table (GPT) Disk Layout
120 :ref:`TODO LINK pgfId-1347056 in GUID_Partition_Table_Format.rst`
`5.3.1 GPT overview
120 :ref:`TODO LINK pgfId-1002736 in GUID_Partition_Table_Format.rst`
`5.3.2 GPT Header
122 :ref:`TODO LINK pgfId-1002797 in GUID_Partition_Table_Format.rst`
`5.3.3 GPT Partition Entry Array
124 :ref:`TODO LINK pgfId-1347721 in GUID_Partition_Table_Format.rst`
128 <Block%20Transition%20Table%20Layout.htm#pgfId-1002453>`__
:name: block-translation-table-btt-layout-128
:class: Heading-1TOC
`6.1 Block Translation Table (BTT) Background
128 :ref:`TODO LINK pgfId-1351302 in Block_Transition_Table_Layout.rst`
`6.2 Block Translation Table (BTT) Data Structures
129 :ref:`TODO LINK pgfId-1351343 in Block_Transition_Table_Layout.rst`
`6.2.1 BTT Info Block
129 :ref:`TODO LINK pgfId-1351345 in Block_Transition_Table_Layout.rst`
`6.2.2 BTT Map Entry
132 :ref:`TODO LINK pgfId-1351418 in Block_Transition_Table_Layout.rst`
`6.2.3 BTT Flog
133 :ref:`TODO LINK pgfId-1351443 in Block_Transition_Table_Layout.rst`
`6.2.4 BTT Data Area
134 :ref:`TODO LINK pgfId-1351646 in Block_Transition_Table_Layout.rst`
`6.2.5 NVDIMM Label Protocol Address Abstraction Guid
134 :ref:`TODO LINK pgfId-1351652 in Block_Transition_Table_Layout.rst`
`6.3 BTT Theory of Operation
135 :ref:`TODO LINK pgfId-1351663 in Block_Transition_Table_Layout.rst`
`6.3.1 BTT Arenas
135 :ref:`TODO LINK pgfId-1351672 in Block_Transition_Table_Layout.rst`
`6.3.2 Atomicity of Data Blocks in an Arena
136 :ref:`TODO LINK pgfId-1351703 in Block_Transition_Table_Layout.rst`
`6.3.3 Atomicity of BTT Data Structures
137 :ref:`TODO LINK pgfId-1351707 in Block_Transition_Table_Layout.rst`
`6.3.4 Writing the Initial BTT layout
137 :ref:`TODO LINK pgfId-1351718 in Block_Transition_Table_Layout.rst`
`6.3.5 Validating BTT Arenas at start-up
138 :ref:`TODO LINK pgfId-1351728 in Block_Transition_Table_Layout.rst`
`6.3.6 Validating the Flog entries at start-up
139 :ref:`TODO LINK pgfId-1351755 in Block_Transition_Table_Layout.rst`
`6.3.7 Read Path
140 :ref:`TODO LINK pgfId-1351766 in Block_Transition_Table_Layout.rst`
`6.3.8 Write Path
141 :ref:`TODO LINK pgfId-1351789 in Block_Transition_Table_Layout.rst`
143 <Services%20Boot%20Services.htm#pgfId-1003159>`__
:name: services----boot-services-143
:class: Heading-1TOC
`7.1 Event, Timer, and Task Priority Services
144 :ref:`TODO LINK pgfId-1003217 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.CreateEvent()
148 :ref:`TODO LINK pgfId-1003699 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.CreateEventEx()
152 :ref:`TODO LINK pgfId-1003849 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.CloseEvent()
156 :ref:`TODO LINK pgfId-1003950 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.SignalEvent()
157 :ref:`TODO LINK pgfId-1003987 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.WaitForEvent()
158 :ref:`TODO LINK pgfId-1004042 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.CheckEvent()
159 :ref:`TODO LINK pgfId-1004102 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.SetTimer()
160 :ref:`TODO LINK pgfId-1004145 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.RaiseTPL()
161 :ref:`TODO LINK pgfId-1004209 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.RestoreTPL()
162 :ref:`TODO LINK pgfId-1004292 in Services_Boot_Services.rst`
`7.2 Memory Allocation Services
163 :ref:`TODO LINK pgfId-1004355 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.AllocatePages()
165 :ref:`TODO LINK pgfId-1004616 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.FreePages()
168 :ref:`TODO LINK pgfId-1004737 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.GetMemoryMap()
169 :ref:`TODO LINK pgfId-1004788 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.AllocatePool()
173 :ref:`TODO LINK pgfId-1004908 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.FreePool()
174 :ref:`TODO LINK pgfId-1004960 in Services_Boot_Services.rst`
`7.3 Protocol Handler Services
175 :ref:`TODO LINK pgfId-1005003 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.InstallProtocolInterface()
179 :ref:`TODO LINK pgfId-1005204 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.UninstallProtocolInterface()
182 :ref:`TODO LINK pgfId-1005299 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.ReinstallProtocolInterface()
183 :ref:`TODO LINK pgfId-1005372 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.RegisterProtocolNotify()
185 :ref:`TODO LINK pgfId-1005447 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.LocateHandle()
186 :ref:`TODO LINK pgfId-1005508 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.HandleProtocol()
188 :ref:`TODO LINK pgfId-1005600 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.LocateDevicePath()
190 :ref:`TODO LINK pgfId-1005672 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.OpenProtocol()
191 :ref:`TODO LINK pgfId-1005728 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.CloseProtocol()
199 :ref:`TODO LINK pgfId-1006013 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.OpenProtocolInformation()
201 :ref:`TODO LINK pgfId-1006104 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.ConnectController()
202 :ref:`TODO LINK pgfId-1006163 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.DisconnectController()
207 :ref:`TODO LINK pgfId-1006330 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.ProtocolsPerHandle()
209 :ref:`TODO LINK pgfId-1006428 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.LocateHandleBuffer()
210 :ref:`TODO LINK pgfId-1006496 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.LocateProtocol()
213 :ref:`TODO LINK pgfId-1006649 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.InstallMultipleProtocolInterfaces()
214 :ref:`TODO LINK pgfId-1006697 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.UninstallMultipleProtocolInterfaces()
215 :ref:`TODO LINK pgfId-1006740 in Services_Boot_Services.rst`
`7.4 Image Services
216 :ref:`TODO LINK pgfId-1355351 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.LoadImage()
217 :ref:`TODO LINK pgfId-1006932 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.StartImage()
220 :ref:`TODO LINK pgfId-1007041 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.UnloadImage()
221 :ref:`TODO LINK pgfId-1007092 in Services_Boot_Services.rst`
`EFI_IMAGE_ENTRY_POINT
222 :ref:`TODO LINK pgfId-1007144 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.Exit()
223 :ref:`TODO LINK pgfId-1007196 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.ExitBootServices()
225 :ref:`TODO LINK pgfId-1007244 in Services_Boot_Services.rst`
`7.5 Miscellaneous Boot Services
226 :ref:`TODO LINK pgfId-1007300 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.SetWatchdogTimer()
227 :ref:`TODO LINK pgfId-1007381 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.Stall()
228 :ref:`TODO LINK pgfId-1007445 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.CopyMem()
228 :ref:`TODO LINK pgfId-1007483 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.SetMem()
229 :ref:`TODO LINK pgfId-1007519 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.GetNextMonotonicCount()
230 :ref:`TODO LINK pgfId-1007549 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.InstallConfigurationTable()
231 :ref:`TODO LINK pgfId-1007590 in Services_Boot_Services.rst`
`EFI_BOOT_SERVICES.CalculateCrc32()
232 :ref:`TODO LINK pgfId-1007644 in Services_Boot_Services.rst`
233 <Services%20Runtime%20Services.htm#pgfId-1007700>`__
:name: services----runtime-services-233
:class: Heading-1TOC
`8.1 Runtime Services Rules and Restrictions
233 :ref:`TODO LINK pgfId-1007741 in Services_Runtime_Services.rst`
`8.1.1 Exception for Machine Check, INIT, and NMI
235 :ref:`TODO LINK pgfId-1343055 in Services_Runtime_Services.rst`
`8.2 Variable Services
236 :ref:`TODO LINK pgfId-1007829 in Services_Runtime_Services.rst`
`GetVariable()
236 :ref:`TODO LINK pgfId-1356526 in Services_Runtime_Services.rst`
`GetNextVariableName()
239 :ref:`TODO LINK pgfId-1356648 in Services_Runtime_Services.rst`
`SetVariable()
241 :ref:`TODO LINK pgfId-1356722 in Services_Runtime_Services.rst`
`QueryVariableInfo()
247 :ref:`TODO LINK pgfId-1008148 in Services_Runtime_Services.rst`
`8.2.1 Using the EFI_VARIABLE_AUTHENTICATION_3 descriptor
249 :ref:`TODO LINK pgfId-1348916 in Services_Runtime_Services.rst`
`8.2.2 Using the EFI_VARIABLE_AUTHENTICATION_2 descriptor
252 :ref:`TODO LINK pgfId-1357415 in Services_Runtime_Services.rst`
`8.2.3 Using the EFI_VARIABLE_AUTHENTICATION descriptor
255 :ref:`TODO LINK pgfId-1357024 in Services_Runtime_Services.rst`
`8.2.4 Hardware Error Record Persistence
256 :ref:`TODO LINK pgfId-1343201 in Services_Runtime_Services.rst`
`8.3 Time Services
257 :ref:`TODO LINK pgfId-1008194 in Services_Runtime_Services.rst`
`GetTime()
257 :ref:`TODO LINK pgfId-1008257 in Services_Runtime_Services.rst`
`SetTime()
261 :ref:`TODO LINK pgfId-1008367 in Services_Runtime_Services.rst`
`GetWakeupTime()
262 :ref:`TODO LINK pgfId-1008418 in Services_Runtime_Services.rst`
`SetWakeupTime()
263 :ref:`TODO LINK pgfId-1008484 in Services_Runtime_Services.rst`
`8.4 Virtual Memory Services
264 :ref:`TODO LINK pgfId-1008539 in Services_Runtime_Services.rst`
`SetVirtualAddressMap()
265 :ref:`TODO LINK pgfId-1008595 in Services_Runtime_Services.rst`
`ConvertPointer()
266 :ref:`TODO LINK pgfId-1008665 in Services_Runtime_Services.rst`
`8.5 Miscellaneous Runtime Services
267 :ref:`TODO LINK pgfId-1008727 in Services_Runtime_Services.rst`
`8.5.1 Reset System
268 :ref:`TODO LINK pgfId-1008773 in Services_Runtime_Services.rst`
`ResetSystem()
268 :ref:`TODO LINK pgfId-1008781 in Services_Runtime_Services.rst`
`8.5.2 Get Next High Monotonic Count
269 :ref:`TODO LINK pgfId-1008821 in Services_Runtime_Services.rst`
`GetNextHighMonotonicCount()
269 :ref:`TODO LINK pgfId-1008829 in Services_Runtime_Services.rst`
`8.5.3 Update Capsule
271 :ref:`TODO LINK pgfId-1008877 in Services_Runtime_Services.rst`
`UpdateCapsule()
271 :ref:`TODO LINK pgfId-1008888 in Services_Runtime_Services.rst`
`EFI_MEMORY_RANGE_CAPSULE_GUID
278 :ref:`TODO LINK pgfId-1364204 in Services_Runtime_Services.rst`
`QueryCapsuleCapabilities()
279 :ref:`TODO LINK pgfId-1009028 in Services_Runtime_Services.rst`
`8.5.4 Exchanging information between the OS and Firmware
280 :ref:`TODO LINK pgfId-1351325 in Services_Runtime_Services.rst`
`8.5.5 Delivery of Capsules via file on Mass Storage device
282 :ref:`TODO LINK pgfId-1352681 in Services_Runtime_Services.rst`
`8.5.6 UEFI variable reporting on the Success or any Errors
encountered in processing of capsules after restart
283 :ref:`TODO LINK pgfId-1352690 in Services_Runtime_Services.rst`
288 <Protocols%20EFI%20Loaded%20Image.htm#pgfId-1009079>`__
:name: protocols----efi-loaded-image-288
:class: Heading-1TOC
`9.1 EFI Loaded Image Protocol
288 :ref:`TODO LINK pgfId-1009094 in Protocols_EFI_Loaded_Image.rst`
`EFI_LOADED_IMAGE_PROTOCOL
288 :ref:`TODO LINK pgfId-1342943 in Protocols_EFI_Loaded_Image.rst`
`EFI_LOADED_IMAGE_PROTOCOL.Unload()
289 :ref:`TODO LINK pgfId-1009190 in Protocols_EFI_Loaded_Image.rst`
`9.2 EFI Loaded Image Device Path Protocol
290 :ref:`TODO LINK pgfId-1342965 in Protocols_EFI_Loaded_Image.rst`
`EFI_LOADED_IMAGE_DEVICE_PATH_PROTOCOL
290 :ref:`TODO LINK pgfId-1342971 in Protocols_EFI_Loaded_Image.rst`
291 <Protocols%20Device%20Path%20Protocol.htm#pgfId-1262002>`__
:name: protocols----device-path-protocol-291
:class: Heading-1TOC
`10.1 Device Path Overview
291 :ref:`TODO LINK pgfId-1009247 in Protocols_Device_Path_Protocol.rst`
`10.2 EFI Device Path Protocol
291 :ref:`TODO LINK pgfId-1009264 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_PROTOCOL
291 :ref:`TODO LINK pgfId-1009273 in Protocols_Device_Path_Protocol.rst`
`10.3 Device Path Nodes
292 :ref:`TODO LINK pgfId-1009300 in Protocols_Device_Path_Protocol.rst`
`10.3.1 Generic Device Path Structures
293 :ref:`TODO LINK pgfId-1009325 in Protocols_Device_Path_Protocol.rst`
`10.3.2 Hardware Device Path
294 :ref:`TODO LINK pgfId-1009458 in Protocols_Device_Path_Protocol.rst`
`10.3.3 ACPI Device Path
296 :ref:`TODO LINK pgfId-1009807 in Protocols_Device_Path_Protocol.rst`
`10.3.4 Messaging Device Path
299 :ref:`TODO LINK pgfId-1010040 in Protocols_Device_Path_Protocol.rst`
`10.3.5 Media Device Path
325 :ref:`TODO LINK pgfId-1352757 in Protocols_Device_Path_Protocol.rst`
`10.3.6 BIOS Boot Specification Device Path
330 :ref:`TODO LINK pgfId-1376904 in Protocols_Device_Path_Protocol.rst`
`10.4 Device Path Generation Rules
331 :ref:`TODO LINK pgfId-1344837 in Protocols_Device_Path_Protocol.rst`
`10.4.1 Housekeeping Rules
331 :ref:`TODO LINK pgfId-1012528 in Protocols_Device_Path_Protocol.rst`
`10.4.2 Rules with ACPI \_HID and \_UID
332 :ref:`TODO LINK pgfId-1012540 in Protocols_Device_Path_Protocol.rst`
`10.4.3 Rules with ACPI \_ADR
332 :ref:`TODO LINK pgfId-1012588 in Protocols_Device_Path_Protocol.rst`
`10.4.4 Hardware vs. Messaging Device Path Rules
333 :ref:`TODO LINK pgfId-1260022 in Protocols_Device_Path_Protocol.rst`
`10.4.5 Media Device Path Rules
333 :ref:`TODO LINK pgfId-1012659 in Protocols_Device_Path_Protocol.rst`
`10.4.6 Other Rules
334 :ref:`TODO LINK pgfId-1012681 in Protocols_Device_Path_Protocol.rst`
`10.5 Device Path Utilities Protocol
334 :ref:`TODO LINK pgfId-1343455 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_UTILITIES_PROTOCOL
334 :ref:`TODO LINK pgfId-1343460 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_UTILITIES_PROTOCOL.GetDevicePathSize()
335 :ref:`TODO LINK pgfId-1343498 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_UTILITIES_PROTOCOL.DuplicateDevicePath()
335 :ref:`TODO LINK pgfId-1343519 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_UTILITIES_PROTOCOL.AppendDevicePath()
336 :ref:`TODO LINK pgfId-1343542 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_UTILITIES_PROTOCOL.AppendDeviceNode()
337 :ref:`TODO LINK pgfId-1343568 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_UTILITIES_PROTOCOL.AppendDevicePathInstance()
337 :ref:`TODO LINK pgfId-1343592 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_UTILITIES_PROTOCOL.GetNextDevicePathInstance()
338 :ref:`TODO LINK pgfId-1343618 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_UTILITIES_PROTOCOL.CreateDeviceNode()
339 :ref:`TODO LINK pgfId-1343646 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_UTILITIES_PROTOCOL.IsDevicePathMultiInstance()
340 :ref:`TODO LINK pgfId-1346006 in Protocols_Device_Path_Protocol.rst`
`10.6 EFI Device Path Display Format Overview
340 :ref:`TODO LINK pgfId-1012693 in Protocols_Device_Path_Protocol.rst`
`10.6.1 Design Discussion
341 :ref:`TODO LINK pgfId-1012704 in Protocols_Device_Path_Protocol.rst`
`10.6.2 Device Path to Text Protocol
356 :ref:`TODO LINK pgfId-1342785 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_TO_TEXT_PROTOCOL
356 :ref:`TODO LINK pgfId-1013720 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_TO_TEXT_PROTOCOL.ConvertDeviceNodeToText()
357 :ref:`TODO LINK pgfId-1013746 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_TO_TEXT_PROTOCOL.ConvertDevicePathToText()
358 :ref:`TODO LINK pgfId-1013777 in Protocols_Device_Path_Protocol.rst`
`10.6.3 Device Path from Text Protocol
358 :ref:`TODO LINK pgfId-1342795 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_FROM_TEXT_PROTOCOL
358 :ref:`TODO LINK pgfId-1013808 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_FROM_TEXT_PROTOCOL.ConvertTextToDeviceNode()
359 :ref:`TODO LINK pgfId-1013833 in Protocols_Device_Path_Protocol.rst`
`EFI_DEVICE_PATH_FROM_TEXT_PROTOCOL.ConvertTextToDevicePath()
360 :ref:`TODO LINK pgfId-1013858 in Protocols_Device_Path_Protocol.rst`
361 <Protocols%20UEFI%20Driver%20Model.htm#pgfId-1013888>`__
:name: protocols----uefi-driver-model-361
:class: Heading-1TOC
`11.1 EFI Driver Binding Protocol
361 :ref:`TODO LINK pgfId-1013904 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_BINDING_PROTOCOL
361 :ref:`TODO LINK pgfId-1013914 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_BINDING_PROTOCOL.Supported()
363 :ref:`TODO LINK pgfId-1013961 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_BINDING_PROTOCOL.Start()
368 :ref:`TODO LINK pgfId-1014202 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_BINDING_PROTOCOL.Stop()
377 :ref:`TODO LINK pgfId-1014571 in Protocols_UEFI_Driver_Model.rst`
`11.2 EFI Platform Driver Override Protocol
381 :ref:`TODO LINK pgfId-1014795 in Protocols_UEFI_Driver_Model.rst`
`EFI_PLATFORM_DRIVER_OVERRIDE_PROTOCOL
381 :ref:`TODO LINK pgfId-1014805 in Protocols_UEFI_Driver_Model.rst`
`EFI_PLATFORM_DRIVER_OVERRIDE_PROTOCOL.GetDriver()
383 :ref:`TODO LINK pgfId-1014856 in Protocols_UEFI_Driver_Model.rst`
`EFI_PLATFORM_DRIVER_OVERRIDE_PROTOCOL.GetDriverPath()
384 :ref:`TODO LINK pgfId-1014907 in Protocols_UEFI_Driver_Model.rst`
`EFI_PLATFORM_DRIVER_OVERRIDE_PROTOCOL.DriverLoaded()
385 :ref:`TODO LINK pgfId-1014968 in Protocols_UEFI_Driver_Model.rst`
`11.3 EFI Bus Specific Driver Override Protocol
386 :ref:`TODO LINK pgfId-1015039 in Protocols_UEFI_Driver_Model.rst`
`EFI_BUS_SPECIFIC_DRIVER_OVERRIDE_PROTOCOL
386 :ref:`TODO LINK pgfId-1015050 in Protocols_UEFI_Driver_Model.rst`
`EFI_BUS_SPECIFIC_DRIVER_OVERRIDE_PROTOCOL.GetDriver()
387 :ref:`TODO LINK pgfId-1015078 in Protocols_UEFI_Driver_Model.rst`
`11.4 EFI Driver Diagnostics Protocol
388 :ref:`TODO LINK pgfId-1015450 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_DIAGNOSTICS2_PROTOCOL
388 :ref:`TODO LINK pgfId-1015461 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_DIAGNOSTICS2_PROTOCOL.RunDiagnostics()
389 :ref:`TODO LINK pgfId-1015491 in Protocols_UEFI_Driver_Model.rst`
`11.5 EFI Component Name Protocol
392 :ref:`TODO LINK pgfId-1350982 in Protocols_UEFI_Driver_Model.rst`
`EFI_COMPONENT_NAME2_PROTOCOL
392 :ref:`TODO LINK pgfId-1351029 in Protocols_UEFI_Driver_Model.rst`
`EFI_COMPONENT_NAME2_PROTOCOL.GetDriverName()
393 :ref:`TODO LINK pgfId-1015654 in Protocols_UEFI_Driver_Model.rst`
`EFI_COMPONENT_NAME2_PROTOCOL.GetControllerName()
394 :ref:`TODO LINK pgfId-1015705 in Protocols_UEFI_Driver_Model.rst`
`11.6 EFI Service Binding Protocol
396 :ref:`TODO LINK pgfId-1015774 in Protocols_UEFI_Driver_Model.rst`
`EFI_SERVICE_BINDING_PROTOCOL
396 :ref:`TODO LINK pgfId-1015779 in Protocols_UEFI_Driver_Model.rst`
`EFI_SERVICE_BINDING_PROTOCOL.CreateChild()
397 :ref:`TODO LINK pgfId-1015812 in Protocols_UEFI_Driver_Model.rst`
`EFI_SERVICE_BINDING_PROTOCOL.DestroyChild()
401 :ref:`TODO LINK pgfId-1015980 in Protocols_UEFI_Driver_Model.rst`
`11.7 EFI Platform to Driver Configuration Protocol
405 :ref:`TODO LINK pgfId-1016162 in Protocols_UEFI_Driver_Model.rst`
`EFI_PLATFORM_TO_DRIVER_CONFIGURATION_PROTOCOL
405 :ref:`TODO LINK pgfId-1016166 in Protocols_UEFI_Driver_Model.rst`
`EFI_PLATFORM_TO_DRIVER_CONFIGURATION_PROTOCOL.Query()
405 :ref:`TODO LINK pgfId-1344473 in Protocols_UEFI_Driver_Model.rst`
`EFI_PLATFORM_TO_DRIVER_CONFIGURATION_PROTOCOL.Response()
407 :ref:`TODO LINK pgfId-1344694 in Protocols_UEFI_Driver_Model.rst`
`11.7.1 DMTF SM CLP ParameterTypeGuid
410 :ref:`TODO LINK pgfId-1016341 in Protocols_UEFI_Driver_Model.rst`
`11.8 EFI Driver Supported EFI Version Protocol
412 :ref:`TODO LINK pgfId-998481 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_SUPPORTED_EFI_VERSION_PROTOCOL
412 :ref:`TODO LINK pgfId-1344572 in Protocols_UEFI_Driver_Model.rst`
`11.9 EFI Driver Family Override Protocol
412 :ref:`TODO LINK pgfId-1345257 in Protocols_UEFI_Driver_Model.rst`
`11.9.1 Overview
412 :ref:`TODO LINK pgfId-1349459 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_FAMILY_OVERRIDE_PROTOCOL
413 :ref:`TODO LINK pgfId-1345342 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_FAMILY_OVERRIDE_PROTOCOL.GetVersion ()
414 :ref:`TODO LINK pgfId-1345190 in Protocols_UEFI_Driver_Model.rst`
`11.10 EFI Driver Health Protocol
414 :ref:`TODO LINK pgfId-1348837 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_HEALTH_PROTOCOL
415 :ref:`TODO LINK pgfId-1348839 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_HEALTH_PROTOCOL.GetHealthStatus()
416 :ref:`TODO LINK pgfId-1348863 in Protocols_UEFI_Driver_Model.rst`
`EFI_DRIVER_HEALTH_PROTOCOL.Repair ()
421 :ref:`TODO LINK pgfId-1348954 in Protocols_UEFI_Driver_Model.rst`
`11.10.1 UEFI Boot Manager Algorithms
422 :ref:`TODO LINK pgfId-1349002 in Protocols_UEFI_Driver_Model.rst`
`11.10.2 UEFI Driver Algorithms
426 :ref:`TODO LINK pgfId-1349148 in Protocols_UEFI_Driver_Model.rst`
`11.11 EFI Adapter Information Protocol
427 :ref:`TODO LINK pgfId-1351532 in Protocols_UEFI_Driver_Model.rst`
`EFI_ADAPTER_INFORMATION_PROTOCOL
427 :ref:`TODO LINK pgfId-1351534 in Protocols_UEFI_Driver_Model.rst`
`EFI_ADAPTER_INFORMATION_PROTOCOL. EFI_ADAPTER_GET_INFO()
428 :ref:`TODO LINK pgfId-1351554 in Protocols_UEFI_Driver_Model.rst`
`EFI_ADAPTER_INFORMATION_PROTOCOL. EFI_ADAPTER_INFO_SET_INFO()
429 :ref:`TODO LINK pgfId-1351603 in Protocols_UEFI_Driver_Model.rst`
`EFI_ADAPTER_INFORMATION_PROTOCOL.
EFI_ADAPTER_INFO_GET_SUPPORTED_TYPES()
430 :ref:`TODO LINK pgfId-1351649 in Protocols_UEFI_Driver_Model.rst`
`11.12 EFI Adapter Information Protocol Information Types
431 :ref:`TODO LINK pgfId-1351776 in Protocols_UEFI_Driver_Model.rst`
`11.12.1 Network Media State
431 :ref:`TODO LINK pgfId-1351777 in Protocols_UEFI_Driver_Model.rst`
`11.12.2 Network Boot
432 :ref:`TODO LINK pgfId-1351794 in Protocols_UEFI_Driver_Model.rst`
`11.12.3 SAN MAC Address
433 :ref:`TODO LINK pgfId-1351910 in Protocols_UEFI_Driver_Model.rst`
`11.12.4 IPV6 Support from UNDI
433 :ref:`TODO LINK pgfId-1352721 in Protocols_UEFI_Driver_Model.rst`
`11.12.5 Network Media Type
434 :ref:`TODO LINK pgfId-1353465 in Protocols_UEFI_Driver_Model.rst`
`11.12.6 Coherent Device Attribute Table (CDAT) Type
434 :ref:`TODO LINK pgfId-1384365 in Protocols_UEFI_Driver_Model.rst`
436 <Protocols%20Console%20Support.htm#pgfId-1016411>`__
:name: protocols----console-support-436
:class: Heading-1TOC
`12.1 Console I/O Protocol
436 :ref:`TODO LINK pgfId-1016417 in Protocols_Console_Support.rst`
`12.1.1 Overview
436 :ref:`TODO LINK pgfId-1348687 in Protocols_Console_Support.rst`
`12.1.2 ConsoleIn Definition
436 :ref:`TODO LINK pgfId-1016452 in Protocols_Console_Support.rst`
`12.2 Simple Text Input Ex Protocol
438 :ref:`TODO LINK pgfId-1346530 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_INPUT_EX_PROTOCOL
439 :ref:`TODO LINK pgfId-1345425 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_INPUT_EX_PROTOCOL.Reset()
439 :ref:`TODO LINK pgfId-1345451 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_INPUT_EX_PROTOCOL.ReadKeyStrokeEx()
440 :ref:`TODO LINK pgfId-1345471 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_INPUT_EX_PROTOCOL.SetState()
443 :ref:`TODO LINK pgfId-1345550 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_INPUT_EX_PROTOCOL.RegisterKeyNotify()
444 :ref:`TODO LINK pgfId-1345978 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_INPUT_EX_PROTOCOL.UnregisterKeyNotify()
445 :ref:`TODO LINK pgfId-1345708 in Protocols_Console_Support.rst`
`12.3 Simple Text Input Protocol
445 :ref:`TODO LINK pgfId-1345418 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_INPUT_PROTOCOL
446 :ref:`TODO LINK pgfId-1016636 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_INPUT_PROTOCOL.Reset()
446 :ref:`TODO LINK pgfId-1016681 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_INPUT_PROTOCOL.ReadKeyStroke()
447 :ref:`TODO LINK pgfId-1016725 in Protocols_Console_Support.rst`
`12.3.1 ConsoleOut or StandardError
448 :ref:`TODO LINK pgfId-1016782 in Protocols_Console_Support.rst`
`12.4 Simple Text Output Protocol
449 :ref:`TODO LINK pgfId-1016801 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL
449 :ref:`TODO LINK pgfId-1016807 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL.Reset()
451 :ref:`TODO LINK pgfId-1016922 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL.OutputString()
451 :ref:`TODO LINK pgfId-1016966 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL.TestString()
454 :ref:`TODO LINK pgfId-1017153 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL.QueryMode()
455 :ref:`TODO LINK pgfId-1017201 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL.SetMode()
456 :ref:`TODO LINK pgfId-1017251 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL.SetAttribute()
457 :ref:`TODO LINK pgfId-1017297 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL.ClearScreen()
458 :ref:`TODO LINK pgfId-1017390 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL.SetCursorPosition()
459 :ref:`TODO LINK pgfId-1017437 in Protocols_Console_Support.rst`
`EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL.EnableCursor()
460 :ref:`TODO LINK pgfId-1017487 in Protocols_Console_Support.rst`
`12.5 Simple Pointer Protocol
460 :ref:`TODO LINK pgfId-1017529 in Protocols_Console_Support.rst`
`EFI_SIMPLE_POINTER_PROTOCOL
461 :ref:`TODO LINK pgfId-1017538 in Protocols_Console_Support.rst`
`EFI_SIMPLE_POINTER_PROTOCOL.Reset()
462 :ref:`TODO LINK pgfId-1017603 in Protocols_Console_Support.rst`
`EFI_SIMPLE_POINTER_PROTOCOL.GetState()
463 :ref:`TODO LINK pgfId-1017644 in Protocols_Console_Support.rst`
`12.6 EFI Simple Pointer Device Paths
464 :ref:`TODO LINK pgfId-1017708 in Protocols_Console_Support.rst`
`12.7 Absolute Pointer Protocol
467 :ref:`TODO LINK pgfId-1344205 in Protocols_Console_Support.rst`
`EFI_ABSOLUTE_POINTER_PROTOCOL
468 :ref:`TODO LINK pgfId-1344225 in Protocols_Console_Support.rst`
`EFI_ABSOLUTE_POINTER_PROTOCOL.Reset()
470 :ref:`TODO LINK pgfId-1347311 in Protocols_Console_Support.rst`
`EFI_ABSOLUTE_POINTER_PROTOCOL.GetState()
470 :ref:`TODO LINK pgfId-1344320 in Protocols_Console_Support.rst`
`12.8 Serial I/O Protocol
472 :ref:`TODO LINK pgfId-1344207 in Protocols_Console_Support.rst`
`EFI_SERIAL_IO_PROTOCOL
472 :ref:`TODO LINK pgfId-1018344 in Protocols_Console_Support.rst`
`12.8.1 Serial Device Identification
476 :ref:`TODO LINK pgfId-1378208 in Protocols_Console_Support.rst`
`12.8.2 Serial Device Type GUIDs
476 :ref:`TODO LINK pgfId-1378286 in Protocols_Console_Support.rst`
`EFI_SERIAL_IO_PROTOCOL.Reset()
477 :ref:`TODO LINK pgfId-1378490 in Protocols_Console_Support.rst`
`EFI_SERIAL_IO_PROTOCOL.SetAttributes()
478 :ref:`TODO LINK pgfId-1018487 in Protocols_Console_Support.rst`
`EFI_SERIAL_IO_PROTOCOL.SetControl()
479 :ref:`TODO LINK pgfId-1018554 in Protocols_Console_Support.rst`
`EFI_SERIAL_IO_PROTOCOL.GetControl()
480 :ref:`TODO LINK pgfId-1018623 in Protocols_Console_Support.rst`
`EFI_SERIAL_IO_PROTOCOL.Write()
481 :ref:`TODO LINK pgfId-1018681 in Protocols_Console_Support.rst`
`EFI_SERIAL_IO_PROTOCOL.Read()
482 :ref:`TODO LINK pgfId-1018728 in Protocols_Console_Support.rst`
`12.9 Graphics Output Protocol
483 :ref:`TODO LINK pgfId-1018772 in Protocols_Console_Support.rst`
`12.9.1 Blt Buffer
484 :ref:`TODO LINK pgfId-1018790 in Protocols_Console_Support.rst`
`EFI_GRAPHICS_OUTPUT_PROTOCOL
485 :ref:`TODO LINK pgfId-1018812 in Protocols_Console_Support.rst`
`EFI_GRAPHICS_OUTPUT_PROTOCOL.QueryMode()
489 :ref:`TODO LINK pgfId-1018895 in Protocols_Console_Support.rst`
`EFI_GRAPHICS_OUTPUT_PROTOCOL.SetMode()
490 :ref:`TODO LINK pgfId-1018946 in Protocols_Console_Support.rst`
`EFI_GRAPHICS_OUTPUT_PROTOCOL.Blt()
491 :ref:`TODO LINK pgfId-1018990 in Protocols_Console_Support.rst`
`EFI_EDID_DISCOVERED_PROTOCOL
493 :ref:`TODO LINK pgfId-1019093 in Protocols_Console_Support.rst`
`EFI_EDID_ACTIVE_PROTOCOL
494 :ref:`TODO LINK pgfId-1019115 in Protocols_Console_Support.rst`
`EFI_EDID_OVERRIDE_PROTOCOL
495 :ref:`TODO LINK pgfId-1019135 in Protocols_Console_Support.rst`
`EFI_EDID_OVERRIDE_PROTOCOL.GetEdid()
495 :ref:`TODO LINK pgfId-1019154 in Protocols_Console_Support.rst`
`12.10 Rules for PCI/AGP Devices
497 :ref:`TODO LINK pgfId-1019268 in Protocols_Console_Support.rst`
500 <Protocols%20Media%20Access.htm#pgfId-1019324>`__
:name: protocols----media-access-500
:class: Heading-1TOC
`13.1 Load File Protocol
500 :ref:`TODO LINK pgfId-1019334 in Protocols_Media_Access.rst`
`EFI_LOAD_FILE_PROTOCOL
500 :ref:`TODO LINK pgfId-1019340 in Protocols_Media_Access.rst`
`EFI_LOAD_FILE_PROTOCOL.LoadFile()
500 :ref:`TODO LINK pgfId-1019372 in Protocols_Media_Access.rst`
`13.2 Load File 2 Protocol
502 :ref:`TODO LINK pgfId-1345075 in Protocols_Media_Access.rst`
`EFI_LOAD_FILE2_PROTOCOL
502 :ref:`TODO LINK pgfId-1348737 in Protocols_Media_Access.rst`
`EFI_LOAD_FILE2_PROTOCOL.LoadFile()
503 :ref:`TODO LINK pgfId-1345108 in Protocols_Media_Access.rst`
`13.3 File System Format
504 :ref:`TODO LINK pgfId-1345080 in Protocols_Media_Access.rst`
`13.3.1 System Partition
504 :ref:`TODO LINK pgfId-1019485 in Protocols_Media_Access.rst`
`13.3.2 Partition Discovery
507 :ref:`TODO LINK pgfId-1019588 in Protocols_Media_Access.rst`
`13.3.3 Number and Location of System Partitions
508 :ref:`TODO LINK pgfId-1019667 in Protocols_Media_Access.rst`
`13.3.4 Media Formats
509 :ref:`TODO LINK pgfId-1344983 in Protocols_Media_Access.rst`
`13.4 Simple File System Protocol
510 :ref:`TODO LINK pgfId-1019760 in Protocols_Media_Access.rst`
`EFI_SIMPLE_FILE_SYSTEM_PROTOCOL
510 :ref:`TODO LINK pgfId-1019770 in Protocols_Media_Access.rst`
`EFI_SIMPLE_FILE SYSTEM_PROTOCOL.OpenVolume()
511 :ref:`TODO LINK pgfId-1019816 in Protocols_Media_Access.rst`
`13.5 File Protocol
512 :ref:`TODO LINK pgfId-1019882 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL
512 :ref:`TODO LINK pgfId-1019890 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.Open()
514 :ref:`TODO LINK pgfId-1019983 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.Close()
516 :ref:`TODO LINK pgfId-1020089 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.Delete()
516 :ref:`TODO LINK pgfId-1020125 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.Read()
517 :ref:`TODO LINK pgfId-1020165 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.Write()
518 :ref:`TODO LINK pgfId-1020234 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.OpenEx()
519 :ref:`TODO LINK pgfId-1354609 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.ReadEx()
521 :ref:`TODO LINK pgfId-1354692 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.WriteEx()
522 :ref:`TODO LINK pgfId-1354060 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.SetPosition()
525 :ref:`TODO LINK pgfId-1020306 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.GetPosition()
526 :ref:`TODO LINK pgfId-1020353 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.GetInfo()
527 :ref:`TODO LINK pgfId-1020399 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.SetInfo()
528 :ref:`TODO LINK pgfId-1020474 in Protocols_Media_Access.rst`
`EFI_FILE_PROTOCOL.Flush()
529 :ref:`TODO LINK pgfId-1020582 in Protocols_Media_Access.rst`
`EFI_FILE_INFO
530 :ref:`TODO LINK pgfId-1020645 in Protocols_Media_Access.rst`
`EFI_FILE_SYSTEM_INFO
531 :ref:`TODO LINK pgfId-1020716 in Protocols_Media_Access.rst`
`EFI_FILE_SYSTEM_VOLUME_LABEL
532 :ref:`TODO LINK pgfId-1020760 in Protocols_Media_Access.rst`
`13.6 Tape Boot Support
533 :ref:`TODO LINK pgfId-1020794 in Protocols_Media_Access.rst`
`13.6.1 Tape I/O Support
533 :ref:`TODO LINK pgfId-1020797 in Protocols_Media_Access.rst`
`13.6.2 Tape I/O Protocol
533 :ref:`TODO LINK pgfId-1020806 in Protocols_Media_Access.rst`
`EFI_TAPE_IO_PROTOCOL
533 :ref:`TODO LINK pgfId-1020813 in Protocols_Media_Access.rst`
`EFI_TAPE_IO_PROTOCOL.TapeRead()
535 :ref:`TODO LINK pgfId-1020847 in Protocols_Media_Access.rst`
`EFI_TAPE_IO_PROTOCOL.TapeWrite()
536 :ref:`TODO LINK pgfId-1020913 in Protocols_Media_Access.rst`
`EFI_TAPE_IO_PROTOCOL.TapeRewind()
537 :ref:`TODO LINK pgfId-1020984 in Protocols_Media_Access.rst`
`EFI_TAPE_IO_PROTOCOL.TapeSpace()
538 :ref:`TODO LINK pgfId-1021030 in Protocols_Media_Access.rst`
`EFI_TAPE_IO_PROTOCOL.TapeWriteFM()
539 :ref:`TODO LINK pgfId-1021107 in Protocols_Media_Access.rst`
`EFI_TAPE_IO_PROTOCOL.TapeReset()
540 :ref:`TODO LINK pgfId-1021160 in Protocols_Media_Access.rst`
`13.6.3 Tape Header Format
541 :ref:`TODO LINK pgfId-1021206 in Protocols_Media_Access.rst`
`13.7 Disk I/O Protocol
542 :ref:`TODO LINK pgfId-1021356 in Protocols_Media_Access.rst`
`EFI_DISK_IO_PROTOCOL
543 :ref:`TODO LINK pgfId-1021364 in Protocols_Media_Access.rst`
`EFI_DISK_IO_PROTOCOL.ReadDisk()
544 :ref:`TODO LINK pgfId-1021419 in Protocols_Media_Access.rst`
`EFI_DISK_IO_PROTOCOL.WriteDisk()
545 :ref:`TODO LINK pgfId-1021478 in Protocols_Media_Access.rst`
`13.8 Disk I/O 2 Protocol
546 :ref:`TODO LINK pgfId-1355933 in Protocols_Media_Access.rst`
`EFI_DISK_IO2_PROTOCOL
546 :ref:`TODO LINK pgfId-1355015 in Protocols_Media_Access.rst`
`EFI_DISK_IO2_PROTOCOL.Cancel()
547 :ref:`TODO LINK pgfId-1355042 in Protocols_Media_Access.rst`
`EFI_DISK_IO2_PROTOCOL.ReadDiskEx()
548 :ref:`TODO LINK pgfId-1355064 in Protocols_Media_Access.rst`
`EFI_DISK_IO2_PROTOCOL.WriteDiskEx()
549 :ref:`TODO LINK pgfId-1355121 in Protocols_Media_Access.rst`
`EFI_DISK_IO2_PROTOCOL.FlushDiskEx()
551 :ref:`TODO LINK pgfId-1355177 in Protocols_Media_Access.rst`
`13.9 Block I/O Protocol
552 :ref:`TODO LINK pgfId-1021533 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_PROTOCOL
552 :ref:`TODO LINK pgfId-1021548 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_PROTOCOL.Reset()
556 :ref:`TODO LINK pgfId-1021656 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_PROTOCOL.ReadBlocks()
556 :ref:`TODO LINK pgfId-1021700 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_PROTOCOL.WriteBlocks()
558 :ref:`TODO LINK pgfId-1021770 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_PROTOCOL.FlushBlocks()
559 :ref:`TODO LINK pgfId-1021847 in Protocols_Media_Access.rst`
`13.10 Block I/O 2 Protocol
559 :ref:`TODO LINK pgfId-1350432 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO2_PROTOCOL
560 :ref:`TODO LINK pgfId-1350437 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO2_PROTOCOL.Reset()
560 :ref:`TODO LINK pgfId-1350467 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO2_PROTOCOL.ReadBlocksEx()
561 :ref:`TODO LINK pgfId-1350502 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO2_PROTOCOL.WriteBlocksEx()
563 :ref:`TODO LINK pgfId-1352712 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO2_PROTOCOL.FlushBlocksEx()
565 :ref:`TODO LINK pgfId-1350636 in Protocols_Media_Access.rst`
`13.11 Inline Cryptographic Interface Protocol
566 :ref:`TODO LINK pgfId-1357341 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_CRYPTO_PROTOCOL
566 :ref:`TODO LINK pgfId-1357342 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_CRYPTO_PROTOCOL.Reset()
570 :ref:`TODO LINK pgfId-1357456 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_CRYPTO_PROTOCOL.GetCapabilities()
571 :ref:`TODO LINK pgfId-1360829 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_CRYPTO_PROTOCOL.SetConfiguration()
572 :ref:`TODO LINK pgfId-1360881 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_CRYPTO_PROTOCOL.GetConfiguration()
574 :ref:`TODO LINK pgfId-1360953 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_CRYPTO_PROTOCOL.ReadExtended()
575 :ref:`TODO LINK pgfId-1361029 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_CRYPTO_PROTOCOL.WriteExtended()
577 :ref:`TODO LINK pgfId-1361132 in Protocols_Media_Access.rst`
`EFI_BLOCK_IO_CRYPTO_PROTOCOL.FlushBlocks()
579 :ref:`TODO LINK pgfId-1361223 in Protocols_Media_Access.rst`
`13.12 Erase Block Protocol
580 :ref:`TODO LINK pgfId-1365768 in Protocols_Media_Access.rst`
`EFI_ERASE_BLOCK_PROTOCOL
580 :ref:`TODO LINK pgfId-1365769 in Protocols_Media_Access.rst`
`EFI_ERASE_BLOCK_PROTOCOL.EraseBlocks()
580 :ref:`TODO LINK pgfId-1365793 in Protocols_Media_Access.rst`
`13.13 ATA Pass Thru Protocol
582 :ref:`TODO LINK pgfId-1346220 in Protocols_Media_Access.rst`
`EFI_ATA_PASS_THRU_PROTOCOL
582 :ref:`TODO LINK pgfId-1348741 in Protocols_Media_Access.rst`
`EFI_ATA_PASS_THRU_PROTOCOL.PassThru()
586 :ref:`TODO LINK pgfId-1346324 in Protocols_Media_Access.rst`
`EFI_ATA_PASS_THRU_PROTOCOL.GetNextPort()
592 :ref:`TODO LINK pgfId-1346515 in Protocols_Media_Access.rst`
`EFI_ATA_PASS_THRU_PROTOCOL.GetNextDevice()
593 :ref:`TODO LINK pgfId-1346552 in Protocols_Media_Access.rst`
`EFI_ATA_PASS_THRU_PROTOCOL.BuildDevicePath()
595 :ref:`TODO LINK pgfId-1346592 in Protocols_Media_Access.rst`
`EFI_ATA_PASS_THRU_PROTOCOL.GetDevice()
596 :ref:`TODO LINK pgfId-1346637 in Protocols_Media_Access.rst`
`EFI_ATA_PASS_THRU_PROTOCOL.ResetPort()
597 :ref:`TODO LINK pgfId-1346693 in Protocols_Media_Access.rst`
`EFI_ATA_PASS_THRU_PROTOCOL.ResetDevice()
598 :ref:`TODO LINK pgfId-1346732 in Protocols_Media_Access.rst`
`13.14 Storage Security Command Protocol
599 :ref:`TODO LINK pgfId-1351396 in Protocols_Media_Access.rst`
`EFI_STORAGE_SECURITY_COMMAND_PROTOCOL
600 :ref:`TODO LINK pgfId-1356532 in Protocols_Media_Access.rst`
`EFI_STORAGE_SECURITY_COMMAND_PROTOCOL.ReceiveData()
601 :ref:`TODO LINK pgfId-1351420 in Protocols_Media_Access.rst`
`EFI_STORAGE_SECURITY_COMMAND_PROTOCOL.SendData()
603 :ref:`TODO LINK pgfId-1351505 in Protocols_Media_Access.rst`
`13.15 NVM Express Pass Through Protocol
605 :ref:`TODO LINK pgfId-1357568 in Protocols_Media_Access.rst`
`EFI_NVM_EXPRESS_PASS_THRU_PROTOCOL
605 :ref:`TODO LINK pgfId-1358110 in Protocols_Media_Access.rst`
`EFI_NVM_EXPRESS_PASS_THRU_PROTOCOL.PassThru()
608 :ref:`TODO LINK pgfId-1357644 in Protocols_Media_Access.rst`
`EFI_NVM_EXPRESS_PASS_THRU_PROTOCOL.GetNextNamespace()
612 :ref:`TODO LINK pgfId-1357807 in Protocols_Media_Access.rst`
`EFI_NVM_EXPRESS_PASS_THRU_PROTOCOL.BuildDevicePath()
613 :ref:`TODO LINK pgfId-1357860 in Protocols_Media_Access.rst`
`EFI_NVM_EXPRESS_PASS_THRU_PROTOCOL.GetNamespace()
614 :ref:`TODO LINK pgfId-1357907 in Protocols_Media_Access.rst`
`13.16 SD MMC Pass Thru Protocol
615 :ref:`TODO LINK pgfId-1363110 in Protocols_Media_Access.rst`
`EFI_SD_MMC_PASS_THRU_PROTOCOL
615 :ref:`TODO LINK pgfId-1363111 in Protocols_Media_Access.rst`
`EFI_SD_MMC_PASS_THRU_PROTOCOL.PassThru()
616 :ref:`TODO LINK pgfId-1363134 in Protocols_Media_Access.rst`
`EFI_SD_MMC_PASS_THRU_PROTOCOL.GetNextSlot()
619 :ref:`TODO LINK pgfId-1363251 in Protocols_Media_Access.rst`
`EFI_SD_MMC_PASS_THRU_PROTOCOL.BuildDevicePath()
620 :ref:`TODO LINK pgfId-1363289 in Protocols_Media_Access.rst`
`EFI_SD_MMC_PASS_THRU_PROTOCOL.GetSlotNumber()
621 :ref:`TODO LINK pgfId-1363329 in Protocols_Media_Access.rst`
`EFI_SD_MMC_PASS_THRU_PROTOCOL.ResetDevice()
621 :ref:`TODO LINK pgfId-1363369 in Protocols_Media_Access.rst`
`13.17 RAM Disk Protocol
623 :ref:`TODO LINK pgfId-1365184 in Protocols_Media_Access.rst`
`EFI_RAM_DISK_PROTOCOL
623 :ref:`TODO LINK pgfId-1365185 in Protocols_Media_Access.rst`
`EFI_RAM_DISK_PROTOCOL.Register()
623 :ref:`TODO LINK pgfId-1365213 in Protocols_Media_Access.rst`
`EFI_RAM_DISK_PROTOCOL.Unregister()
625 :ref:`TODO LINK pgfId-1365264 in Protocols_Media_Access.rst`
`13.18 Partition Information Protocol
626 :ref:`TODO LINK pgfId-1351374 in Protocols_Media_Access.rst`
`13.19 NVDIMM Label Protocol
628 :ref:`TODO LINK pgfId-1368332 in Protocols_Media_Access.rst`
`EFI_NVDIMM_LABEL_PROTOCOL.LabelStorageInformation()
628 :ref:`TODO LINK pgfId-1368352 in Protocols_Media_Access.rst`
`EFI_NVDIMM_LABEL_PROTOCOL.LabelStorageRead()
629 :ref:`TODO LINK pgfId-1368389 in Protocols_Media_Access.rst`
`EFI_NVDIMM_LABEL_PROTOCOL.LabelStorageWrite()
630 :ref:`TODO LINK pgfId-1368432 in Protocols_Media_Access.rst`
`13.20 EFI UFS Device Config Protocol
645 :ref:`TODO LINK pgfId-1370807 in Protocols_Media_Access.rst`
`EFI_UFS_DEVICE_CONFIG_PROTOCOL
645 :ref:`TODO LINK pgfId-1370808 in Protocols_Media_Access.rst`
`EFI_UFS_DEVICE_CONFIG_PROTOCOL.RwUfsDescriptor()
646 :ref:`TODO LINK pgfId-1370835 in Protocols_Media_Access.rst`
`EFI_UFS_DEVICE_CONFIG_PROTOCOL.RwUfsFlag()
647 :ref:`TODO LINK pgfId-1370883 in Protocols_Media_Access.rst`
`EFI_UFS_DEVICE_CONFIG_PROTOCOL.RwUfsAttribute()
647 :ref:`TODO LINK pgfId-1370924 in Protocols_Media_Access.rst`
649 <Protocols%20PCI%20Bus%20Support.htm#pgfId-1026370>`__
:name: protocols----pci-bus-support-649
:class: Heading-1TOC
`14.1 PCI Root Bridge I/O Support
649 :ref:`TODO LINK pgfId-1026371 in Protocols_PCI_Bus_Support.rst`
`14.1.1 PCI Root Bridge I/O Overview
649 :ref:`TODO LINK pgfId-1026392 in Protocols_PCI_Bus_Support.rst`
`14.2 PCI Root Bridge I/O Protocol
654 :ref:`TODO LINK pgfId-1026498 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL
654 :ref:`TODO LINK pgfId-1026510 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.PollMem()
661 :ref:`TODO LINK pgfId-1026809 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.PollIo()
662 :ref:`TODO LINK pgfId-1026883 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.Mem.Read()
EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.Mem.Write()
664 :ref:`TODO LINK pgfId-1026956 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.Io.Read()
EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.Io.Write()
665 :ref:`TODO LINK pgfId-1027027 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.Pci.Read()
EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.Pci.Write()
666 :ref:`TODO LINK pgfId-1027098 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.CopyMem()
668 :ref:`TODO LINK pgfId-1027234 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.Map()
670 :ref:`TODO LINK pgfId-1027298 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.Unmap()
671 :ref:`TODO LINK pgfId-1027400 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.AllocateBuffer()
672 :ref:`TODO LINK pgfId-1027453 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.FreeBuffer()
674 :ref:`TODO LINK pgfId-1027524 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.Flush()
674 :ref:`TODO LINK pgfId-1027575 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.GetAttributes()
675 :ref:`TODO LINK pgfId-1027614 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.SetAttributes()
676 :ref:`TODO LINK pgfId-1027670 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_ROOT_BRIDGE_IO_PROTOCOL.Configuration()
678 :ref:`TODO LINK pgfId-1027746 in Protocols_PCI_Bus_Support.rst`
`14.2.1 PCI Root Bridge Device Paths
680 :ref:`TODO LINK pgfId-1027933 in Protocols_PCI_Bus_Support.rst`
`14.3 PCI Driver Model
683 :ref:`TODO LINK pgfId-1028472 in Protocols_PCI_Bus_Support.rst`
`14.3.1 PCI Driver Initialization
683 :ref:`TODO LINK pgfId-1028489 in Protocols_PCI_Bus_Support.rst`
`14.3.2 PCI Bus Drivers
685 :ref:`TODO LINK pgfId-1346925 in Protocols_PCI_Bus_Support.rst`
`14.3.3 PCI Device Drivers
690 :ref:`TODO LINK pgfId-1028704 in Protocols_PCI_Bus_Support.rst`
`14.4 EFI PCI I/O Protocol
691 :ref:`TODO LINK pgfId-1028757 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL
692 :ref:`TODO LINK pgfId-1028778 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.PollMem()
701 :ref:`TODO LINK pgfId-1029125 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.PollIo()
703 :ref:`TODO LINK pgfId-1029216 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.Mem.Read()
EFI_PCI_IO_PROTOCOL.Mem.Write()
704 :ref:`TODO LINK pgfId-1029306 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.Io.Read()
EFI_PCI_IO_PROTOCOL.Io.Write()
706 :ref:`TODO LINK pgfId-1029393 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.Pci.Read()
EFI_PCI_IO_PROTOCOL.Pci.Write()
708 :ref:`TODO LINK pgfId-1029480 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.CopyMem()
709 :ref:`TODO LINK pgfId-1029557 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.Map()
711 :ref:`TODO LINK pgfId-1029653 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.Unmap()
713 :ref:`TODO LINK pgfId-1029758 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.AllocateBuffer()
713 :ref:`TODO LINK pgfId-1029807 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.FreeBuffer()
715 :ref:`TODO LINK pgfId-1029881 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.Flush()
716 :ref:`TODO LINK pgfId-1029932 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.GetLocation()
717 :ref:`TODO LINK pgfId-1029971 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.Attributes()
718 :ref:`TODO LINK pgfId-1030031 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.GetBarAttributes()
720 :ref:`TODO LINK pgfId-1030136 in Protocols_PCI_Bus_Support.rst`
`EFI_PCI_IO_PROTOCOL.SetBarAttributes()
723 :ref:`TODO LINK pgfId-1030354 in Protocols_PCI_Bus_Support.rst`
`14.4.1 PCI Device Paths
724 :ref:`TODO LINK pgfId-1030418 in Protocols_PCI_Bus_Support.rst`
`14.4.2 PCI Option ROMs
726 :ref:`TODO LINK pgfId-1350185 in Protocols_PCI_Bus_Support.rst`
`14.4.3 Nonvolatile Storage
737 :ref:`TODO LINK pgfId-1031322 in Protocols_PCI_Bus_Support.rst`
`14.4.4 PCI Hot-Plug Events
737 :ref:`TODO LINK pgfId-1031332 in Protocols_PCI_Bus_Support.rst`
738 <Protocols%20SCSI%20Driver%20Models%20and%20Bus%20Support.htm#pgfId-1031350>`__
:name: protocols----scsi-driver-models-and-bus-support-738
:class: Heading-1TOC
`15.1 SCSI Driver Model Overview
738 :ref:`TODO LINK pgfId-1031355 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.2 SCSI Bus Drivers
738 :ref:`TODO LINK pgfId-1031366 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.2.1 Driver Binding Protocol for SCSI Bus Drivers
739 :ref:`TODO LINK pgfId-1031386 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.2.2 SCSI Enumeration
740 :ref:`TODO LINK pgfId-1031424 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.3 SCSI Device Drivers
740 :ref:`TODO LINK pgfId-1031432 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.3.1 Driver Binding Protocol for SCSI Device Drivers
740 :ref:`TODO LINK pgfId-1031440 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.4 EFI SCSI I/O Protocol
740 :ref:`TODO LINK pgfId-1031451 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_SCSI_IO_PROTOCOL
741 :ref:`TODO LINK pgfId-1031461 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_SCSI_IO_PROTOCOL.GetDeviceType()
742 :ref:`TODO LINK pgfId-1031508 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_SCSI_IO_PROTOCOL.GetDeviceLocation()
743 :ref:`TODO LINK pgfId-1031571 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_SCSI_IO_PROTOCOL.ResetBus()
744 :ref:`TODO LINK pgfId-1342536 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_SCSI_IO_PROTOCOL.ResetDevice()
745 :ref:`TODO LINK pgfId-1031654 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_SCSI_IO_PROTOCOL.ExecuteScsiCommand()
746 :ref:`TODO LINK pgfId-1031697 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.5 SCSI Device Paths
750 :ref:`TODO LINK pgfId-1031832 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.5.1 SCSI Device Path Example
750 :ref:`TODO LINK pgfId-1031845 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.5.2 ATAPI Device Path Example
751 :ref:`TODO LINK pgfId-1032023 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.5.3 Fibre Channel Device Path Example
752 :ref:`TODO LINK pgfId-1032207 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.5.4 InfiniBand Device Path Example
753 :ref:`TODO LINK pgfId-1032391 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.6 SCSI Pass Thru Device Paths
754 :ref:`TODO LINK pgfId-1032583 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`15.7 Extended SCSI Pass Thru Protocol
757 :ref:`TODO LINK pgfId-1345114 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_EXT_SCSI_PASS_THRU_PROTOCOL
757 :ref:`TODO LINK pgfId-1345117 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_EXT_SCSI_PASS_THRU_PROTOCOL.PassThru()
760 :ref:`TODO LINK pgfId-1033177 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_EXT_SCSI_PASS_THRU_PROTOCOL.GetNextTargetLun()
766 :ref:`TODO LINK pgfId-1033316 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_EXT_SCSI_PASS_THRU_PROTOCOL.BuildDevicePath()
768 :ref:`TODO LINK pgfId-1033360 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_EXT_SCSI_PASS_THRU_PROTOCOL.GetTargetLun()
769 :ref:`TODO LINK pgfId-1033406 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_EXT_SCSI_PASS_THRU_PROTOCOL.ResetChannel()
770 :ref:`TODO LINK pgfId-1033467 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_EXT_SCSI_PASS_THRU_PROTOCOL.ResetTargetLun()
771 :ref:`TODO LINK pgfId-1033509 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
`EFI_EXT_SCSI_PASS_THRU_PROTOCOL.GetNextTarget()
772 :ref:`TODO LINK pgfId-1033563 in Protocols_SCSI_Driver_Models_and_Bus_Support.rst`
774 <Protocols%20iSCSI%20Boot.htm#pgfId-1033611>`__
:name: protocols----iscsi-boot-774
:class: Heading-1TOC
16.1 Overview 774 :ref:`TODO LINK pgfId-1033616 in Protocols_iSCSI_Boot.rst`
`16.1.1 iSCSI UEFI Driver Layering
774 :ref:`TODO LINK pgfId-1033623 in Protocols_iSCSI_Boot.rst`
`16.2 EFI iSCSI Initiator Name Protocol
774 :ref:`TODO LINK pgfId-1033629 in Protocols_iSCSI_Boot.rst`
`EFI_ISCSI_INITIATOR_NAME_PROTOCOL
774 :ref:`TODO LINK pgfId-1033638 in Protocols_iSCSI_Boot.rst`
`EFI_ISCSI_INITIATOR_NAME_PROTOCOL. Get()
775 :ref:`TODO LINK pgfId-1033663 in Protocols_iSCSI_Boot.rst`
`EFI_ISCSI_INITIATOR_NAME_PROTOCOL.Set()
776 :ref:`TODO LINK pgfId-1033709 in Protocols_iSCSI_Boot.rst`
778 <Protocols%20USB%20Support.htm#pgfId-1033767>`__
:name: protocols----usb-support-778
:class: Heading-1TOC
`17.1 USB2 Host Controller Protocol
778 :ref:`TODO LINK pgfId-1033777 in Protocols_USB_Support.rst`
`17.1.1 USB Host Controller Protocol Overview
778 :ref:`TODO LINK pgfId-1033788 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL
778 :ref:`TODO LINK pgfId-1033818 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.GetCapability()
780 :ref:`TODO LINK pgfId-1033913 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.Reset()
781 :ref:`TODO LINK pgfId-1033981 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.GetState()
783 :ref:`TODO LINK pgfId-1034049 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.SetState()
784 :ref:`TODO LINK pgfId-1034116 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.ControlTransfer()
785 :ref:`TODO LINK pgfId-1034181 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.BulkTransfer()
788 :ref:`TODO LINK pgfId-1034269 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.AsyncInterruptTransfer()
790 :ref:`TODO LINK pgfId-1034355 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.SyncInterruptTransfer()
793 :ref:`TODO LINK pgfId-1034433 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.IsochronousTransfer()
795 :ref:`TODO LINK pgfId-1034515 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.AsyncIsochronousTransfer()
797 :ref:`TODO LINK pgfId-1034602 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.GetRootHubPortStatus()
799 :ref:`TODO LINK pgfId-1034681 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.SetRootHubPortFeature()
802 :ref:`TODO LINK pgfId-1034900 in Protocols_USB_Support.rst`
`EFI_USB2_HC_PROTOCOL.ClearRootHubPortFeature()
805 :ref:`TODO LINK pgfId-1035052 in Protocols_USB_Support.rst`
`17.2 USB Driver Model
806 :ref:`TODO LINK pgfId-1035114 in Protocols_USB_Support.rst`
`17.2.1 Scope 806 <Protocols%20USB%20Support.htm#pgfId-1035121>`__
`17.2.2 USB Bus Driver
807 :ref:`TODO LINK pgfId-1035150 in Protocols_USB_Support.rst`
`17.2.3 USB Device Driver
808 :ref:`TODO LINK pgfId-1035242 in Protocols_USB_Support.rst`
`17.2.4 USB I/O Protocol
809 :ref:`TODO LINK pgfId-1035283 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL
809 :ref:`TODO LINK pgfId-1035301 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbControlTransfer()
811 :ref:`TODO LINK pgfId-1035389 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbBulkTransfer()
813 :ref:`TODO LINK pgfId-1035496 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbAsyncInterruptTransfer()
814 :ref:`TODO LINK pgfId-1035570 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbSyncInterruptTransfer()
818 :ref:`TODO LINK pgfId-1035694 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbIsochronousTransfer()
819 :ref:`TODO LINK pgfId-1035774 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbAsyncIsochronousTransfer()
820 :ref:`TODO LINK pgfId-1035839 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbGetDeviceDescriptor()
822 :ref:`TODO LINK pgfId-1035906 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbGetConfigDescriptor()
823 :ref:`TODO LINK pgfId-1035973 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbGetInterfaceDescriptor()
825 :ref:`TODO LINK pgfId-1036033 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbGetEndpointDescriptor()
826 :ref:`TODO LINK pgfId-1036095 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbGetStringDescriptor()
828 :ref:`TODO LINK pgfId-1036179 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbGetSupportedLanguages()
829 :ref:`TODO LINK pgfId-1036239 in Protocols_USB_Support.rst`
`EFI_USB_IO_PROTOCOL.UsbPortReset()
830 :ref:`TODO LINK pgfId-1036279 in Protocols_USB_Support.rst`
`17.3 USB Function Protocol
830 :ref:`TODO LINK pgfId-1346377 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL
831 :ref:`TODO LINK pgfId-1346385 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.DetectPort()
833 :ref:`TODO LINK pgfId-1346499 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.ConfigureEnableEndpoints()
834 :ref:`TODO LINK pgfId-1346570 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.GetEndpointMaxPacketSize()
836 :ref:`TODO LINK pgfId-1346631 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.GetDeviceInfo()
837 :ref:`TODO LINK pgfId-1346699 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.GetVendorIdProductId()
838 :ref:`TODO LINK pgfId-1346763 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.AbortTransfer()
839 :ref:`TODO LINK pgfId-1346810 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.GetEndpointStallState()
840 :ref:`TODO LINK pgfId-1346865 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.SetEndpointStallState()
840 :ref:`TODO LINK pgfId-1346924 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.EventHandler()
842 :ref:`TODO LINK pgfId-1346984 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.Transfer()
846 :ref:`TODO LINK pgfId-1347150 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.GetMaxTransferSize()
847 :ref:`TODO LINK pgfId-1347254 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.AllocateTransferBuffer()
848 :ref:`TODO LINK pgfId-1347299 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.FreeTransferBuffer()
849 :ref:`TODO LINK pgfId-1347355 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.StartController()
849 :ref:`TODO LINK pgfId-1347402 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.StopController()
850 :ref:`TODO LINK pgfId-1347438 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.SetEndpointPolicy()
851 :ref:`TODO LINK pgfId-1347474 in Protocols_USB_Support.rst`
`EFI_USBFN_IO_PROTOCOL.GetEndpointPolicy()
853 :ref:`TODO LINK pgfId-1347650 in Protocols_USB_Support.rst`
856 <Protocols%20Debugger%20Support.htm#pgfId-1036323>`__
:name: protocols----debugger-support-856
:class: Heading-1TOC
`18.1 Overview
856 :ref:`TODO LINK pgfId-1036329 in Protocols_Debugger_Support.rst`
`18.2 EFI Debug Support Protocol
856 :ref:`TODO LINK pgfId-1036344 in Protocols_Debugger_Support.rst`
`18.2.1 EFI Debug Support Protocol Overview
856 :ref:`TODO LINK pgfId-1036350 in Protocols_Debugger_Support.rst`
`EFI_DEBUG_SUPPORT_PROTOCOL
857 :ref:`TODO LINK pgfId-1036362 in Protocols_Debugger_Support.rst`
`EFI_DEBUG_SUPPORT_PROTOCOL.GetMaximumProcessorIndex()
859 :ref:`TODO LINK pgfId-1036422 in Protocols_Debugger_Support.rst`
`EFI_DEBUG_SUPPORT_PROTOCOL.RegisterPeriodicCallback()
860 :ref:`TODO LINK pgfId-1036462 in Protocols_Debugger_Support.rst`
`EFI_DEBUG_SUPPORT_PROTOCOL.RegisterExceptionCallback()
868 :ref:`TODO LINK pgfId-1036676 in Protocols_Debugger_Support.rst`
`EFI_DEBUG_SUPPORT_PROTOCOL.InvalidateInstructionCache()
874 :ref:`TODO LINK pgfId-1036826 in Protocols_Debugger_Support.rst`
`18.3 EFI Debugport Protocol
875 :ref:`TODO LINK pgfId-1036870 in Protocols_Debugger_Support.rst`
`18.3.1 EFI Debugport Overview
875 :ref:`TODO LINK pgfId-1036876 in Protocols_Debugger_Support.rst`
`EFI_DEBUGPORT_PROTOCOL
875 :ref:`TODO LINK pgfId-1036895 in Protocols_Debugger_Support.rst`
`EFI_DEBUGPORT_PROTOCOL.Reset()
876 :ref:`TODO LINK pgfId-1036928 in Protocols_Debugger_Support.rst`
`EFI_DEBUGPORT_PROTOCOL.Write()
877 :ref:`TODO LINK pgfId-1036968 in Protocols_Debugger_Support.rst`
`EFI_DEBUGPORT_PROTOCOL.Read()
878 :ref:`TODO LINK pgfId-1037017 in Protocols_Debugger_Support.rst`
`EFI_DEBUGPORT_PROTOCOL.Poll()
879 :ref:`TODO LINK pgfId-1037067 in Protocols_Debugger_Support.rst`
`18.3.2 Debugport Device Path
879 :ref:`TODO LINK pgfId-1037107 in Protocols_Debugger_Support.rst`
`18.3.3 EFI Debugport Variable
880 :ref:`TODO LINK pgfId-1037174 in Protocols_Debugger_Support.rst`
`18.4 EFI Debug Support Table
881 :ref:`TODO LINK pgfId-1037201 in Protocols_Debugger_Support.rst`
`18.4.1 Overview
881 :ref:`TODO LINK pgfId-1037207 in Protocols_Debugger_Support.rst`
`18.4.2 EFI System Table Location
882 :ref:`TODO LINK pgfId-1037232 in Protocols_Debugger_Support.rst`
`18.4.3 EFI Image Info
882 :ref:`TODO LINK pgfId-1037250 in Protocols_Debugger_Support.rst`
885 <Protocols%20Compression%20Algorithm%20Specification.htm#pgfId-1037303>`__
:name: protocols----compression-algorithm-specification-885
:class: Heading-1TOC
`19.1 Algorithm Overview
885 :ref:`TODO LINK pgfId-1037311 in Protocols_Compression_Algorithm_Specification.rst`
`19.2 Data Format
886 :ref:`TODO LINK pgfId-1037345 in Protocols_Compression_Algorithm_Specification.rst`
`19.2.1 Bit Order
886 :ref:`TODO LINK pgfId-1037352 in Protocols_Compression_Algorithm_Specification.rst`
`19.2.2 Overall Structure
887 :ref:`TODO LINK pgfId-1037371 in Protocols_Compression_Algorithm_Specification.rst`
`19.2.3 Block Structure
887 :ref:`TODO LINK pgfId-1037395 in Protocols_Compression_Algorithm_Specification.rst`
`19.3 Compressor Design
890 :ref:`TODO LINK pgfId-1037524 in Protocols_Compression_Algorithm_Specification.rst`
`19.3.1 Overall Process
890 :ref:`TODO LINK pgfId-1037530 in Protocols_Compression_Algorithm_Specification.rst`
`19.3.2 String Info Log
891 :ref:`TODO LINK pgfId-1037559 in Protocols_Compression_Algorithm_Specification.rst`
`19.3.3 Huffman Code Generation
894 :ref:`TODO LINK pgfId-1037629 in Protocols_Compression_Algorithm_Specification.rst`
`19.4 Decompressor Design
896 :ref:`TODO LINK pgfId-1037660 in Protocols_Compression_Algorithm_Specification.rst`
`19.5 Decompress Protocol
897 :ref:`TODO LINK pgfId-1037674 in Protocols_Compression_Algorithm_Specification.rst`
`EFI_DECOMPRESS_PROTOCOL
897 :ref:`TODO LINK pgfId-1037683 in Protocols_Compression_Algorithm_Specification.rst`
`EFI_DECOMPRESS_PROTOCOL.GetInfo()
897 :ref:`TODO LINK pgfId-1037714 in Protocols_Compression_Algorithm_Specification.rst`
`EFI_DECOMPRESS_PROTOCOL.Decompress()
899 :ref:`TODO LINK pgfId-1037762 in Protocols_Compression_Algorithm_Specification.rst`
901 <Protocols%20EFI%20ACPI%20Table%20Protocol.htm#pgfId-1037303>`__
:name: protocols----acpi-protocols-901
:class: Heading-1TOC
`EFI_ACPI_TABLE_PROTOCOL
901 :ref:`TODO LINK pgfId-1342783 in Protocols_ACPI_Protocols.rst`
`EFI_ACPI_TABLE_PROTOCOL.InstallAcpiTable()
901 :ref:`TODO LINK pgfId-1342806 in Protocols_ACPI_Protocols.rst`
`EFI_ACPI_TABLE_PROTOCOL.UninstallAcpiTable()
902 :ref:`TODO LINK pgfId-1342849 in Protocols_ACPI_Protocols.rst`
904 <Protocols%20String%20Services.htm#pgfId-1351720>`__
:name: protocols----string-services-904
:class: Heading-1TOC
`21.1 Unicode Collation Protocol
904 :ref:`TODO LINK pgfId-1360695 in Protocols_String_Services.rst`
`EFI_UNICODE_COLLATION_PROTOCOL
904 :ref:`TODO LINK pgfId-1360700 in Protocols_String_Services.rst`
`EFI_UNICODE_COLLATION_PROTOCOL.StriColl()
905 :ref:`TODO LINK pgfId-1360748 in Protocols_String_Services.rst`
`EFI_UNICODE_COLLATION_PROTOCOL.MetaiMatch()
906 :ref:`TODO LINK pgfId-1360789 in Protocols_String_Services.rst`
`EFI_UNICODE_COLLATION_PROTOCOL.StrLwr()
907 :ref:`TODO LINK pgfId-1360837 in Protocols_String_Services.rst`
`EFI_UNICODE_COLLATION_PROTOCOL.StrUpr()
907 :ref:`TODO LINK pgfId-1360861 in Protocols_String_Services.rst`
`EFI_UNICODE_COLLATION_PROTOCOL.FatToStr()
908 :ref:`TODO LINK pgfId-1360885 in Protocols_String_Services.rst`
`EFI_UNICODE_COLLATION_PROTOCOL.StrToFat()
909 :ref:`TODO LINK pgfId-1360913 in Protocols_String_Services.rst`
`21.2 Regular Expression Protocol
909 :ref:`TODO LINK pgfId-1361023 in Protocols_String_Services.rst`
`EFI_REGULAR_EXPRESSION_PROTOCOL
910 :ref:`TODO LINK pgfId-1361025 in Protocols_String_Services.rst`
`EFI_REGULAR_EXPRESSION_PROTOCOL.MatchString()
910 :ref:`TODO LINK pgfId-1361039 in Protocols_String_Services.rst`
`EFI_REGULAR_EXPRESSION_PROTOCOL.GetInfo()
912 :ref:`TODO LINK pgfId-1361084 in Protocols_String_Services.rst`
`21.2.1 EFI Regular Expression Syntax Type Definitions
913 :ref:`TODO LINK pgfId-1361121 in Protocols_String_Services.rst`
915 <EFI%20Byte%20Code%20Virtual%20Machine.htm#pgfId-1037829>`__
:name: efi-byte-code-virtual-machine-915
:class: Heading-1TOC
`22.1 Overview
915 :ref:`TODO LINK pgfId-1037839 in EFI_Byte_Code_Virtual_Machine.rst`
`22.1.1 Processor Architecture Independence
915 :ref:`TODO LINK pgfId-1037856 in EFI_Byte_Code_Virtual_Machine.rst`
`22.1.2 OS Independent
915 :ref:`TODO LINK pgfId-1037867 in EFI_Byte_Code_Virtual_Machine.rst`
`22.1.3 EFI Compliant
915 :ref:`TODO LINK pgfId-1037874 in EFI_Byte_Code_Virtual_Machine.rst`
`22.1.4 Coexistence of Legacy Option ROMs
916 :ref:`TODO LINK pgfId-1037894 in EFI_Byte_Code_Virtual_Machine.rst`
`22.1.5 Relocatable Image
916 :ref:`TODO LINK pgfId-1037907 in EFI_Byte_Code_Virtual_Machine.rst`
`22.1.6 Size Restrictions Based on Memory Available
916 :ref:`TODO LINK pgfId-1037916 in EFI_Byte_Code_Virtual_Machine.rst`
`22.2 Memory Ordering
917 :ref:`TODO LINK pgfId-1037926 in EFI_Byte_Code_Virtual_Machine.rst`
`22.3 Virtual Machine Registers
917 :ref:`TODO LINK pgfId-1037931 in EFI_Byte_Code_Virtual_Machine.rst`
`22.4 Natural Indexing
918 :ref:`TODO LINK pgfId-1038158 in EFI_Byte_Code_Virtual_Machine.rst`
`22.4.1 Sign Bit
919 :ref:`TODO LINK pgfId-1038201 in EFI_Byte_Code_Virtual_Machine.rst`
`22.4.2 Bits Assigned to Natural Units
919 :ref:`TODO LINK pgfId-1038206 in EFI_Byte_Code_Virtual_Machine.rst`
`22.4.3 Constant
919 :ref:`TODO LINK pgfId-1038240 in EFI_Byte_Code_Virtual_Machine.rst`
`22.4.4 Natural Units
919 :ref:`TODO LINK pgfId-1038245 in EFI_Byte_Code_Virtual_Machine.rst`
`22.5 EBC Instruction Operands
920 :ref:`TODO LINK pgfId-1038260 in EFI_Byte_Code_Virtual_Machine.rst`
`22.5.1 Direct Operands
920 :ref:`TODO LINK pgfId-1038273 in EFI_Byte_Code_Virtual_Machine.rst`
`22.5.2 Indirect Operands
920 :ref:`TODO LINK pgfId-1038284 in EFI_Byte_Code_Virtual_Machine.rst`
`22.5.3 Indirect with Index Operands
920 :ref:`TODO LINK pgfId-1038292 in EFI_Byte_Code_Virtual_Machine.rst`
`22.5.4 Immediate Operands
921 :ref:`TODO LINK pgfId-1038309 in EFI_Byte_Code_Virtual_Machine.rst`
`22.6 EBC Instruction Syntax
921 :ref:`TODO LINK pgfId-1038319 in EFI_Byte_Code_Virtual_Machine.rst`
`22.7 Instruction Encoding
922 :ref:`TODO LINK pgfId-1038339 in EFI_Byte_Code_Virtual_Machine.rst`
`22.7.1 Instruction Opcode Byte Encoding
922 :ref:`TODO LINK pgfId-1038347 in EFI_Byte_Code_Virtual_Machine.rst`
`22.7.2 Instruction Operands Byte Encoding
922 :ref:`TODO LINK pgfId-1038387 in EFI_Byte_Code_Virtual_Machine.rst`
`22.7.3 Index/Immediate Data Encoding
923 :ref:`TODO LINK pgfId-1038425 in EFI_Byte_Code_Virtual_Machine.rst`
`22.8 EBC Instruction Set
923 :ref:`TODO LINK pgfId-1038436 in EFI_Byte_Code_Virtual_Machine.rst`
`ADD
923 :ref:`TODO LINK pgfId-1038446 in EFI_Byte_Code_Virtual_Machine.rst`
`AND
924 :ref:`TODO LINK pgfId-1038542 in EFI_Byte_Code_Virtual_Machine.rst`
`ASHR
925 :ref:`TODO LINK pgfId-1038638 in EFI_Byte_Code_Virtual_Machine.rst`
`BREAK
926 :ref:`TODO LINK pgfId-1038734 in EFI_Byte_Code_Virtual_Machine.rst`
`CALL
928 :ref:`TODO LINK pgfId-1038812 in EFI_Byte_Code_Virtual_Machine.rst`
`CMP
930 :ref:`TODO LINK pgfId-1038960 in EFI_Byte_Code_Virtual_Machine.rst`
`CMPI
931 :ref:`TODO LINK pgfId-1039072 in EFI_Byte_Code_Virtual_Machine.rst`
`DIV
932 :ref:`TODO LINK pgfId-1039195 in EFI_Byte_Code_Virtual_Machine.rst`
`DIVU
933 :ref:`TODO LINK pgfId-1039292 in EFI_Byte_Code_Virtual_Machine.rst`
`EXTNDB
934 :ref:`TODO LINK pgfId-1039389 in EFI_Byte_Code_Virtual_Machine.rst`
`EXTNDD
935 :ref:`TODO LINK pgfId-1039486 in EFI_Byte_Code_Virtual_Machine.rst`
`EXTNDW
936 :ref:`TODO LINK pgfId-1039581 in EFI_Byte_Code_Virtual_Machine.rst`
`JMP
937 :ref:`TODO LINK pgfId-1039677 in EFI_Byte_Code_Virtual_Machine.rst`
`JMP8
939 :ref:`TODO LINK pgfId-1039809 in EFI_Byte_Code_Virtual_Machine.rst`
`LOADSP
939 :ref:`TODO LINK pgfId-1039872 in EFI_Byte_Code_Virtual_Machine.rst`
`MOD
940 :ref:`TODO LINK pgfId-1039951 in EFI_Byte_Code_Virtual_Machine.rst`
`MODU
941 :ref:`TODO LINK pgfId-1040048 in EFI_Byte_Code_Virtual_Machine.rst`
`MOV
942 :ref:`TODO LINK pgfId-1040145 in EFI_Byte_Code_Virtual_Machine.rst`
`MOVI
943 :ref:`TODO LINK pgfId-1040280 in EFI_Byte_Code_Virtual_Machine.rst`
`MOVIn
944 :ref:`TODO LINK pgfId-1040399 in EFI_Byte_Code_Virtual_Machine.rst`
`MOVn
945 :ref:`TODO LINK pgfId-1040518 in EFI_Byte_Code_Virtual_Machine.rst`
`MOVREL
946 :ref:`TODO LINK pgfId-1040634 in EFI_Byte_Code_Virtual_Machine.rst`
`MOVsn
947 :ref:`TODO LINK pgfId-1040748 in EFI_Byte_Code_Virtual_Machine.rst`
`MUL
949 :ref:`TODO LINK pgfId-1040865 in EFI_Byte_Code_Virtual_Machine.rst`
`MULU
950 :ref:`TODO LINK pgfId-1040962 in EFI_Byte_Code_Virtual_Machine.rst`
`NEG
951 :ref:`TODO LINK pgfId-1041059 in EFI_Byte_Code_Virtual_Machine.rst`
`NOT
952 :ref:`TODO LINK pgfId-1041156 in EFI_Byte_Code_Virtual_Machine.rst`
`OR
953 :ref:`TODO LINK pgfId-1041253 in EFI_Byte_Code_Virtual_Machine.rst`
`POP
954 :ref:`TODO LINK pgfId-1041350 in EFI_Byte_Code_Virtual_Machine.rst`
`POPn
955 :ref:`TODO LINK pgfId-1041441 in EFI_Byte_Code_Virtual_Machine.rst`
`PUSH
956 :ref:`TODO LINK pgfId-1041529 in EFI_Byte_Code_Virtual_Machine.rst`
`PUSHn
956 :ref:`TODO LINK pgfId-1041619 in EFI_Byte_Code_Virtual_Machine.rst`
`RET
957 :ref:`TODO LINK pgfId-1041707 in EFI_Byte_Code_Virtual_Machine.rst`
`SHL
958 :ref:`TODO LINK pgfId-1041763 in EFI_Byte_Code_Virtual_Machine.rst`
`SHR
959 :ref:`TODO LINK pgfId-1041860 in EFI_Byte_Code_Virtual_Machine.rst`
`STORESP
960 :ref:`TODO LINK pgfId-1041957 in EFI_Byte_Code_Virtual_Machine.rst`
`SUB
960 :ref:`TODO LINK pgfId-1042034 in EFI_Byte_Code_Virtual_Machine.rst`
`XOR
961 :ref:`TODO LINK pgfId-1042131 in EFI_Byte_Code_Virtual_Machine.rst`
`22.9 Runtime and Software Conventions
962 :ref:`TODO LINK pgfId-1042225 in EFI_Byte_Code_Virtual_Machine.rst`
`22.9.1 Calling Outside VM
962 :ref:`TODO LINK pgfId-1042230 in EFI_Byte_Code_Virtual_Machine.rst`
`22.9.2 Calling Inside VM
962 :ref:`TODO LINK pgfId-1042239 in EFI_Byte_Code_Virtual_Machine.rst`
`22.9.3 Parameter Passing
963 :ref:`TODO LINK pgfId-1042248 in EFI_Byte_Code_Virtual_Machine.rst`
`22.9.4 Return Values
963 :ref:`TODO LINK pgfId-1042255 in EFI_Byte_Code_Virtual_Machine.rst`
`22.9.5 Binary Format
963 :ref:`TODO LINK pgfId-1042261 in EFI_Byte_Code_Virtual_Machine.rst`
`22.10 Architectural Requirements
963 :ref:`TODO LINK pgfId-1042268 in EFI_Byte_Code_Virtual_Machine.rst`
`22.10.1 EBC Image Requirements
963 :ref:`TODO LINK pgfId-1042275 in EFI_Byte_Code_Virtual_Machine.rst`
`22.10.2 EBC Execution Interfacing Requirements
963 :ref:`TODO LINK pgfId-1042286 in EFI_Byte_Code_Virtual_Machine.rst`
`22.10.3 Interfacing Function Parameters Requirements
964 :ref:`TODO LINK pgfId-1042300 in EFI_Byte_Code_Virtual_Machine.rst`
`22.10.4 Function Return Requirements
964 :ref:`TODO LINK pgfId-1042307 in EFI_Byte_Code_Virtual_Machine.rst`
`22.10.5 Function Return Values Requirements
964 :ref:`TODO LINK pgfId-1042314 in EFI_Byte_Code_Virtual_Machine.rst`
`22.11 EBC Interpreter Protocol
964 :ref:`TODO LINK pgfId-1042321 in EFI_Byte_Code_Virtual_Machine.rst`
`EFI_EBC_PROTOCOL
964 :ref:`TODO LINK pgfId-1042330 in EFI_Byte_Code_Virtual_Machine.rst`
`EFI_EBC_PROTOCOL.CreateThunk()
965 :ref:`TODO LINK pgfId-1042375 in EFI_Byte_Code_Virtual_Machine.rst`
`EFI_EBC_PROTOCOL.UnloadImage()
966 :ref:`TODO LINK pgfId-1042423 in EFI_Byte_Code_Virtual_Machine.rst`
`EFI_EBC_PROTOCOL.RegisterICacheFlush()
967 :ref:`TODO LINK pgfId-1042463 in EFI_Byte_Code_Virtual_Machine.rst`
`EFI_EBC_PROTOCOL.GetVersion()
968 :ref:`TODO LINK pgfId-1042516 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12 EBC Tools
969 :ref:`TODO LINK pgfId-1042557 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.1 EBC C Compiler
969 :ref:`TODO LINK pgfId-1042563 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.2 C Coding Convention
969 :ref:`TODO LINK pgfId-1042570 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.3 EBC Interface Assembly Instructions
969 :ref:`TODO LINK pgfId-1042581 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.4 Stack Maintenance and Argument Passing
969 :ref:`TODO LINK pgfId-1042595 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.5 Native to EBC Arguments Calling Convention
970 :ref:`TODO LINK pgfId-1042619 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.6 EBC to Native Arguments Calling Convention
970 :ref:`TODO LINK pgfId-1042627 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.7 EBC to EBC Arguments Calling Convention
970 :ref:`TODO LINK pgfId-1042638 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.8 Function Returns
970 :ref:`TODO LINK pgfId-1042649 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.9 Function Return Values
970 :ref:`TODO LINK pgfId-1042657 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.10 Thunking
971 :ref:`TODO LINK pgfId-1042666 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.11 EBC Linker
973 :ref:`TODO LINK pgfId-1042748 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.12 Image Loader
973 :ref:`TODO LINK pgfId-1042777 in EFI_Byte_Code_Virtual_Machine.rst`
`22.12.13 Debug Support
973 :ref:`TODO LINK pgfId-1042794 in EFI_Byte_Code_Virtual_Machine.rst`
`22.13 VM Exception Handling
974 :ref:`TODO LINK pgfId-1042801 in EFI_Byte_Code_Virtual_Machine.rst`
`22.13.1 Divide By 0 Exception
974 :ref:`TODO LINK pgfId-1042810 in EFI_Byte_Code_Virtual_Machine.rst`
`22.13.2 Debug Break Exception
974 :ref:`TODO LINK pgfId-1042827 in EFI_Byte_Code_Virtual_Machine.rst`
`22.13.3 Invalid Opcode Exception
974 :ref:`TODO LINK pgfId-1042835 in EFI_Byte_Code_Virtual_Machine.rst`
`22.13.4 Stack Fault Exception
974 :ref:`TODO LINK pgfId-1042841 in EFI_Byte_Code_Virtual_Machine.rst`
`22.13.5 Alignment Exception
974 :ref:`TODO LINK pgfId-1042846 in EFI_Byte_Code_Virtual_Machine.rst`
`22.13.6 Instruction Encoding Exception
974 :ref:`TODO LINK pgfId-1042852 in EFI_Byte_Code_Virtual_Machine.rst`
`22.13.7 Bad Break Exception
975 :ref:`TODO LINK pgfId-1042861 in EFI_Byte_Code_Virtual_Machine.rst`
`22.13.8 Undefined Exception
975 :ref:`TODO LINK pgfId-1042870 in EFI_Byte_Code_Virtual_Machine.rst`
`22.14 Option ROM Formats
975 :ref:`TODO LINK pgfId-1042877 in EFI_Byte_Code_Virtual_Machine.rst`
`22.14.1 EFI Drivers for PCI Add-in Cards
975 :ref:`TODO LINK pgfId-1042884 in EFI_Byte_Code_Virtual_Machine.rst`
`22.14.2 Non-PCI Bus Support
975 :ref:`TODO LINK pgfId-1042893 in EFI_Byte_Code_Virtual_Machine.rst`
976 <Firmware%20Management%20Protocol.htm#pgfId-1348836>`__
:name: firmware-update-and-reporting-976
:class: Heading-1TOC
`23.1 Firmware Management Protocol
976 :ref:`TODO LINK pgfId-1348837 in Firmware_Management_Protocol.rst`
`EFI_FIRMWARE_MANAGEMENT_PROTOCOL
976 :ref:`TODO LINK pgfId-1348771 in Firmware_Update_and_Reporting.rst`
`EFI_FIRMWARE_MANAGEMENT_PROTOCOL.GetImageInfo()
977 :ref:`TODO LINK pgfId-1346264 in Firmware_Update_and_Reporting.rst`
`EFI_FIRMWARE_MANAGEMENT_PROTOCOL.GetImage()
985 :ref:`TODO LINK pgfId-1346412 in Firmware_Update_and_Reporting.rst`
`EFI_FIRMWARE_MANAGEMENT_PROTOCOL.SetImage()
986 :ref:`TODO LINK pgfId-1346468 in Firmware_Update_and_Reporting.rst`
`EFI_FIRMWARE_MANAGEMENT_PROTOCOL.CheckImage()
988 :ref:`TODO LINK pgfId-1346547 in Firmware_Update_and_Reporting.rst`
`EFI_FIRMWARE_MANAGEMENT_PROTOCOL.GetPackageInfo()
990 :ref:`TODO LINK pgfId-1346611 in Firmware_Update_and_Reporting.rst`
`EFI_FIRMWARE_MANAGEMENT_PROTOCOL.SetPackageInfo()
992 :ref:`TODO LINK pgfId-1346666 in Firmware_Update_and_Reporting.rst`
`23.2 Dependency Expression Instruction Set
993 :ref:`TODO LINK pgfId-1362151 in Firmware_Update_and_Reporting.rst`
`PUSH_GUID
994 :ref:`TODO LINK pgfId-1362989 in Firmware_Update_and_Reporting.rst`
`PUSH_VERSION
995 :ref:`TODO LINK pgfId-1363006 in Firmware_Update_and_Reporting.rst`
`DECLARE_VERSION_NAME
995 :ref:`TODO LINK pgfId-1363018 in Firmware_Update_and_Reporting.rst`
`AND 995 <Firmware%20Management%20Protocol.htm#pgfId-1363030>`__
OR 996 :ref:`TODO LINK pgfId-1363046 in Firmware_Update_and_Reporting.rst`
`NOT 996 <Firmware%20Management%20Protocol.htm#pgfId-1363064>`__
TRUE 997 :ref:`TODO LINK pgfId-1363078 in Firmware_Update_and_Reporting.rst`
`FALSE 997 <Firmware%20Management%20Protocol.htm#pgfId-1363091>`__
EQ 998 :ref:`TODO LINK pgfId-1363104 in Firmware_Update_and_Reporting.rst`
`GT 998 <Firmware%20Management%20Protocol.htm#pgfId-1363122>`__
GTE 999 :ref:`TODO LINK pgfId-1363140 in Firmware_Update_and_Reporting.rst`
`LT 999 <Firmware%20Management%20Protocol.htm#pgfId-1363158>`__
LTE 1000 :ref:`TODO LINK pgfId-1363176 in Firmware_Update_and_Reporting.rst`
`END 1000 <Firmware%20Management%20Protocol.htm#pgfId-1363194>`__
`DECLARE_LENGTH
1001 :ref:`TODO LINK pgfId-1366695 in Firmware_Update_and_Reporting.rst`
`23.3 Delivering Capsules Containing Updates to Firmware
Management Protocol
1002 :ref:`TODO LINK pgfId-1349500 in Firmware_Update_and_Reporting.rst`
`23.3.1 EFI_FIRMWARE_MANAGEMENT_CAPSULE_ID_GUID
1002 :ref:`TODO LINK pgfId-1349368 in Firmware_Update_and_Reporting.rst`
`23.3.2 DEFINED FIRMWARE MANAGEMENT PROTOCOL DATA CAPSULE
STRUCTURE
1002 :ref:`TODO LINK pgfId-1349379 in Firmware_Update_and_Reporting.rst`
`23.3.3 Firmware Processing of the Capsule Identified by
EFI_FIRMWARE_MANAGEMENT_CAPSULE_ID_GUID
1007 :ref:`TODO LINK pgfId-1349494 in Firmware_Update_and_Reporting.rst`
`23.4 EFI System Resource Table
1009 :ref:`TODO LINK pgfId-1352596 in Firmware_Update_and_Reporting.rst`
`EFI_SYSTEM_RESOURCE_TABLE
1009 :ref:`TODO LINK pgfId-1352597 in Firmware_Update_and_Reporting.rst`
`23.4.1 Adding and Removing Devices from the ESRT
1011 :ref:`TODO LINK pgfId-1352669 in Firmware_Update_and_Reporting.rst`
`23.4.2 ESRT and Firmware Management Protocol
1012 :ref:`TODO LINK pgfId-1352674 in Firmware_Update_and_Reporting.rst`
`23.4.3 Mapping Firmware Management Protocol Descriptors to ESRT
Entries
1012 :ref:`TODO LINK pgfId-1352679 in Firmware_Update_and_Reporting.rst`
`23.5 Delivering Capsule Containing JSON payload
1013 :ref:`TODO LINK pgfId-1360794 in Firmware_Update_and_Reporting.rst`
`23.5.1 EFI_JSON_CAPSULE_ID_GUID
1013 :ref:`TODO LINK pgfId-1360799 in Firmware_Update_and_Reporting.rst`
`23.5.2 Defined JSON Capsule Data Structure
1014 :ref:`TODO LINK pgfId-1360822 in Firmware_Update_and_Reporting.rst`
`23.5.3 Firmware Processing of the Capsule Identified
by :ref:`TODO LINK pgfId-1360890 in Firmware_Update_and_Reporting.rst`
*EFI_JSON_CAPSULE_ID_GUID 1015*
1017 :ref:`TODO LINK pgfId-1193306 in Network_Protocols_SNP_PXE_BIS.rst`
:name: network-protocols----snp-pxe-bis-and-http-boot-1017
:class: Heading-1TOC
`24.1 Simple Network Protocol
1017 :ref:`TODO LINK pgfId-1193308 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK_PROTOCOL
1017 :ref:`TODO LINK pgfId-1045708 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.Start()
1021 :ref:`TODO LINK pgfId-1045910 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.Stop()
1022 :ref:`TODO LINK pgfId-1045960 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.Initialize()
1023 :ref:`TODO LINK pgfId-1046010 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.Reset()
1024 :ref:`TODO LINK pgfId-1046068 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.Shutdown()
1025 :ref:`TODO LINK pgfId-1046123 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.ReceiveFilters()
1025 :ref:`TODO LINK pgfId-1046175 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.StationAddress()
1028 :ref:`TODO LINK pgfId-1046261 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.Statistics()
1029 :ref:`TODO LINK pgfId-1046327 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.MCastIPtoMAC()
1032 :ref:`TODO LINK pgfId-1046461 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.NvData()
1033 :ref:`TODO LINK pgfId-1046529 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.GetStatus()
1034 :ref:`TODO LINK pgfId-1046600 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.Transmit()
1035 :ref:`TODO LINK pgfId-1046661 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_SIMPLE_NETWORK.Receive()
1037 :ref:`TODO LINK pgfId-1046736 in Network_Protocols_SNP_PXE_BIS.rst`
`24.2 Network Interface Identifier Protocol
1038 :ref:`TODO LINK pgfId-1046803 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_NETWORK_INTERFACE_IDENTIFIER_PROTOCOL
1039 :ref:`TODO LINK pgfId-1046814 in Network_Protocols_SNP_PXE_BIS.rst`
`24.3 PXE Base Code Protocol
1041 :ref:`TODO LINK pgfId-1046907 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL
1041 :ref:`TODO LINK pgfId-1046916 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.Start()
1051 :ref:`TODO LINK pgfId-1347025 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.Stop()
1053 :ref:`TODO LINK pgfId-1047547 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.Dhcp()
1054 :ref:`TODO LINK pgfId-1047601 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.Discover()
1055 :ref:`TODO LINK pgfId-1047677 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.Mtftp()
1058 :ref:`TODO LINK pgfId-1047819 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.UdpWrite()
1062 :ref:`TODO LINK pgfId-1047954 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.UdpRead()
1064 :ref:`TODO LINK pgfId-1048047 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.SetIpFilter()
1067 :ref:`TODO LINK pgfId-1048319 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.Arp()
1068 :ref:`TODO LINK pgfId-1048386 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.SetParameters()
1070 :ref:`TODO LINK pgfId-1048461 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.SetStationIp()
1071 :ref:`TODO LINK pgfId-1048532 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_PROTOCOL.SetPackets()
1072 :ref:`TODO LINK pgfId-1048591 in Network_Protocols_SNP_PXE_BIS.rst`
`24.3.1 Netboot6
1073 :ref:`TODO LINK pgfId-1347078 in Network_Protocols_SNP_PXE_BIS.rst`
`24.4 PXE Base Code Callback Protocol
1079 :ref:`TODO LINK pgfId-1048664 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_CALLBACK_PROTOCOL
1080 :ref:`TODO LINK pgfId-1048675 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_PXE_BASE_CODE_CALLBACK.Callback()
1080 :ref:`TODO LINK pgfId-1048721 in Network_Protocols_SNP_PXE_BIS.rst`
`24.5 Boot Integrity Services Protocol
1082 :ref:`TODO LINK pgfId-1048783 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL
1082 :ref:`TODO LINK pgfId-1048800 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL.Initialize()
1084 :ref:`TODO LINK pgfId-1048881 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL.Shutdown()
1087 :ref:`TODO LINK pgfId-1049013 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL.Free()
1088 :ref:`TODO LINK pgfId-1049066 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL.GetBootObjectAuthorizationCertificate()
1089 :ref:`TODO LINK pgfId-1049123 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL.GetBootObjectAuthorizationCheckFlag()
1090 :ref:`TODO LINK pgfId-1049183 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL.GetBootObjectAuthorizationUpdateToken()
1091 :ref:`TODO LINK pgfId-1049233 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL.GetSignatureInfo()
1092 :ref:`TODO LINK pgfId-1049293 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL.UpdateBootObjectAuthorization()
1096 :ref:`TODO LINK pgfId-1049434 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL.VerifyBootObject()
1104 :ref:`TODO LINK pgfId-1049616 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_BIS_PROTOCOL.VerifyObjectWithCredential()
1110 :ref:`TODO LINK pgfId-1049767 in Network_Protocols_SNP_PXE_BIS.rst`
`24.6 DHCP options for ISCSI on IPV6
1116 :ref:`TODO LINK pgfId-1347941 in Network_Protocols_SNP_PXE_BIS.rst`
`24.7 HTTP Boot
1117 :ref:`TODO LINK pgfId-1349084 in Network_Protocols_SNP_PXE_BIS.rst`
`24.7.1 Boot from URL
1117 :ref:`TODO LINK pgfId-1349086 in Network_Protocols_SNP_PXE_BIS.rst`
`24.7.2 Concept configuration for a typical HTTP Boot scenario
1118 :ref:`TODO LINK pgfId-1349114 in Network_Protocols_SNP_PXE_BIS.rst`
`24.7.3 Protocol Layout for UEFI HTTP Boot Client concept
configuration for a typical HTTP Boot scenario
1120 :ref:`TODO LINK pgfId-1349145 in Network_Protocols_SNP_PXE_BIS.rst`
`24.7.4 Concept of Message Exchange in a typical HTTP Boot
scenario (IPv4 in Corporate Environment)
1122 :ref:`TODO LINK pgfId-1349175 in Network_Protocols_SNP_PXE_BIS.rst`
`24.7.5 Concept of Message Exchange in HTTP Boot scenario (IPv6)
1126 :ref:`TODO LINK pgfId-1349257 in Network_Protocols_SNP_PXE_BIS.rst`
`24.7.6 EFI HTTP Boot Callback Protocol
1128 :ref:`TODO LINK pgfId-1352912 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_HTTP_BOOT_CALLBACK_PROTOCOL
1128 :ref:`TODO LINK pgfId-1352914 in Network_Protocols_SNP_PXE_BIS.rst`
`EFI_HTTP_BOOT_CALLBACK_PROTOCOL.Callback()
1128 :ref:`TODO LINK pgfId-1352928 in Network_Protocols_SNP_PXE_BIS.rst`
1131 <Network%20Protocols%20Managed%20Network.htm#pgfId-1049924>`__
:name: network-protocols----managed-network-1131
:class: Heading-1TOC
`25.1 EFI Managed Network Protocol
1131 :ref:`TODO LINK pgfId-1049929 in Network_Protocols_Managed_Network.rst`
`EFI_MANAGED_NETWORK_SERVICE_BINDING_PROTOCOL
1131 :ref:`TODO LINK pgfId-1049944 in Network_Protocols_Managed_Network.rst`
`EFI_MANAGED_NETWORK_PROTOCOL
1131 :ref:`TODO LINK pgfId-1049964 in Network_Protocols_Managed_Network.rst`
`EFI_MANAGED_NETWORK_PROTOCOL.GetModeData()
1133 :ref:`TODO LINK pgfId-1050004 in Network_Protocols_Managed_Network.rst`
`EFI_MANAGED_NETWORK_PROTOCOL.Configure()
1135 :ref:`TODO LINK pgfId-1050078 in Network_Protocols_Managed_Network.rst`
`EFI_MANAGED_NETWORK_PROTOCOL.McastIpToMac()
1137 :ref:`TODO LINK pgfId-1050136 in Network_Protocols_Managed_Network.rst`
`EFI_MANAGED_NETWORK_PROTOCOL.Groups()
1138 :ref:`TODO LINK pgfId-1050192 in Network_Protocols_Managed_Network.rst`
`EFI_MANAGED_NETWORK_PROTOCOL.Transmit()
1139 :ref:`TODO LINK pgfId-1050256 in Network_Protocols_Managed_Network.rst`
`EFI_MANAGED_NETWORK_PROTOCOL.Receive()
1144 :ref:`TODO LINK pgfId-1050426 in Network_Protocols_Managed_Network.rst`
`EFI_MANAGED_NETWORK_PROTOCOL.Cancel()
1145 :ref:`TODO LINK pgfId-1050482 in Network_Protocols_Managed_Network.rst`
`EFI_MANAGED_NETWORK_PROTOCOL.Poll()
1146 :ref:`TODO LINK pgfId-1050522 in Network_Protocols_Managed_Network.rst`
1147 <Network%20Protocols%20Bluetooth.htm#pgfId-1050570>`__
:name: network-protocols----bluetooth-1147
:class: Heading-1TOC
`26.1 EFI Bluetooth Host Controller Protocol
1147 :ref:`TODO LINK pgfId-1356304 in Network_Protocols_Bluetooth.rst`
`EFI_BLUETOOTH_HC_PROTOCOL
1147 :ref:`TODO LINK pgfId-1356306 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_HC_PROTOCOL.SendCommand()
1148 :ref:`TODO LINK pgfId-1356341 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_HC_PROTOCOL.ReceiveEvent()
1149 :ref:`TODO LINK pgfId-1356385 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_HC_PROTOCOL.AsyncReceiveEvent()
1150 :ref:`TODO LINK pgfId-1356429 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_HC_PROTOCOL.SendACLData()
1151 :ref:`TODO LINK pgfId-1356479 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_HC_PROTOCOL.ReceiveACLData()
1152 :ref:`TODO LINK pgfId-1356525 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_HC_PROTOCOL.AsyncReceiveACLData()
1153 :ref:`TODO LINK pgfId-1356569 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_HC_PROTOCOL.SendSCOData()
1154 :ref:`TODO LINK pgfId-1356608 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_HC_PROTOCOL.ReceiveSCOData()
1155 :ref:`TODO LINK pgfId-1356656 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_HC_PROTOCOL.AsyncReceiveSCOData()
1156 :ref:`TODO LINK pgfId-1356700 in Network_Protocols_Bluetooth.rst`
`26.2 EFI Bluetooth Bus Protocol
1157 :ref:`TODO LINK pgfId-1356740 in Network_Protocols_Bluetooth.rst`
`EFI_BLUETOOTH_IO_SERVICE_BINDING_PROTOCOL
1157 :ref:`TODO LINK pgfId-1356742 in Network_Protocols_Bluetooth.rst`
`EFI_BLUETOOTH_IO_PROTOCOL
1157 :ref:`TODO LINK pgfId-1356754 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.GetDeviceInfo
1159 :ref:`TODO LINK pgfId-1356792 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.GetSdpInfo
1160 :ref:`TODO LINK pgfId-1356852 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.L2CapRawSend
1161 :ref:`TODO LINK pgfId-1356883 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.L2CapRawReceive
1162 :ref:`TODO LINK pgfId-1356927 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.L2CapRawAsyncReceive
1163 :ref:`TODO LINK pgfId-1356971 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.L2CapSend
1164 :ref:`TODO LINK pgfId-1357023 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.L2CapReceive
1165 :ref:`TODO LINK pgfId-1357074 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.L2CapAsyncReceive
1166 :ref:`TODO LINK pgfId-1357124 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.L2CapConnect
1167 :ref:`TODO LINK pgfId-1357173 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.L2CapDisconnect
1168 :ref:`TODO LINK pgfId-1357215 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_IO_PROTOCOL.L2CapRegisterService
1169 :ref:`TODO LINK pgfId-1357247 in Network_Protocols_Bluetooth.rst`
`26.3 EFI Bluetooth Configuration Protocol
1170 :ref:`TODO LINK pgfId-1357289 in Network_Protocols_Bluetooth.rst`
`EFI_BLUETOOTH_CONFIG_PROTOCOL
1170 :ref:`TODO LINK pgfId-1357291 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.Init
1171 :ref:`TODO LINK pgfId-1357336 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.Scan
1172 :ref:`TODO LINK pgfId-1357363 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.Connect
1173 :ref:`TODO LINK pgfId-1357420 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.Disconnect
1174 :ref:`TODO LINK pgfId-1357457 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.GetData
1175 :ref:`TODO LINK pgfId-1357496 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.SetData
1177 :ref:`TODO LINK pgfId-1357580 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.GetRemoteData
1178 :ref:`TODO LINK pgfId-1357623 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.RegisterPinCallback
1179 :ref:`TODO LINK pgfId-1357674 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.RegisterGetLinkKeyCallback
1181 :ref:`TODO LINK pgfId-1357738 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.RegisterSetLinkKeyCallback
1182 :ref:`TODO LINK pgfId-1357777 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_CONFIG_PROTOCOL.RegisterLinkConnectCompleteCallback
1183 :ref:`TODO LINK pgfId-1357819 in Network_Protocols_Bluetooth.rst`
`26.4 EFI Bluetooth Attribute Protocol
1185 :ref:`TODO LINK pgfId-1361456 in Network_Protocols_Bluetooth.rst`
`EFI_BLUETOOTH_ATTRIBUTE_PROTOCOL
1185 :ref:`TODO LINK pgfId-1361459 in Network_Protocols_Bluetooth.rst`
`EFI_BLUETOOTH_ATTRIBUTE_SERVICE_BINDING_PROTOCOL
1194 :ref:`TODO LINK pgfId-1364216 in Network_Protocols_Bluetooth.rst`
`26.5 EFI Bluetooth LE Configuration Protocol
1194 :ref:`TODO LINK pgfId-1001227 in Network_Protocols_Bluetooth.rst`
`EFI_BLUETOOTH_LE_CONFIG_PROTOCOL
1194 :ref:`TODO LINK pgfId-1001241 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.Init
1196 :ref:`TODO LINK pgfId-1001678 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.Scan
1196 :ref:`TODO LINK pgfId-1001922 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.Connect
1198 :ref:`TODO LINK pgfId-1002544 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.Disconnect
1200 :ref:`TODO LINK pgfId-1003014 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.GetData
1201 :ref:`TODO LINK pgfId-1003327 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.SetData
1202 :ref:`TODO LINK pgfId-1003725 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.GetRemoteData
1202 :ref:`TODO LINK pgfId-1004056 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.RegisterSmpAuthCallback
1203 :ref:`TODO LINK pgfId-1004439 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.SendSmpAuthData
1205 :ref:`TODO LINK pgfId-1005054 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.RegisterSmpGetDataCallback
1206 :ref:`TODO LINK pgfId-1005364 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.RegisterSmpSetDataCallback
1210 :ref:`TODO LINK pgfId-1006528 in Network_Protocols_Bluetooth.rst`
`BLUETOOTH_LE_CONFIG_PROTOCOL.RegisterLinkConnectCompleteCallback
1211 :ref:`TODO LINK pgfId-1006949 in Network_Protocols_Bluetooth.rst`
Supplicant
1214 :ref:`TODO LINK pgfId-998394 in Network_Protocols_VLAN_and_EAP.rst`
:name: network-protocols----vlan-eap-wi-fi-and-supplicant-1214
:class: Heading-1TOC
`27.1 VLAN Configuration Protocol
1214 :ref:`TODO LINK pgfId-998395 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_VLAN_CONFIG_PROTOCOL
1214 :ref:`TODO LINK pgfId-998397 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_VLAN_CONFIG_PROTOCOL.Set ()
1214 :ref:`TODO LINK pgfId-998417 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_VLAN_CONFIG_PROTOCOL.Find()
1215 :ref:`TODO LINK pgfId-998456 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_VLAN_CONFIG_PROTOCOL.Remove ()
1217 :ref:`TODO LINK pgfId-998503 in Network_Protocols_VLAN_and_EAP.rst`
`27.2 EAP Protocol
1217 :ref:`TODO LINK pgfId-998535 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_PROTOCOL
1217 :ref:`TODO LINK pgfId-998538 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP.SetDesiredAuthMethod()
1218 :ref:`TODO LINK pgfId-998571 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP.RegisterAuthMethod()
1219 :ref:`TODO LINK pgfId-998611 in Network_Protocols_VLAN_and_EAP.rst`
`27.2.1 EAPManagement Protocol
1221 :ref:`TODO LINK pgfId-998674 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT_PROTOCOL
1221 :ref:`TODO LINK pgfId-998676 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT.GetSystemConfiguration()
1222 :ref:`TODO LINK pgfId-998710 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT.SetSystemConfiguration()
1223 :ref:`TODO LINK pgfId-998761 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT.InitializePort()
1224 :ref:`TODO LINK pgfId-998788 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT.UserLogon()
1224 :ref:`TODO LINK pgfId-998814 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT.UserLogoff()
1225 :ref:`TODO LINK pgfId-998839 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT.GetSupplicantStatus()
1225 :ref:`TODO LINK pgfId-998864 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT.SetSupplicantConfiguration()
1228 :ref:`TODO LINK pgfId-998935 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT.GetSupplicantStatistics()
1228 :ref:`TODO LINK pgfId-998967 in Network_Protocols_VLAN_and_EAP.rst`
`27.2.2 EFI EAP Management2 Protocol
1230 :ref:`TODO LINK pgfId-999040 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT2_PROTOCOL
1230 :ref:`TODO LINK pgfId-999043 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_MANAGEMENT2_PROTOCOL.GetKey()
1231 :ref:`TODO LINK pgfId-999062 in Network_Protocols_VLAN_and_EAP.rst`
`27.2.3 EFI EAP Configuration Protocol
1232 :ref:`TODO LINK pgfId-999102 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_CONFIGURATION_PROTOCOL
1232 :ref:`TODO LINK pgfId-999105 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_CONFIGURATION_PROTOCOL.SetData()
1232 :ref:`TODO LINK pgfId-999126 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_EAP_CONFIGURATION_PROTOCOL.GetData()
1235 :ref:`TODO LINK pgfId-999213 in Network_Protocols_VLAN_and_EAP.rst`
`27.3 EFI Wireless MAC Connection Protocol
1236 :ref:`TODO LINK pgfId-999258 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_WIRELESS_MAC_CONNECTION_PROTOCOL
1236 :ref:`TODO LINK pgfId-999261 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_WIRELESS_MAC_CONNECTION_PROTOCOL.Scan()
1237 :ref:`TODO LINK pgfId-999288 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_WIRELESS_MAC_CONNECTION_PROTOCOL.Associate()
1247 :ref:`TODO LINK pgfId-999649 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_WIRELESS_MAC_CONNECTION_PROTOCOL.Disassociate()
1252 :ref:`TODO LINK pgfId-999810 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_WIRELESS_MAC_CONNECTION_PROTOCOL.Authenticate()
1254 :ref:`TODO LINK pgfId-999909 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_WIRELESS_MAC_CONNECTION_PROTOCOL.Deauthenticate()
1258 :ref:`TODO LINK pgfId-1000036 in Network_Protocols_VLAN_and_EAP.rst`
`27.4 EFI Wireless MAC Connection II Protocol
1259 :ref:`TODO LINK pgfId-1000108 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_WIRELESS_MAC_CONNECTION_II_PROTOCOL
1259 :ref:`TODO LINK pgfId-1000111 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_WIRELESS_MAC_CONNECTION_II_PROTOCOL.GetNetworks()
1260 :ref:`TODO LINK pgfId-1000130 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_WIRELESS_MAC_CONNECTION_II_PROTOCOL.ConnectNetwork()
1264 :ref:`TODO LINK pgfId-1000293 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_WIRELESS_MAC_CONNECTION_II_PROTOCOL.DisconnectNetwork()
1268 :ref:`TODO LINK pgfId-1000387 in Network_Protocols_VLAN_and_EAP.rst`
`27.5 EFI Supplicant Protocol
1269 :ref:`TODO LINK pgfId-1000443 in Network_Protocols_VLAN_and_EAP.rst`
`27.5.1 Supplicant Service Binding Protocol
1269 :ref:`TODO LINK pgfId-1000445 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_SUPPLICANT_SERVICE_BINDING_PROTOCOL
1269 :ref:`TODO LINK pgfId-1000446 in Network_Protocols_VLAN_and_EAP.rst`
`27.5.2 Supplicant Protocol
1270 :ref:`TODO LINK pgfId-1000455 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_SUPPLICANT_PROTOCOL
1270 :ref:`TODO LINK pgfId-1000458 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_SUPPLICANT_PROTOCOL.BuildResponsePacket()
1270 :ref:`TODO LINK pgfId-1000483 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_SUPPLICANT_PROTOCOL.ProcessPacket()
1272 :ref:`TODO LINK pgfId-1000528 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_SUPPLICANT_PROTOCOL.SetData()
1273 :ref:`TODO LINK pgfId-1000594 in Network_Protocols_VLAN_and_EAP.rst`
`EFI_SUPPLICANT_PROTOCOL.GetData()
1278 :ref:`TODO LINK pgfId-1000801 in Network_Protocols_VLAN_and_EAP.rst`
Configurations
1280 :ref:`TODO LINK pgfId-1263179 in Network_Protocols_TCP_IP_and_Configuration.rst`
:name: network-protocols---tcp-ip-ipsec-ftp-tls-and-configurations-1280
:class: Heading-1TOC
`28.1 EFI TCPv4 Protocol
1280 :ref:`TODO LINK pgfId-1052138 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.1.1 TCP4 Service Binding Protocol
1280 :ref:`TODO LINK pgfId-1052146 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_SERVICE_BINDING_PROTOCOL
1280 :ref:`TODO LINK pgfId-1356476 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.1.2 TCP4 Protocol
1280 :ref:`TODO LINK pgfId-1052227 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL
1280 :ref:`TODO LINK pgfId-1356486 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL.GetModeData()
1282 :ref:`TODO LINK pgfId-1052276 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL.Configure()
1286 :ref:`TODO LINK pgfId-1052431 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL.Routes()
1288 :ref:`TODO LINK pgfId-1052507 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL.Connect()
1289 :ref:`TODO LINK pgfId-1052589 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL.Accept()
1292 :ref:`TODO LINK pgfId-1052680 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL.Transmit()
1293 :ref:`TODO LINK pgfId-1052756 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL.Receive()
1297 :ref:`TODO LINK pgfId-1052910 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL.Close()
1299 :ref:`TODO LINK pgfId-1052989 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL.Cancel()
1300 :ref:`TODO LINK pgfId-1053062 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP4_PROTOCOL.Poll()
1301 :ref:`TODO LINK pgfId-1053110 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.2 EFI TCPv6 Protocol
1302 :ref:`TODO LINK pgfId-1053156 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.2.1 TCPv6 Service Binding Protocol
1302 :ref:`TODO LINK pgfId-1347019 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_SERVICE_BINDING_PROTOCOL
1302 :ref:`TODO LINK pgfId-1350002 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.2.2 TCPv6 Protocol
1303 :ref:`TODO LINK pgfId-1347078 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_PROTOCOL
1303 :ref:`TODO LINK pgfId-1350015 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_PROTOCOL.GetModeData()
1304 :ref:`TODO LINK pgfId-1347113 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_PROTOCOL.Configure()
1309 :ref:`TODO LINK pgfId-1347239 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_PROTOCOL.Connect()
1310 :ref:`TODO LINK pgfId-1347302 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_PROTOCOL.Accept()
1312 :ref:`TODO LINK pgfId-1347385 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_PROTOCOL.Transmit()
1314 :ref:`TODO LINK pgfId-1347453 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_PROTOCOL.Receive()
1318 :ref:`TODO LINK pgfId-1347596 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_PROTOCOL.Close()
1320 :ref:`TODO LINK pgfId-1347664 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_PROTOCOL.Cancel()
1321 :ref:`TODO LINK pgfId-1347729 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TCP6_PROTOCOL.Poll()
1322 :ref:`TODO LINK pgfId-1347766 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.3 EFI IPv4 Protocol
1323 :ref:`TODO LINK pgfId-1347011 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.3.1 IP4 Service Binding Protocol
1323 :ref:`TODO LINK pgfId-1053173 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_SERVICE_BINDING_PROTOCOL
1323 :ref:`TODO LINK pgfId-1350186 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.3.2 IP4 Protocol
1324 :ref:`TODO LINK pgfId-1053245 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_PROTOCOL
1324 :ref:`TODO LINK pgfId-1350203 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_PROTOCOL.GetModeData()
1325 :ref:`TODO LINK pgfId-1053290 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_PROTOCOL.Configure()
1330 :ref:`TODO LINK pgfId-1053442 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_PROTOCOL.Groups()
1331 :ref:`TODO LINK pgfId-1053516 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_PROTOCOL.Routes()
1332 :ref:`TODO LINK pgfId-1053586 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_PROTOCOL.Transmit()
1333 :ref:`TODO LINK pgfId-1053665 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_PROTOCOL.Receive()
1339 :ref:`TODO LINK pgfId-1362773 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_PROTOCOL.Cancel()
1341 :ref:`TODO LINK pgfId-1053969 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_PROTOCOL.Poll()
1341 :ref:`TODO LINK pgfId-1054017 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.4 EFI IPv4 Configuration Protocol
1342 :ref:`TODO LINK pgfId-1054071 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_CONFIG_PROTOCOL
1342 :ref:`TODO LINK pgfId-1054079 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_CONFIG_PROTOCOL.Start()
1343 :ref:`TODO LINK pgfId-1054121 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_CONFIG_PROTOCOL.Stop()
1345 :ref:`TODO LINK pgfId-1054195 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_CONFIG_PROTOCOL.GetData()
1346 :ref:`TODO LINK pgfId-1054238 in Network_Protocols_TCP_IP_and_Configuration.rst`
`Related Definitions
1347 :ref:`TODO LINK pgfId-1054263 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.5 EFI IPv4 Configuration II Protocol
1347 :ref:`TODO LINK pgfId-1365617 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_CONFIG2_PROTOCOL
1347 :ref:`TODO LINK pgfId-1365622 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_CONFIG2_PROTOCOL.SetData()
1348 :ref:`TODO LINK pgfId-1365650 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_CONFIG2_PROTOCOL.GetData()
1353 :ref:`TODO LINK pgfId-1365786 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_CONFIG2_PROTOCOL.RegisterDataNotify ()
1355 :ref:`TODO LINK pgfId-1365837 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP4_CONFIG2_PROTOCOL.UnregisterDataNotify ()
1355 :ref:`TODO LINK pgfId-1365879 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.6 EFI IPv6 Protocol
1356 :ref:`TODO LINK pgfId-1349885 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.6.1 IPv6 Service Binding Protocol
1356 :ref:`TODO LINK pgfId-1348016 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_SERVICE_BINDING_PROTOCOL
1356 :ref:`TODO LINK pgfId-1349909 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.6.2 IPv6 Protocol
1357 :ref:`TODO LINK pgfId-1363275 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_PROTOCOL
1357 :ref:`TODO LINK pgfId-1363240 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_PROTOCOL.GetModeData()
1358 :ref:`TODO LINK pgfId-1348097 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_PROTOCOL.Configure()
1366 :ref:`TODO LINK pgfId-1348354 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_PROTOCOL.Groups()
1367 :ref:`TODO LINK pgfId-1348423 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_PROTOCOL.Routes()
1368 :ref:`TODO LINK pgfId-1348494 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_PROTOCOL.Neighbors()
1369 :ref:`TODO LINK pgfId-1348561 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_PROTOCOL.Transmit()
1371 :ref:`TODO LINK pgfId-1348630 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_PROTOCOL.Receive()
1377 :ref:`TODO LINK pgfId-1354416 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_PROTOCOL.Cancel()
1378 :ref:`TODO LINK pgfId-1348923 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_PROTOCOL.Poll()
1379 :ref:`TODO LINK pgfId-1348976 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.7 EFI IPv6 Configuration Protocol
1379 :ref:`TODO LINK pgfId-1347993 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_CONFIG_PROTOCOL
1379 :ref:`TODO LINK pgfId-1349379 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_CONFIG_PROTOCOL.SetData()
1380 :ref:`TODO LINK pgfId-1349402 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_CONFIG_PROTOCOL.GetData()
1386 :ref:`TODO LINK pgfId-1349559 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_CONFIG_PROTOCOL.RegisterDataNotify ()
1387 :ref:`TODO LINK pgfId-1349609 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IP6_CONFIG_PROTOCOL.UnregisterDataNotify ()
1388 :ref:`TODO LINK pgfId-1349650 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.8 IPsec
1389 :ref:`TODO LINK pgfId-1347994 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.8.1 IPsec Overview
1389 :ref:`TODO LINK pgfId-1357688 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.8.2 EFI IPsec Configuration Protocol
1390 :ref:`TODO LINK pgfId-1357623 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IPSEC_CONFIG_PROTOCOL
1390 :ref:`TODO LINK pgfId-1356948 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IPSEC_CONFIG_PROTOCOL.SetData()
1391 :ref:`TODO LINK pgfId-1356974 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IPSEC_CONFIG_PROTOCOL.GetData()
1403 :ref:`TODO LINK pgfId-1357323 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IPSEC_CONFIG_PROTOCOL.GetNextSelector()
1405 :ref:`TODO LINK pgfId-1357364 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IPSEC_CONFIG_PROTOCOL.RegisterDataNotify ()
1406 :ref:`TODO LINK pgfId-1357409 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IPSEC_CONFIG_PROTOCOL.UnregisterDataNotify ()
1407 :ref:`TODO LINK pgfId-1357441 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.8.3 EFI IPsec Protocol
1407 :ref:`TODO LINK pgfId-1356941 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IPSEC_PROTOCOL <Network%20Protocols%20TCP%20IP%20and%20Configuration.htm#pgfId-1360875>`__
1408
`EFI_IPSEC_PROTOCOL.Process()
1408 :ref:`TODO LINK pgfId-1360891 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.8.4 EFI IPsec2 Protocol
1410 :ref:`TODO LINK pgfId-1361962 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IPSEC2_PROTOCOL
1410 :ref:`TODO LINK pgfId-1361965 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_IPSEC2_PROTOCOL.ProcessExt()
1411 :ref:`TODO LINK pgfId-1361983 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.9 Network Protocol - EFI FTP Protocol
1413 :ref:`TODO LINK pgfId-1360851 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_FTP4_SERVICE_BINDING_PROTOCOL Summary
1413 :ref:`TODO LINK pgfId-1344606 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_FTP4_PROTOCOL
1414 :ref:`TODO LINK pgfId-1344619 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_FTP4_PROTOCOL.GetModeData()
1415 :ref:`TODO LINK pgfId-1344646 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_FTP4_PROTOCOL.Connect()
1415 :ref:`TODO LINK pgfId-1345292 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_FTP4_PROTOCOL.Close()
1417 :ref:`TODO LINK pgfId-1345799 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_FTP4_PROTOCOL.Configure()
1418 :ref:`TODO LINK pgfId-1345906 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_FTP4_PROTOCOL.ReadFile()
1420 :ref:`TODO LINK pgfId-1344826 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_FTP4_PROTOCOL.WriteFile()
1423 :ref:`TODO LINK pgfId-1344911 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_FTP4_PROTOCOL.ReadDirectory()
1424 :ref:`TODO LINK pgfId-1344943 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_FTP4_PROTOCOL.Poll()
1425 :ref:`TODO LINK pgfId-1344974 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.10 EFI TLS Protocols
1426 :ref:`TODO LINK pgfId-1363790 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.10.1 EFI TLS Service Binding Protocol
1426 :ref:`TODO LINK pgfId-1364498 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TLS_SERVICE_BINDING_PROTOCOL
1426 :ref:`TODO LINK pgfId-1363819 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.10.2 EFI TLS Protocol
1426 :ref:`TODO LINK pgfId-1364576 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TLS_PROTOCOL
1426 :ref:`TODO LINK pgfId-1363831 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TLS_PROTOCOL.SetSessionData ()
1427 :ref:`TODO LINK pgfId-1363859 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TLS_PROTOCOL.GetSessionData ()
1434 :ref:`TODO LINK pgfId-1364045 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TLS_PROTOCOL.BuildResponsePacket ()
1435 :ref:`TODO LINK pgfId-1364095 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TLS_PROTOCOL.ProcessPacket ()
1436 :ref:`TODO LINK pgfId-1364141 in Network_Protocols_TCP_IP_and_Configuration.rst`
`28.10.3 EFI TLS Configuration Protocol
1438 :ref:`TODO LINK pgfId-1364211 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TLS_CONFIGURATION_PROTOCOL
1438 :ref:`TODO LINK pgfId-1364213 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TLS_CONFIGURATION_PROTOCOL.SetData()
1439 :ref:`TODO LINK pgfId-1364238 in Network_Protocols_TCP_IP_and_Configuration.rst`
`EFI_TLS_CONFIGURATION_PROTOCOL.GetData()
1440 :ref:`TODO LINK pgfId-1364300 in Network_Protocols_TCP_IP_and_Configuration.rst`
1442 <Network%20Protocols%20ARP%20and%20DHCP.htm#pgfId-1050570>`__
:name: network-protocols----arp-dhcp-dns-http-and-rest-1442
:class: Heading-1TOC
`29.1 ARP Protocol
1442 :ref:`TODO LINK pgfId-1050575 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_ARP_SERVICE_BINDING_PROTOCOL
1442 :ref:`TODO LINK pgfId-1050593 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_ARP_PROTOCOL
1443 :ref:`TODO LINK pgfId-1050631 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_ARP_PROTOCOL.Configure()
1444 :ref:`TODO LINK pgfId-1050694 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_ARP_PROTOCOL.Add()
1446 :ref:`TODO LINK pgfId-1050779 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_ARP_PROTOCOL.Find()
1448 :ref:`TODO LINK pgfId-1050861 in Network_Protocols_ARP_and_DHCP.rst`
`Related Definitions
1449 :ref:`TODO LINK pgfId-1050905 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_ARP_PROTOCOL.Delete()
1449 :ref:`TODO LINK pgfId-1050962 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_ARP_PROTOCOL.Flush()
1450 :ref:`TODO LINK pgfId-1051014 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_ARP_PROTOCOL.Request()
1451 :ref:`TODO LINK pgfId-1051060 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_ARP_PROTOCOL.Cancel()
1452 :ref:`TODO LINK pgfId-1051133 in Network_Protocols_ARP_and_DHCP.rst`
`29.2 EFI DHCPv4 Protocol
1453 :ref:`TODO LINK pgfId-1051189 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_SERVICE_BINDING_PROTOCOL
1453 :ref:`TODO LINK pgfId-1051200 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_PROTOCOL
1454 :ref:`TODO LINK pgfId-1051224 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_PROTOCOL.GetModeData()
1455 :ref:`TODO LINK pgfId-1051271 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_PROTOCOL.Configure()
1458 :ref:`TODO LINK pgfId-1051437 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_PROTOCOL.Start()
1465 :ref:`TODO LINK pgfId-1051705 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_PROTOCOL.RenewRebind()
1466 :ref:`TODO LINK pgfId-1051772 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_PROTOCOL.Release()
1467 :ref:`TODO LINK pgfId-1051829 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_PROTOCOL.Stop()
1468 :ref:`TODO LINK pgfId-1051874 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_PROTOCOL.Build()
1468 :ref:`TODO LINK pgfId-1051909 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_PROTOCOL.TransmitReceive()
1470 :ref:`TODO LINK pgfId-1051968 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP4_PROTOCOL.Parse()
1472 :ref:`TODO LINK pgfId-1052076 in Network_Protocols_ARP_and_DHCP.rst`
`29.3 EFI DHCP6 Protocol
1474 :ref:`TODO LINK pgfId-998481 in Network_Protocols_ARP_and_DHCP.rst`
`29.3.1 DHCP6 Service Binding Protocol
1474 :ref:`TODO LINK pgfId-1344193 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_SERVICE_BINDING_PROTOCOL
1474 :ref:`TODO LINK pgfId-1342957 in Network_Protocols_ARP_and_DHCP.rst`
`29.3.2 DHCP6 Protocol
1474 :ref:`TODO LINK pgfId-1342980 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_PROTOCOL
1474 :ref:`TODO LINK pgfId-1344197 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_PROTOCOL.GetModeData ()
1476 :ref:`TODO LINK pgfId-1343023 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_PROTOCOL.Configure ()
1481 :ref:`TODO LINK pgfId-1343233 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_PROTOCOL.Start ()
1487 :ref:`TODO LINK pgfId-1343416 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_PROTOCOL.InfoRequest ()
1488 :ref:`TODO LINK pgfId-1345295 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_PROTOCOL.RenewRebind ()
1491 :ref:`TODO LINK pgfId-1345654 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_PROTOCOL.Decline ()
1492 :ref:`TODO LINK pgfId-1343636 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_PROTOCOL.Release ()
1494 :ref:`TODO LINK pgfId-1345795 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_PROTOCOL.Stop ()
1495 :ref:`TODO LINK pgfId-1343751 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DHCP6_PROTOCOL.Parse ()
1496 :ref:`TODO LINK pgfId-1343786 in Network_Protocols_ARP_and_DHCP.rst`
`29.4 EFI DNSv4 Protocol
1497 :ref:`TODO LINK pgfId-1348039 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS4_SERVICE_BINDING_PROTOCOL
1497 :ref:`TODO LINK pgfId-1348045 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS4_PROTOCOL
1498 :ref:`TODO LINK pgfId-1348060 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS4_PROTOCOL.GetModeData()
1499 :ref:`TODO LINK pgfId-1348086 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS4_PROTOCOL.Configure()
1501 :ref:`TODO LINK pgfId-1348183 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS4_PROTOCOL.HostNameToIp()
1502 :ref:`TODO LINK pgfId-1348225 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS4_PROTOCOL.IpToHostName()
1505 :ref:`TODO LINK pgfId-1348343 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS4_PROTOCOL.GeneralLookUp()
1506 :ref:`TODO LINK pgfId-1348394 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS4_PROTOCOL.UpdateDnsCache()
1507 :ref:`TODO LINK pgfId-1348449 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS4_PROTOCOL.Poll()
1508 :ref:`TODO LINK pgfId-1348491 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS4_PROTOCOL.Cancel()
1509 :ref:`TODO LINK pgfId-1348531 in Network_Protocols_ARP_and_DHCP.rst`
`29.5 EFI DNSv6 Protocol
1510 :ref:`TODO LINK pgfId-1348683 in Network_Protocols_ARP_and_DHCP.rst`
`29.5.1 DNS6 Service Binding Protocol
1510 :ref:`TODO LINK pgfId-1352908 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS6_SERVICE_BINDING_PROTOCOL
1510 :ref:`TODO LINK pgfId-1348689 in Network_Protocols_ARP_and_DHCP.rst`
`29.5.2 DNS6 Protocol
1511 :ref:`TODO LINK pgfId-1352946 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS6_PROTOCOL
1511 :ref:`TODO LINK pgfId-1348704 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS6_PROTOCOL.GetModeData()
1512 :ref:`TODO LINK pgfId-1348730 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS6_PROTOCOL.Configure()
1515 :ref:`TODO LINK pgfId-1348821 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS6_PROTOCOL.HostNameToIp()
1516 :ref:`TODO LINK pgfId-1348866 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS6_PROTOCOL.IpToHostName()
1520 :ref:`TODO LINK pgfId-1348996 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS6_PROTOCOL.GeneralLookUp()
1520 :ref:`TODO LINK pgfId-1349051 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS6_PROTOCOL.UpdateDnsCache()
1522 :ref:`TODO LINK pgfId-1349105 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS6_PROTOCOL.POLL()
1522 :ref:`TODO LINK pgfId-1349151 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_DNS6_PROTOCOL.Cancel()
1523 :ref:`TODO LINK pgfId-1349193 in Network_Protocols_ARP_and_DHCP.rst`
`29.6 EFI HTTP Protocols
1524 :ref:`TODO LINK pgfId-1349375 in Network_Protocols_ARP_and_DHCP.rst`
`29.6.1 HTTP Service Binding Protocol
1524 :ref:`TODO LINK pgfId-1349379 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_SERVICE_BINDING_PROTOCOL
1524 :ref:`TODO LINK pgfId-1349380 in Network_Protocols_ARP_and_DHCP.rst`
`29.6.2 EFI HTTP Protocol Specific Definitions
1525 :ref:`TODO LINK pgfId-1349392 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_PROTOCOL
1525 :ref:`TODO LINK pgfId-1357922 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_PROTOCOL.GetModeData()
1526 :ref:`TODO LINK pgfId-1349418 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_PROTOCOL.Configure()
1528 :ref:`TODO LINK pgfId-1349500 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_PROTOCOL.Request()
1529 :ref:`TODO LINK pgfId-1349555 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_PROTOCOL.Cancel()
1534 :ref:`TODO LINK pgfId-1349729 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_PROTOCOL.Response()
1535 :ref:`TODO LINK pgfId-1349773 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_PROTOCOL.Poll()
1536 :ref:`TODO LINK pgfId-1349819 in Network_Protocols_ARP_and_DHCP.rst`
`29.6.3 HTTP Utilities Protocol
1543 :ref:`TODO LINK pgfId-1350418 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_UTILITIES_PROTOCOL
1543 :ref:`TODO LINK pgfId-1350275 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_UTILITIES_PROTOCOL.Build()
1543 :ref:`TODO LINK pgfId-1350295 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_HTTP_UTILITIES_PROTOCOL.Parse()
1545 :ref:`TODO LINK pgfId-1350342 in Network_Protocols_ARP_and_DHCP.rst`
`29.7 EFI REST Support Overview
1546 :ref:`TODO LINK pgfId-1347657 in Network_Protocols_ARP_and_DHCP.rst`
`29.7.1 EFI REST Protocol
1551 :ref:`TODO LINK pgfId-1366230 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_PROTOCOL
1551 :ref:`TODO LINK pgfId-1357949 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_PROTOCOL.SendReceive()
1551 :ref:`TODO LINK pgfId-1347679 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_PROTOCOL.GetServiceTime()
1553 :ref:`TODO LINK pgfId-1347716 in Network_Protocols_ARP_and_DHCP.rst`
`29.7.2 EFI REST EX Protocol
1553 :ref:`TODO LINK pgfId-1367073 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_EX_SERVICE_BINDING_PROTOCOL
1553 :ref:`TODO LINK pgfId-1367152 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_EX_PROTOCOL
1554 :ref:`TODO LINK pgfId-1367168 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_EX_PROTOCOL.SendReceive()
1555 :ref:`TODO LINK pgfId-1367202 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_EX_PROTOCOL.GetService()
1556 :ref:`TODO LINK pgfId-1368003 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_EX_PROTOCOL.GetModeData()
1560 :ref:`TODO LINK pgfId-1368132 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_EX_PROTOCOL.Configure()
1561 :ref:`TODO LINK pgfId-1368163 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_EX_PROTOCOL.AsyncSendReceive()
1563 :ref:`TODO LINK pgfId-1368197 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_EX_PROTOCOL.EventService()
1566 :ref:`TODO LINK pgfId-1368255 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_EX_PROTOCOL.EventService()
1574 :ref:`TODO LINK pgfId-1376123 in Network_Protocols_ARP_and_DHCP.rst`
`29.7.3 EFI REST JSON Resource to C Structure Converter
1576 :ref:`TODO LINK pgfId-1378756 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_JSON_STRUCTURE.Register ()
1577 :ref:`TODO LINK pgfId-1378793 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_JSON_STRUCTURE.ToStructure ()
1579 :ref:`TODO LINK pgfId-1378888 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_JSON_STRUCTURE.ToJson ()
1581 :ref:`TODO LINK pgfId-1378957 in Network_Protocols_ARP_and_DHCP.rst`
`EFI_REST_JSON_STRUCTURE.DestroyStructure ()
1583 :ref:`TODO LINK pgfId-1379000 in Network_Protocols_ARP_and_DHCP.rst`
1584 <Network%20Protocols%20UDP%20and%20MTFTP.htm#pgfId-1350259>`__
:name: network-protocols----udp-and-mtftp-1584
:class: Heading-1TOC
`30.1 EFI UDP Protocol
1584 :ref:`TODO LINK pgfId-1351225 in Network_Protocols_UDP_and_MTFTP.rst`
`30.1.1 UDP4 Service Binding Protocol
1584 :ref:`TODO LINK pgfId-1351111 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP4_SERVICE_BINDING_PROTOCOL
1584 :ref:`TODO LINK pgfId-1351107 in Network_Protocols_UDP_and_MTFTP.rst`
`30.1.2 UDP4 Protocol
1584 :ref:`TODO LINK pgfId-1054418 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP4_PROTOCOL
1584 :ref:`TODO LINK pgfId-1054424 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP4_PROTOCOL.GetModeData()
1586 :ref:`TODO LINK pgfId-1054468 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP4_PROTOCOL.Configure()
1588 :ref:`TODO LINK pgfId-1054571 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP4_PROTOCOL.Groups()
1590 :ref:`TODO LINK pgfId-1054646 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP4_PROTOCOL.Routes()
1591 :ref:`TODO LINK pgfId-1054712 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP4_PROTOCOL.Transmit()
1593 :ref:`TODO LINK pgfId-1054791 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP4_PROTOCOL.Receive()
1598 :ref:`TODO LINK pgfId-1054995 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP4_PROTOCOL.Cancel()
1600 :ref:`TODO LINK pgfId-1055064 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP4_PROTOCOL.Poll()
1600 :ref:`TODO LINK pgfId-1055112 in Network_Protocols_UDP_and_MTFTP.rst`
`30.2 EFI UDPv6 Protocol
1601 :ref:`TODO LINK pgfId-1346130 in Network_Protocols_UDP_and_MTFTP.rst`
`30.2.1 UDP6 Service Binding Protocol
1601 :ref:`TODO LINK pgfId-1346181 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP6_SERVICE_BINDING_PROTOCOL
1601 :ref:`TODO LINK pgfId-1343866 in Network_Protocols_UDP_and_MTFTP.rst`
`30.2.2 EFI UDP6 Protocol
1602 :ref:`TODO LINK pgfId-1353577 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP6_PROTOCOL
1602 :ref:`TODO LINK pgfId-1343925 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP6_PROTOCOL.GetModeData()
1603 :ref:`TODO LINK pgfId-1343960 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP6_PROTOCOL.Configure()
1606 :ref:`TODO LINK pgfId-1344040 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP6_PROTOCOL.Groups()
1607 :ref:`TODO LINK pgfId-1344098 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP6_PROTOCOL.Transmit()
1608 :ref:`TODO LINK pgfId-1344153 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP6_PROTOCOL.Receive()
1614 :ref:`TODO LINK pgfId-1344357 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP6_PROTOCOL.Cancel()
1615 :ref:`TODO LINK pgfId-1344419 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_UDP6_PROTOCOL.Poll()
1615 :ref:`TODO LINK pgfId-1344461 in Network_Protocols_UDP_and_MTFTP.rst`
`30.3 EFI MTFTPv4 Protocol
1616 :ref:`TODO LINK pgfId-1351188 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP4_SERVICE_BINDING_PROTOCOL
1616 :ref:`TODO LINK pgfId-1351165 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP4_PROTOCOL
1617 :ref:`TODO LINK pgfId-1055210 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP4_PROTOCOL.GetModeData()
1618 :ref:`TODO LINK pgfId-1055254 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP4_PROTOCOL.Configure()
1621 :ref:`TODO LINK pgfId-1055343 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP4_PROTOCOL.GetInfo()
1622 :ref:`TODO LINK pgfId-1055414 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP4_PROTOCOL.ParseOptions()
1631 :ref:`TODO LINK pgfId-1055928 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP4_PROTOCOL.ReadFile()
1632 :ref:`TODO LINK pgfId-1055989 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP4_PROTOCOL.WriteFile()
1637 :ref:`TODO LINK pgfId-1056208 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP4_PROTOCOL.ReadDirectory()
1639 :ref:`TODO LINK pgfId-1056291 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP4_PROTOCOL.POLL()
1640 :ref:`TODO LINK pgfId-1351363 in Network_Protocols_UDP_and_MTFTP.rst`
`30.4 EFI MTFTPv6 Protocol
1641 :ref:`TODO LINK pgfId-1344687 in Network_Protocols_UDP_and_MTFTP.rst`
`30.4.1 MTFTP6 Service Binding Protocol
1641 :ref:`TODO LINK pgfId-1344695 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP6_SERVICE_BINDING_PROTOCOL
1641 :ref:`TODO LINK pgfId-1348106 in Network_Protocols_UDP_and_MTFTP.rst`
`30.4.2 MTFTP6 Protocol
1642 :ref:`TODO LINK pgfId-1344710 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP6_PROTOCOL
1642 :ref:`TODO LINK pgfId-1348110 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP6_PROTOCOL.GetModeData()
1643 :ref:`TODO LINK pgfId-1344741 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP6_PROTOCOL.Configure()
1645 :ref:`TODO LINK pgfId-1344811 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP6_PROTOCOL.GetInfo()
1646 :ref:`TODO LINK pgfId-1344866 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP6_PROTOCOL.ParseOptions()
1654 :ref:`TODO LINK pgfId-1345360 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP6_PROTOCOL.ReadFile()
1656 :ref:`TODO LINK pgfId-1345417 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP6_PROTOCOL.WriteFile()
1661 :ref:`TODO LINK pgfId-1345630 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP6_PROTOCOL.ReadDirectory()
1662 :ref:`TODO LINK pgfId-1345708 in Network_Protocols_UDP_and_MTFTP.rst`
`EFI_MTFTP6_PROTOCOL.Poll()
1664 :ref:`TODO LINK pgfId-1345787 in Network_Protocols_UDP_and_MTFTP.rst`
1666 <EFI%20Redfish%20Service%20Support.htm#pgfId-1345473>`__
:name: efi-redfish-service-support-1666
:class: Heading-1TOC
`31.1 EFI Redfish Discover Protocol
1666 :ref:`TODO LINK pgfId-1345474 in EFI_Redfish_Service_Support.rst`
`31.1.1 Overview
1666 :ref:`TODO LINK pgfId-1357178 in EFI_Redfish_Service_Support.rst`
`31.1.2 EFI Redfish Discover Driver
1667 :ref:`TODO LINK pgfId-1350862 in EFI_Redfish_Service_Support.rst`
`31.1.3 EFI Redfish Discover Client
1668 :ref:`TODO LINK pgfId-1357975 in EFI_Redfish_Service_Support.rst`
`31.1.4 EFI Redfish Discover Protocol
1670 :ref:`TODO LINK pgfId-1357997 in EFI_Redfish_Service_Support.rst`
`EFI_REDFISH_DISCOVER_PROTOCOL.GetNetworkInterfaceList ()
1670 :ref:`TODO LINK pgfId-1358024 in EFI_Redfish_Service_Support.rst`
`EFI_REDFISH_DISCOVER_PROTOCOL.AcquireRedfishService ()
1672 :ref:`TODO LINK pgfId-1358074 in EFI_Redfish_Service_Support.rst`
`EFI_REDFISH_DISCOVER_PROTOCOL.AbortAcquireRedfishService ()
1677 :ref:`TODO LINK pgfId-1358210 in EFI_Redfish_Service_Support.rst`
`EFI_REDFISH_DISCOVER_PROTOCOL.ReleaseRedfishService ()
1678 :ref:`TODO LINK pgfId-1358234 in EFI_Redfish_Service_Support.rst`
`31.1.5 Implementation Examples
1679 :ref:`TODO LINK pgfId-1358261 in EFI_Redfish_Service_Support.rst`
`31.2 EFI Redfish JSON Structure Converter
1681 :ref:`TODO LINK pgfId-1361310 in EFI_Redfish_Service_Support.rst`
`31.2.1 The Guidance of Writing EFI Redfish JSON Structure
Converter
1681 :ref:`TODO LINK pgfId-1361311 in EFI_Redfish_Service_Support.rst`
1684 <Secure%20Boot%20and%20Driver%20Signing.htm#pgfId-1345473>`__
:name: secure-boot-and-driver-signing-1684
:class: Heading-1TOC
`32.1 Secure Boot
1684 :ref:`TODO LINK pgfId-1345474 in Secure_Boot_and_Driver_Signing.rst`
`EFI_AUTHENTICATION_INFO_PROTOCOL
1684 :ref:`TODO LINK pgfId-1056445 in Secure_Boot_and_Driver_Signing.rst`
`EFI_AUTHENTICATION_INFO_PROTOCOL.Get()
1684 :ref:`TODO LINK pgfId-1056469 in Secure_Boot_and_Driver_Signing.rst`
`EFI_AUTHENTICATION_INFO_PROTOCOL.Set()
1685 :ref:`TODO LINK pgfId-1056507 in Secure_Boot_and_Driver_Signing.rst`
`32.2 UEFI Driver Signing Overview
1689 :ref:`TODO LINK pgfId-1056836 in Secure_Boot_and_Driver_Signing.rst`
`32.2.1 Digital Signatures
1689 :ref:`TODO LINK pgfId-1056843 in Secure_Boot_and_Driver_Signing.rst`
`32.2.2 Embedded Signatures
1691 :ref:`TODO LINK pgfId-1056867 in Secure_Boot_and_Driver_Signing.rst`
`32.2.3 Creating Image Digests from Images
1692 :ref:`TODO LINK pgfId-1056884 in Secure_Boot_and_Driver_Signing.rst`
`32.2.4 Code Definitions
1692 :ref:`TODO LINK pgfId-1056893 in Secure_Boot_and_Driver_Signing.rst`
`WIN_CERTIFICATE
1693 :ref:`TODO LINK pgfId-1056900 in Secure_Boot_and_Driver_Signing.rst`
`WIN_CERTIFICATE_EFI_PKCS1_15
1694 :ref:`TODO LINK pgfId-1056929 in Secure_Boot_and_Driver_Signing.rst`
`WIN_CERTIFICATE_UEFI_GUID
1695 :ref:`TODO LINK pgfId-1056957 in Secure_Boot_and_Driver_Signing.rst`
`32.3 Firmware/OS Key Exchange: creating trust relationships
1696 :ref:`TODO LINK pgfId-1343615 in Secure_Boot_and_Driver_Signing.rst`
`32.3.1 Enrolling The Platform Key
1698 :ref:`TODO LINK pgfId-1343632 in Secure_Boot_and_Driver_Signing.rst`
`32.3.2 Clearing The Platform Key
1699 :ref:`TODO LINK pgfId-1343636 in Secure_Boot_and_Driver_Signing.rst`
`32.3.3 Transitioning to Audit Mode
1699 :ref:`TODO LINK pgfId-1353242 in Secure_Boot_and_Driver_Signing.rst`
`32.3.4 Transitioning to Deployed Mode
1699 :ref:`TODO LINK pgfId-1353244 in Secure_Boot_and_Driver_Signing.rst`
`32.3.5 Enrolling Key Exchange Keys
1699 :ref:`TODO LINK pgfId-1343639 in Secure_Boot_and_Driver_Signing.rst`
`32.3.6 Platform Firmware Key Storage Requirements
1700 :ref:`TODO LINK pgfId-1344012 in Secure_Boot_and_Driver_Signing.rst`
`32.4 Firmware/OS Key Exchange: passing public keys
1700 :ref:`TODO LINK pgfId-1343652 in Secure_Boot_and_Driver_Signing.rst`
`32.4.1 Signature Database
1700 :ref:`TODO LINK pgfId-1343659 in Secure_Boot_and_Driver_Signing.rst`
`EFI_SIGNATURE_DATA
1700 :ref:`TODO LINK pgfId-1344171 in Secure_Boot_and_Driver_Signing.rst`
`32.4.2 Image Execution Information Table
1706 :ref:`TODO LINK pgfId-1343741 in Secure_Boot_and_Driver_Signing.rst`
`32.5 UEFI Image Validation
1709 :ref:`TODO LINK pgfId-1344598 in Secure_Boot_and_Driver_Signing.rst`
`32.5.1 Overview
1709 :ref:`TODO LINK pgfId-1344599 in Secure_Boot_and_Driver_Signing.rst`
`32.5.2 Authorized User
1710 :ref:`TODO LINK pgfId-1343877 in Secure_Boot_and_Driver_Signing.rst`
`32.5.3 Signature Database Update
1710 :ref:`TODO LINK pgfId-1343881 in Secure_Boot_and_Driver_Signing.rst`
`32.6 Code Definitions
1716 :ref:`TODO LINK pgfId-1343934 in Secure_Boot_and_Driver_Signing.rst`
`32.6.1 UEFI Image Variable GUID & Variable Name
1716 :ref:`TODO LINK pgfId-1343936 in Secure_Boot_and_Driver_Signing.rst`
1717 <HII.htm#pgfId-1091755>`__
:name: human-interface-infrastructure-overview-1717
:class: Heading-1TOC
33.1 Goals 1717 :ref:`TODO LINK pgfId-1000393 in HII.rst`
`33.2 Design Discussion 1718 <HII.htm#pgfId-1002308>`__
33.2.1 Drivers And Applications 1718 :ref:`TODO LINK pgfId-1002357 in HII.rst`
`33.2.2 Localization 1726 <HII.htm#pgfId-1002634>`__
33.2.3 User Input 1727 :ref:`TODO LINK pgfId-1075870 in HII.rst`
`33.2.4 Keyboard Layout 1728 <HII.htm#pgfId-1003238>`__
33.2.5 Forms 1731 :ref:`TODO LINK pgfId-1003797 in HII.rst`
`33.2.6 Strings 1760 <HII.htm#pgfId-1010404>`__
33.2.7 Fonts 1764 :ref:`TODO LINK pgfId-1012019 in HII.rst`
`33.2.8 Images 1770 <HII.htm#pgfId-1012869>`__
33.2.9 HII Database 1771 :ref:`TODO LINK pgfId-1012976 in HII.rst`
`33.2.10 Forms Browser 1772 <HII.htm#pgfId-1013037>`__
33.2.11 Configuration Settings 1776 :ref:`TODO LINK pgfId-1140588 in HII.rst`
`33.2.12 Form Callback Logic 1779 <HII.htm#pgfId-1013341>`__
33.2.13 Driver Model Interaction 1782 :ref:`TODO LINK pgfId-1132634 in HII.rst`
`33.2.14 Human Interface Component Interactions
1783 :ref:`TODO LINK pgfId-1013404 in HII.rst`
`33.2.15 Standards Map Forms 1784 <HII.htm#pgfId-1122883>`__
33.3 Code Definitions 1788 :ref:`TODO LINK pgfId-1089508 in HII.rst`
`33.3.1 Package Lists and Package Headers
1789 :ref:`TODO LINK pgfId-1013578 in HII.rst`
`EFI_HII_PACKAGE_HEADER 1789 <HII.htm#pgfId-1013584>`__
33.3.2 Simplified Font Package 1791 :ref:`TODO LINK pgfId-1014378 in HII.rst`
`33.3.3 Font Package 1794 <HII.htm#pgfId-1015116>`__
33.3.4 Device Path Package 1806 :ref:`TODO LINK pgfId-1017694 in HII.rst`
`33.3.5 GUID Package 1807 <HII.htm#pgfId-1017749>`__
33.3.6 String Package 1807 :ref:`TODO LINK pgfId-1017827 in HII.rst`
`33.3.7 Image Package 1823 <HII.htm#pgfId-1021181>`__
33.3.8 Forms Package 1840 :ref:`TODO LINK pgfId-1114428 in HII.rst`
`33.3.9 Keyboard Package 1917 <HII.htm#pgfId-1146116>`__
33.3.10 Animations Package 1917 :ref:`TODO LINK pgfId-1119588 in HII.rst`
1929 <HII%20Protocols.htm#pgfId-998290>`__
:name: hii-protocols-1929
:class: Heading-1TOC
34.1 Font Protocol 1929 :ref:`TODO LINK pgfId-1010798 in HII_Protocols.rst`
`EFI_HII_FONT_PROTOCOL 1929 <HII%20Protocols.htm#pgfId-1010803>`__
`EFI_HII_FONT_PROTOCOL.StringToImage()
1929 :ref:`TODO LINK pgfId-1010830 in HII_Protocols.rst`
`EFI_HII_FONT_PROTOCOL.StringIdToImage()
1933 :ref:`TODO LINK pgfId-1010927 in HII_Protocols.rst`
`EFI_HII_FONT_PROTOCOL.GetGlyph()
1935 :ref:`TODO LINK pgfId-1010999 in HII_Protocols.rst`
`EFI_HII_FONT_PROTOCOL.GetFontInfo()
1936 :ref:`TODO LINK pgfId-1011048 in HII_Protocols.rst`
`34.2 EFI HII Font Ex Protocol
1937 :ref:`TODO LINK pgfId-1015953 in HII_Protocols.rst`
`EFI_HII_FONT_EX_PROTOCOL
1937 :ref:`TODO LINK pgfId-1015956 in HII_Protocols.rst`
`EFI_HII_FONT_EX_PROTOCOL.StringToImageEx()
1938 :ref:`TODO LINK pgfId-1015983 in HII_Protocols.rst`
`EFI_HII_FONT_EX_PROTOCOL.StringIdToImageEx()
1939 :ref:`TODO LINK pgfId-1016010 in HII_Protocols.rst`
`EFI_HII_FONT_EX_PROTOCOL.GetGlyphEx()
1940 :ref:`TODO LINK pgfId-1016039 in HII_Protocols.rst`
`EFI_HII_FONT_EX_PROTOCOL.GetFontInfoEx()
1941 :ref:`TODO LINK pgfId-1016059 in HII_Protocols.rst`
`EFI_HII_FONT_EX_PROTOCOL.GetGlyphInfo()
1942 :ref:`TODO LINK pgfId-1016082 in HII_Protocols.rst`
`34.2.1 Code Definitions
1943 :ref:`TODO LINK pgfId-998579 in HII_Protocols.rst`
`EFI_FONT_DISPLAY_INFO 1943 <HII%20Protocols.htm#pgfId-998585>`__
EFI_IMAGE_OUTPUT 1945 :ref:`TODO LINK pgfId-998635 in HII_Protocols.rst`
`34.3 String Protocol 1946 <HII%20Protocols.htm#pgfId-998659>`__
`EFI_HII_STRING_PROTOCOL
1946 :ref:`TODO LINK pgfId-998667 in HII_Protocols.rst`
`EFI_HII_STRING_PROTOCOL.NewString()
1946 :ref:`TODO LINK pgfId-998700 in HII_Protocols.rst`
`EFI_HII_STRING_PROTOCOL.GetString()
1948 :ref:`TODO LINK pgfId-998747 in HII_Protocols.rst`
`EFI_HII_STRING_PROTOCOL.SetString()
1950 :ref:`TODO LINK pgfId-998793 in HII_Protocols.rst`
`EFI_HII_STRING_PROTOCOL.GetLanguages()
1951 :ref:`TODO LINK pgfId-998832 in HII_Protocols.rst`
`EFI_HII_STRING_PROTOCOL.GetSecondaryLanguages()
1952 :ref:`TODO LINK pgfId-998864 in HII_Protocols.rst`
`34.4 Image Protocol 1953 <HII%20Protocols.htm#pgfId-998916>`__
EFI_HII_IMAGE_PROTOCOL 1953 :ref:`TODO LINK pgfId-998921 in HII_Protocols.rst`
`EFI_HII_IMAGE_PROTOCOL.NewImage()
1954 :ref:`TODO LINK pgfId-998952 in HII_Protocols.rst`
`EFI_HII_IMAGE_PROTOCOL.GetImage()
1955 :ref:`TODO LINK pgfId-998995 in HII_Protocols.rst`
`EFI_HII_IMAGE_PROTOCOL.SetImage()
1956 :ref:`TODO LINK pgfId-999033 in HII_Protocols.rst`
`EFI_HII_IMAGE_PROTOCOL.DrawImage()
1957 :ref:`TODO LINK pgfId-999066 in HII_Protocols.rst`
`EFI_HII_IMAGE_PROTOCOL.DrawImageId()
1959 :ref:`TODO LINK pgfId-999132 in HII_Protocols.rst`
`34.5 EFI HII Image Ex Protocol
1960 :ref:`TODO LINK pgfId-1018941 in HII_Protocols.rst`
`EFI_HII_IMAGE_EX_PROTOCOL
1961 :ref:`TODO LINK pgfId-1018944 in HII_Protocols.rst`
`EFI_HII_IMAGE_EX_PROTOCOL.NewImageEx()
1961 :ref:`TODO LINK pgfId-1018982 in HII_Protocols.rst`
`EFI_HII_IMAGE_EX_PROTOCOL.GetImageEx()
1962 :ref:`TODO LINK pgfId-1019004 in HII_Protocols.rst`
`EFI_HII_IMAGE_EX_PROTOCOL.SetImageEx()
1963 :ref:`TODO LINK pgfId-1019025 in HII_Protocols.rst`
`EFI_HII_IMAGE_EX_PROTOCOL.DrawImageEx()
1963 :ref:`TODO LINK pgfId-1019048 in HII_Protocols.rst`
`EFI_HII_IMAGE_EX_PROTOCOL.DrawImageIdEx()
1964 :ref:`TODO LINK pgfId-1019072 in HII_Protocols.rst`
`EFI_HII_IMAGE_EX_PROTOCOL.GetImageInfo()
1965 :ref:`TODO LINK pgfId-1019096 in HII_Protocols.rst`
`34.6 EFI HII Image Decoder Protocol
1966 :ref:`TODO LINK pgfId-1019430 in HII_Protocols.rst`
`EFI_HII_IMAGE_DECODER_PROTOCOL.DecodeImage()
1967 :ref:`TODO LINK pgfId-1019567 in HII_Protocols.rst`
`EFI_HII_IMAGE_DECODER_PROTOCOL.GetImageDecoderName()
1968 :ref:`TODO LINK pgfId-1019591 in HII_Protocols.rst`
`EFI_HII_IMAGE_DECODER_PROTOCOL.GetImageInfo()
1969 :ref:`TODO LINK pgfId-1019631 in HII_Protocols.rst`
`EFI_HII_IMAGE_DECODER_PROTOCOL.Decode()
1972 :ref:`TODO LINK pgfId-1019739 in HII_Protocols.rst`
`34.7 Font Glyph Generator Protocol
1972 :ref:`TODO LINK pgfId-1016370 in HII_Protocols.rst`
`EFI_HII_FONT_GLYPH_GENERATOR_PROTOCOL
1973 :ref:`TODO LINK pgfId-1016373 in HII_Protocols.rst`
`EFI_HII_FONT_GLYPH_GENERATOR_PROTOCOL.GenerateGlyph()
1973 :ref:`TODO LINK pgfId-1016393 in HII_Protocols.rst`
`EFI_HII_FONT_GLYPH_GENERATOR_PROTOCOL.GenerateGlyphImage()
1974 :ref:`TODO LINK pgfId-1016423 in HII_Protocols.rst`
`34.8 Database Protocol 1976 <HII%20Protocols.htm#pgfId-999195>`__
`EFI_HII_DATABASE_PROTOCOL
1976 :ref:`TODO LINK pgfId-999203 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.NewPackageList()
1977 :ref:`TODO LINK pgfId-999248 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.RemovePackageList()
1978 :ref:`TODO LINK pgfId-999304 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.UpdatePackageList()
1979 :ref:`TODO LINK pgfId-999335 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.ListPackageLists()
1980 :ref:`TODO LINK pgfId-999371 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.ExportPackageLists()
1981 :ref:`TODO LINK pgfId-999405 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.RegisterPackageNotify()
1982 :ref:`TODO LINK pgfId-999442 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.UnregisterPackageNotify()
1984 :ref:`TODO LINK pgfId-999534 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.FindKeyboardLayouts()
1984 :ref:`TODO LINK pgfId-999558 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.GetKeyboardLayout()
1985 :ref:`TODO LINK pgfId-999593 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.SetKeyboardLayout()
1991 :ref:`TODO LINK pgfId-999815 in HII_Protocols.rst`
`EFI_HII_DATABASE_PROTOCOL.GetPackageListHandle()
1992 :ref:`TODO LINK pgfId-999854 in HII_Protocols.rst`
`34.8.1 Database Structures
1993 :ref:`TODO LINK pgfId-999888 in HII_Protocols.rst`
`EFI_HII_DATABASE_NOTIFY
1993 :ref:`TODO LINK pgfId-999894 in HII_Protocols.rst`
`EFI_HII_DATABASE_NOTIFY_TYPE
1994 :ref:`TODO LINK pgfId-999955 in HII_Protocols.rst`
1995 <HII%20Configuration%20Processing%20and%20Browser%20Protocol.htm#pgfId-1008994>`__
:name: hii-configuration-processing-and-browser-protocol-1995
:class: Heading-1TOC
`35.1 Introduction
1995 :ref:`TODO LINK pgfId-1002283 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`35.1.1 Common Configuration Data Format
1995 :ref:`TODO LINK pgfId-1002289 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`35.1.2 Data Flow
1995 :ref:`TODO LINK pgfId-1002296 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`35.2 Configuration Strings
1995 :ref:`TODO LINK pgfId-1002304 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`35.2.1 String Syntax
1995 :ref:`TODO LINK pgfId-1002310 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`35.2.2 String Types
2001 :ref:`TODO LINK pgfId-1002383 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`35.3 EFI Configuration Keyword Handler Protocol
2002 :ref:`TODO LINK pgfId-1015822 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_CONFIG_KEYWORD_HANDLER_PROTOCOL
2002 :ref:`TODO LINK pgfId-1015827 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_KEYWORD_HANDLER \_PROTOCOL.SetData()
2003 :ref:`TODO LINK pgfId-1015850 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_KEYWORD_HANDLER \_PROTOCOL.GetData()
2005 :ref:`TODO LINK pgfId-1015937 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`35.4 EFI HII Configuration Routing Protocol
2007 :ref:`TODO LINK pgfId-1002395 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ROUTING_PROTOCOL
2007 :ref:`TODO LINK pgfId-1008411 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ROUTING_PROTOCOL.ExtractConfig()
2007 :ref:`TODO LINK pgfId-1002421 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ROUTING_PROTOCOL.ExportConfig()
2009 :ref:`TODO LINK pgfId-1002483 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ROUTING_PROTOCOL.RouteConfig()
2010 :ref:`TODO LINK pgfId-1002521 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ROUTING_PROTOCOL.BlockToConfig()
2011 :ref:`TODO LINK pgfId-1002566 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ROUTING_PROTOCOL.ConfigToBlock()
2012 :ref:`TODO LINK pgfId-1002628 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ROUTING_PROTOCOL.GetAltCfg()
2014 :ref:`TODO LINK pgfId-1010511 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`35.5 EFI HII Configuration Access Protocol
2016 :ref:`TODO LINK pgfId-1010503 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ACCESS_PROTOCOL
2016 :ref:`TODO LINK pgfId-1010505 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ACCESS_PROTOCOL.ExtractConfig()
2017 :ref:`TODO LINK pgfId-1002725 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ACCESS_PROTOCOL.RouteConfig()
2020 :ref:`TODO LINK pgfId-1002785 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_CONFIG_ACCESS_PROTOCOL.CallBack()
2021 :ref:`TODO LINK pgfId-1002829 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`35.6 Form Browser Protocol
2026 :ref:`TODO LINK pgfId-1002873 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_FORM_BROWSER2_PROTOCOL
2026 :ref:`TODO LINK pgfId-1002888 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_FORM_BROWSER2_PROTOCOL.SendForm()
2026 :ref:`TODO LINK pgfId-1002912 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_FORM_BROWSER2_PROTOCOL.BrowserCallback()
2029 :ref:`TODO LINK pgfId-1002987 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`35.7 HII Popup Protocol
2031 :ref:`TODO LINK pgfId-1017736 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_POPUP_PROTOCOL
2031 :ref:`TODO LINK pgfId-1017770 in HII_Configuration_Processing_and_Browser_Protocol.rst`
`EFI_HII_POPUP_PROTOCOL.CreatePopup()
2031 :ref:`TODO LINK pgfId-1017792 in HII_Configuration_Processing_and_Browser_Protocol.rst`
2034 <User%20Identification.htm#pgfId-1011429>`__
:name: user-identification-2034
:class: Heading-1TOC
`36.1 User Identification Overview
2034 :ref:`TODO LINK pgfId-1011440 in User_Identification.rst`
`36.1.1 User Identify
2034 :ref:`TODO LINK pgfId-1013250 in User_Identification.rst`
`36.1.2 User Profiles
2036 :ref:`TODO LINK pgfId-1011469 in User_Identification.rst`
`36.1.3 Credential Providers
2037 :ref:`TODO LINK pgfId-1011496 in User_Identification.rst`
`36.1.4 Security Considerations
2038 :ref:`TODO LINK pgfId-1013511 in User_Identification.rst`
`36.1.5 Deferred Execution
2040 :ref:`TODO LINK pgfId-1011521 in User_Identification.rst`
`36.2 User Identification Process
2040 :ref:`TODO LINK pgfId-1011526 in User_Identification.rst`
`36.2.1 User Identification Process
2040 :ref:`TODO LINK pgfId-1011528 in User_Identification.rst`
`36.2.2 Changing The Current User Profile
2041 :ref:`TODO LINK pgfId-1013646 in User_Identification.rst`
`36.2.3 Ready To Boot
2041 :ref:`TODO LINK pgfId-1011551 in User_Identification.rst`
`36.3 Code Definitions
2042 :ref:`TODO LINK pgfId-1011555 in User_Identification.rst`
`36.3.1 User Manager Protocol
2042 :ref:`TODO LINK pgfId-1011556 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL
2042 :ref:`TODO LINK pgfId-1011557 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.Create()
2043 :ref:`TODO LINK pgfId-1018421 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.Delete()
2044 :ref:`TODO LINK pgfId-1011646 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.GetNext()
2045 :ref:`TODO LINK pgfId-1011683 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.Current()
2045 :ref:`TODO LINK pgfId-1011720 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.Identify()
2046 :ref:`TODO LINK pgfId-1011753 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.Find()
2047 :ref:`TODO LINK pgfId-1011796 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.Notify()
2048 :ref:`TODO LINK pgfId-1011839 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.GetInfo()
2050 :ref:`TODO LINK pgfId-1011878 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.SetInfo()
2052 :ref:`TODO LINK pgfId-1011959 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.DeleteInfo()
2054 :ref:`TODO LINK pgfId-1012004 in User_Identification.rst`
`EFI_USER_MANAGER_PROTOCOL.GetNextInfo()
2055 :ref:`TODO LINK pgfId-1012041 in User_Identification.rst`
`36.3.2 Credential Provider Protocols
2056 :ref:`TODO LINK pgfId-1012073 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL
2056 :ref:`TODO LINK pgfId-1012074 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.Enroll()
2058 :ref:`TODO LINK pgfId-1012160 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.Form()
2059 :ref:`TODO LINK pgfId-1012202 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.Tile()
2060 :ref:`TODO LINK pgfId-1017613 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.Title()
2061 :ref:`TODO LINK pgfId-1012267 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.User()
2061 :ref:`TODO LINK pgfId-1012300 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.Select()
2063 :ref:`TODO LINK pgfId-1012336 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.Deselect()
2064 :ref:`TODO LINK pgfId-1012374 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.Default()
2064 :ref:`TODO LINK pgfId-1012397 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.GetInfo()
2065 :ref:`TODO LINK pgfId-1012425 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.GetNextInfo()
2066 :ref:`TODO LINK pgfId-1012465 in User_Identification.rst`
`EFI_USER_CREDENTIAL2_PROTOCOL.Delete()
2066 :ref:`TODO LINK pgfId-1023496 in User_Identification.rst`
`36.3.3 Deferred Image Load Protocol
2067 :ref:`TODO LINK pgfId-1012494 in User_Identification.rst`
`EFI_DEFERRED_IMAGE_LOAD_PROTOCOL
2067 :ref:`TODO LINK pgfId-1012495 in User_Identification.rst`
`EFI_DEFERRED_IMAGE_LOAD_PROTOCOL.GetImageInfo()
2068 :ref:`TODO LINK pgfId-1012512 in User_Identification.rst`
`36.4 User Information
2069 :ref:`TODO LINK pgfId-1012556 in User_Identification.rst`
`36.4.1 EFI_USER_INFO_ACCESS_POLICY_RECORD
2070 :ref:`TODO LINK pgfId-1012669 in User_Identification.rst`
`36.4.2 EFI_USER_INFO_CBEFF_RECORD
2074 :ref:`TODO LINK pgfId-1016355 in User_Identification.rst`
`36.4.3 EFI_USER_INFO_CREATE_DATE_RECORD
2074 :ref:`TODO LINK pgfId-1012815 in User_Identification.rst`
`36.4.4 EFI_USER_INFO_CREDENTIAL_PROVIDER_RECORD
2075 :ref:`TODO LINK pgfId-1012824 in User_Identification.rst`
`36.4.5 EFI_USER_INFO_CREDENTIAL_PROVIDER_NAME_RECORD
2075 :ref:`TODO LINK pgfId-1012834 in User_Identification.rst`
`36.4.6 EFI_USER_INFO_CREDENTIAL_TYPE_RECORD
2075 :ref:`TODO LINK pgfId-1012845 in User_Identification.rst`
`36.4.7 EFI_USER_INFO_CREDENTIAL_TYPE_NAME_RECORD
2076 :ref:`TODO LINK pgfId-1012855 in User_Identification.rst`
`36.4.8 EFI_USER_INFO_GUID_RECORD
2076 :ref:`TODO LINK pgfId-1012865 in User_Identification.rst`
`36.4.9 EFI_USER_INFO_FAR_RECORD
2076 :ref:`TODO LINK pgfId-1012875 in User_Identification.rst`
`36.4.10 EFI_USER_INFO_IDENTIFIER_RECORD
2077 :ref:`TODO LINK pgfId-1012889 in User_Identification.rst`
`36.4.11 EFI_USER_INFO_IDENTITY_POLICY_RECORD
2077 :ref:`TODO LINK pgfId-1012903 in User_Identification.rst`
`36.4.12 EFI_USER_INFO_NAME_RECORD
2079 :ref:`TODO LINK pgfId-1012967 in User_Identification.rst`
`36.4.13 EFI_USER_INFO_PKCS11_RECORD
2079 :ref:`TODO LINK pgfId-1012980 in User_Identification.rst`
`36.4.14 EFI_USER_INFO_RETRY_RECORD
2079 :ref:`TODO LINK pgfId-1012987 in User_Identification.rst`
`36.4.15 EFI_USER_INFO_USAGE_DATE_RECORD
2080 :ref:`TODO LINK pgfId-1013001 in User_Identification.rst`
`36.4.16 EFI_USER_INFO_USAGE_COUNT_RECORD
2080 :ref:`TODO LINK pgfId-1013010 in User_Identification.rst`
`36.5 User Information Table
2080 :ref:`TODO LINK pgfId-1016913 in User_Identification.rst`
2081 <Secure%20Technologies.htm#pgfId-1352022>`__
:name: secure-technologies-2081
:class: Heading-1TOC
`37.1 Hash Overview
2081 :ref:`TODO LINK pgfId-1352025 in Secure_Technologies.rst`
`37.1.1 Hash References
2081 :ref:`TODO LINK pgfId-1056991 in Secure_Technologies.rst`
`EFI_HASH_SERVICE_BINDING_PROTOCOL
2081 :ref:`TODO LINK pgfId-1057005 in Secure_Technologies.rst`
`EFI_HASH_PROTOCOL
2082 :ref:`TODO LINK pgfId-1057026 in Secure_Technologies.rst`
`EFI_HASH_PROTOCOL.GetHashSize()
2082 :ref:`TODO LINK pgfId-1057055 in Secure_Technologies.rst`
`EFI_HASH_PROTOCOL.Hash()
2083 :ref:`TODO LINK pgfId-1057101 in Secure_Technologies.rst`
`37.1.2 Other Code Definitions
2085 :ref:`TODO LINK pgfId-1057163 in Secure_Technologies.rst`
`EFI_SHA1_HASH, EFI_SHA224_HASH, EFI_SHA256_HASH, EFI_SHA384_HASH,
EFI_SHA512HASH, EFI_MD5_HASH
2085 :ref:`TODO LINK pgfId-1057168 in Secure_Technologies.rst`
`37.2 Hash2 Protocols
2087 :ref:`TODO LINK pgfId-1353373 in Secure_Technologies.rst`
`37.2.1 EFI Hash2 Service Binding Protocol
2087 :ref:`TODO LINK pgfId-1359097 in Secure_Technologies.rst`
`EFI_HASH2_SERVICE_BINDING_PROTOCOL
2087 :ref:`TODO LINK pgfId-1353375 in Secure_Technologies.rst`
`37.2.2 EFI Hash2 Protocol
2087 :ref:`TODO LINK pgfId-1353391 in Secure_Technologies.rst`
`EFI_HASH2_PROTOCOL
2087 :ref:`TODO LINK pgfId-1359159 in Secure_Technologies.rst`
`EFI_HASH2_PROTOCOL.GetHashSize()
2090 :ref:`TODO LINK pgfId-1353470 in Secure_Technologies.rst`
`EFI_HASH2_PROTOCOL.Hash()
2091 :ref:`TODO LINK pgfId-1353510 in Secure_Technologies.rst`
`EFI_HASH2_PROTOCOL.HashInit()
2092 :ref:`TODO LINK pgfId-1353563 in Secure_Technologies.rst`
`EFI_HASH2_PROTOCOL.HashUpdate()
2093 :ref:`TODO LINK pgfId-1353606 in Secure_Technologies.rst`
`EFI_HASH2_PROTOCOL.HashFinal()
2094 :ref:`TODO LINK pgfId-1353649 in Secure_Technologies.rst`
`37.2.3 Other Code Definitions
2096 :ref:`TODO LINK pgfId-1353770 in Secure_Technologies.rst`
`EFI_HASH2_OUTPUT
2096 :ref:`TODO LINK pgfId-1353795 in Secure_Technologies.rst`
`37.3 Key Management Service
2097 :ref:`TODO LINK pgfId-1346280 in Secure_Technologies.rst`
`EFI_KEY_MANAGEMENT_SERVICE_PROTOCOL
2097 :ref:`TODO LINK pgfId-1346286 in Secure_Technologies.rst`
`EFI_KMS_PROTOCOL.GetServiceStatus()
2109 :ref:`TODO LINK pgfId-1346703 in Secure_Technologies.rst`
`EFI_KMS_PROTOCOL.RegisterClient()
2110 :ref:`TODO LINK pgfId-1346744 in Secure_Technologies.rst`
`EFI_KMS_PROTOCOL.CreateKey()
2112 :ref:`TODO LINK pgfId-1346800 in Secure_Technologies.rst`
`EFI_KMS_PROTOCOL.GetKey()
2114 :ref:`TODO LINK pgfId-1346866 in Secure_Technologies.rst`
`EFI_KMS_PROTOCOL.AddKey()
2117 :ref:`TODO LINK pgfId-1346932 in Secure_Technologies.rst`
`EFI_KMS_PROTOCOL.DeleteKey()
2119 :ref:`TODO LINK pgfId-1346998 in Secure_Technologies.rst`
`EFI_KMS_PROTOCOL.GetKeyAttributes()
2121 :ref:`TODO LINK pgfId-1347059 in Secure_Technologies.rst`
`EFI_KMS_PROTOCOL.AddKeyAttributes()
2123 :ref:`TODO LINK pgfId-1347128 in Secure_Technologies.rst`
`EFI_KMS_PROTOCOL.DeleteKeyAttributes()
2126 :ref:`TODO LINK pgfId-1347198 in Secure_Technologies.rst`
`EFI_KMS_PROTOCOL.GetKeyByAttributes()
2129 :ref:`TODO LINK pgfId-1347265 in Secure_Technologies.rst`
`37.4 PKCS7 Verify Protocol
2131 :ref:`TODO LINK pgfId-1354153 in Secure_Technologies.rst`
`EFI_PKCS7_VERIFY_PROTOCOL
2131 :ref:`TODO LINK pgfId-1354611 in Secure_Technologies.rst`
`EFI_PKCS7_VERIFY_PROTOCOL.VerifyBuffer()
2133 :ref:`TODO LINK pgfId-1354227 in Secure_Technologies.rst`
`EFI_PKCS7_VERIFY_PROTOCOL.VerifySignature()
2136 :ref:`TODO LINK pgfId-1354326 in Secure_Technologies.rst`
`37.5 Random Number Generator Protocol
2139 :ref:`TODO LINK pgfId-1350874 in Secure_Technologies.rst`
`EFI_RNG_PROTOCOL
2139 :ref:`TODO LINK pgfId-1350877 in Secure_Technologies.rst`
`EFI_RNG_PROTOCOL.GetInfo
2140 :ref:`TODO LINK pgfId-1350903 in Secure_Technologies.rst`
`EFI_RNG_PROTOCOL.GetRNG
2141 :ref:`TODO LINK pgfId-1350948 in Secure_Technologies.rst`
`37.5.1 EFI RNG Algorithm Definitions
2142 :ref:`TODO LINK pgfId-1350993 in Secure_Technologies.rst`
`37.5.2 RNG References
2143 :ref:`TODO LINK pgfId-1351022 in Secure_Technologies.rst`
`37.6
Smart Card Reader and Smart Card Edge Protocols
2143 :ref:`TODO LINK pgfId-1357369 in Secure_Technologies.rst`
`37.6.1 Smart Card Reader Protocol
2144 :ref:`TODO LINK pgfId-1357371 in Secure_Technologies.rst`
`EFI_SMART_CARD_READER_PROTOCOL Summary
2144 :ref:`TODO LINK pgfId-1357372 in Secure_Technologies.rst`
`EFI_SMART_CARD_READER_PROTOCOL.SCardConnect()
2145 :ref:`TODO LINK pgfId-1357410 in Secure_Technologies.rst`
`EFI_SMART_CARD_READER_PROTOCOL.SCardDisconnect()
2147 :ref:`TODO LINK pgfId-1357494 in Secure_Technologies.rst`
`EFI_SMART_CARD_READER_PROTOCOL.SCardStatus()
2148 :ref:`TODO LINK pgfId-1357532 in Secure_Technologies.rst`
`EFI_SMART_CARD_READER_PROTOCOL.SCardTransmit()
2149 :ref:`TODO LINK pgfId-1357604 in Secure_Technologies.rst`
`EFI_SMART_CARD_READER_PROTOCOL.SCardControl()
2151 :ref:`TODO LINK pgfId-1357670 in Secure_Technologies.rst`
`EFI_SMART_CARD_READER_PROTOCOL.SCardGetAttrib()
2152 :ref:`TODO LINK pgfId-1357758 in Secure_Technologies.rst`
`37.6.2 Smart Card Edge Protocol
2154 :ref:`TODO LINK pgfId-1357824 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL
2154 :ref:`TODO LINK pgfId-1357826 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.GetContext()
2156 :ref:`TODO LINK pgfId-1357879 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL. Connect()
2158 :ref:`TODO LINK pgfId-1357949 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.Disconnect()
2159 :ref:`TODO LINK pgfId-1357990 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.GetCsn
2160 :ref:`TODO LINK pgfId-1358019 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.GetReaderName
2161 :ref:`TODO LINK pgfId-1358054 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.VerifyPin()
2161 :ref:`TODO LINK pgfId-1358096 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.GetPinRemaining()
2163 :ref:`TODO LINK pgfId-1358156 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.GetData()
2164 :ref:`TODO LINK pgfId-1358196 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.GetCredentials()
2165 :ref:`TODO LINK pgfId-1358259 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.SignData()
2167 :ref:`TODO LINK pgfId-1358352 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.DecryptData()
2169 :ref:`TODO LINK pgfId-1358459 in Secure_Technologies.rst`
`EFI_SMART_CARD_EDGE_PROTOCOL.BuildDHAgreement()
2171 :ref:`TODO LINK pgfId-1358585 in Secure_Technologies.rst`
2173 <Micellaneous%20Protocols.htm#pgfId-1003159>`__
:name: miscellaneous-protocols-2173
:class: Heading-1TOC
`38.1 EFI Timestamp Protocol
2173 :ref:`TODO LINK pgfId-1359927 in Micellaneous_Protocols.rst`
`EFI_TIMESTAMP_PROTOCOL
2173 :ref:`TODO LINK pgfId-1359931 in Micellaneous_Protocols.rst`
`EFI_TIMESTAMP_PROTOCOL.GetTimestamp()
2173 :ref:`TODO LINK pgfId-1359946 in Micellaneous_Protocols.rst`
`EFI_TIMESTAMP_PROTOCOL.GetProperties ()
2174 :ref:`TODO LINK pgfId-1359967 in Micellaneous_Protocols.rst`
`38.2 Reset Notification Protocol
2175 :ref:`TODO LINK pgfId-1361246 in Micellaneous_Protocols.rst`
`EFI_RESET_NOTIFICATION_PROTOCOL
2175 :ref:`TODO LINK pgfId-1361194 in Micellaneous_Protocols.rst`
`EFI_RESET_NOTIFICATION_PROTOCOL.RegisterResetNotify()
2175 :ref:`TODO LINK pgfId-1361312 in Micellaneous_Protocols.rst`
`EFI_RESET_NOTIFICATION_PROTOCOL.UnregisterResetNotify()
2176 :ref:`TODO LINK pgfId-1361343 in Micellaneous_Protocols.rst`
`Appendix A GUID and Time Formats
2178 :ref:`TODO LINK pgfId-1235502 in Apx_A_-_GUID_and_Time_Formats.rst`
`Appendix B Console 2180 <Console.htm#pgfId-1235570>`__
`Appendix C Device Path Examples
2188 :ref:`TODO LINK pgfId-1235977 in Device_Path_Examples.rst`
`Appendix D Status Codes
2194 :ref:`TODO LINK pgfId-1342862 in Status_Codes.rst`
`Appendix E Universal Network Driver Interfaces
2197 :ref:`TODO LINK pgfId-1346376 in Universal_Network_Driver_Interfaces.rst`
`Appendix F Using the Simple Pointer Protocol
2284 :ref:`TODO LINK pgfId-1241375 in Using_Simple_Pointer_Protocol.rst`
`Appendix G Using the EFI Extended SCSI Pass Thru Protocol
2285 :ref:`TODO LINK pgfId-1241390 in Using_EFI_SCSI_Pass_Thru_Protocol.rst`
`Appendix H Compression Source Code
2288 :ref:`TODO LINK pgfId-1342721 in Compression_Source_Code.rst`
`Appendix I Decompression Source Code
2318 :ref:`TODO LINK pgfId-1243131 in Decompression_Source_Code.rst`
`Appendix J EFI Byte Code Virtual Machine Opcode List
2334 :ref:`TODO LINK pgfId-1244007 in EFI_Byte_Code_Virtual_Machine_Opcode_List.rst`
`Appendix K Alphabetic Function Lists
2337 :ref:`TODO LINK pgfId-1244451 in Alphabetic_Function_Lists.rst`
`Appendix L EFI 1.10 Protocol Changes and Deprecation List
2338 :ref:`TODO LINK pgfId-1251983 in EFI_1.10_Protocol_Changes_and_Deprecation_List.rst`
`Appendix M Formats --
Language Codes and Language Code Arrays
2341 :ref:`TODO LINK pgfId-1252261 in Formats_Language_Codes_and_Language_Code_Arrays.rst`
`Appendix N Common Platform Error Record
2342 :ref:`TODO LINK pgfId-1344953 in Common_Platform_Error_Record.rst`
`Appendix O UEFI ACPI Data Table
2391 :ref:`TODO LINK pgfId-1343556 in UEFI_ACPI_Tables.rst`
`Appendix P Hardware Error Record Persistence Usage
2394 :ref:`TODO LINK pgfId-1344897 in Hardware_Error_Record_Persistence_Usage.rst`
`Appendix Q References 2396 <References.htm#pgfId-1343311>`__
Appendix R Glossary 2403 :ref:`TODO LINK pgfId-1345741 in Glossary.rst`
`Index 2427 <Index.htm#pgfId-870563>`__
