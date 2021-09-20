
.. _efi-byte-code-virtual-machine-opcode-list_efi_byte_code_virtual_machine_opcode_list:

EFI Byte Code Virtual Machine Opcode List
=========================================



.. figure:: ../Images/EFI_Byte_Code_Virtual_Machine_Opcode_List-1.png

The following table lists the opcodes for EBC instructions. Note that
opcodes only require 6 bits of the opcode byte of EBC instructions.
The other two bits are used for other encodings that are dependent on
the particular instruction.

.. _ebc-virtual-machine-opcode-summary_efi_byte_code_virtual_machine_opcode_list:



.. list-table:: EBC Virtual Machine Opcode Summary
   :name: ebc-virtual-machine-opcode-summary
   :widths: auto


   * - Opcode
     - Description
   * - 0x00
     -  See `BREAK`_ [break code]
   * - 0x01
     -  TODO LINK See :ref:`jm-p_efi_byte_code_virtual%20machine` \ 32{cs {@}R1 {Immed32 
   * - 0x02
     -  TODO LINK See :ref:`j-mp8_efi_byte_code_virtual_machine` \ {cs Immed8
   * - 0x03
     -  TODO LINK See :ref:`cal-l_efi_byte_code_virtual%20machine` \ 32{EX}{a} {@}R1 {Immed32 
   * - 0x04
     -  See `RET`_ 
   * - 0x05
     -  TODO LINK See :ref:`cm-p_efi_byte_code_virtual%20machine` \ [32 R1, {@}R2 {Index16
   * - 0x06
     -  See :ref:`cmp_efi_byte_code_virtual_machine` \ [32 R1, {@}R2 {Index16
   * - 0x07
     -  See :ref:`cmp_efi_byte_code_virtual_machine` \ [32 R1, {@}R2 {Index16
   * - 0x08
     -  See :ref:`cmp_efi_byte_code_virtual_machine` \ [32 R1, {@}R2 {Index16
   * - 0x09
     -  See :ref:`cmp_efi_byte_code_virtual_machine` \ [32 R1, {@}R2 {Index16
   * - 0x0A
     -  See :ref:`not_efi_byte_code_virtual_machine` \ [32 {@}R1, {@}R2 {Index16
   * - 0x0B
     -  See :ref:`neg_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x0C
     -  See :ref:`add_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x0D
     -  See :ref:`sub_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x0E
     -  See :ref:`mul_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x0F
     -  TODO LINK See :ref:`m-ulu_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x10
     -  See :ref:`div_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x11
     -  TODO LINK See :ref:`d-ivu_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x12
     -  See :ref:`mod_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x13
     -  TODO LINK See :ref:`m-odu_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x14
     -  See :ref:`and_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x15
     -  See :ref:`or_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x16
     -  See :ref:`xor_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x17
     -  See :ref:`shl_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x18
     -  See :ref:`shr_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x19
     -  TODO LINK See :ref:`a-shr_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x1A
     -  TODO LINK See :ref:`ext-ndb_efi_byte_code_virtual_machine` \ [32 {@}R1, {@}R2 {Index16
   * - 0x1B
     -  TODO LINK See :ref:`ext-ndw_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x1C
     -  TODO LINK See :ref:`ext-ndd_efi_byte_code_virtual_machine` \ [32 {@}R1,{@}R2 {Index16
   * - 0x1D
     -  See :ref:`mov_efi_byte_code_virtual_machine` \ bw {@}R1 {Index16}, {@}R2 {Index16}
   * - 0x1E
     -  See :ref:`mov_efi_byte_code_virtual_machine` \ ww {@}R1 {Index16}, {@}R2 {Index16}
   * - 0x1F
     -  See :ref:`mov_efi_byte_code_virtual_machine` \ dw {@}R1 {Index16}, {@}R2 {Index16}
   * - 0x20
     -  See :ref:`mov_efi_byte_code_virtual_machine` \ qw {@}R1 {Index16}, {@}R2 {Index16}
   * - 0x21
     -  See :ref:`mov_efi_byte_code_virtual_machine` \ bd {@}R1 {Index32}, {@}R2 {Index32}
   * - 0x22
     -  See :ref:`mov_efi_byte_code_virtual_machine` \ wd {@}R1 {Index32}, {@}R2 {Index32}
   * - 0x23
     -  See :ref:`mov_efi_byte_code_virtual_machine` \ dd {@}R1 {Index32}, {@}R2 {Index32}
   * - 0x24
     -  See :ref:`mov_efi_byte_code_virtual_machine` \ qd {@}R1 {Index32}, {@}R2 {Index32}
   * - 0x25
     -  See :ref:`movsn_efi_byte_code_virtual_machine` \ w {@}R1 {Index16}, {@}R2 {Index16
   * - 0x26
     -  See :ref:`movsn_efi_byte_code_virtual_machine` \ d {@}R1 {Index32}, {@}R2 {Index32
   * - 0x27
     - Reserved
   * - 0x28
     -  See :ref:`mov_efi_byte_code_virtual_machine` \ qq {@}R1 {Index64}, {@}R2 {Index64}
   * - 0x29
     -  See `LOADSP`_ [Flags], R2
   * - 0x2A
     -  See `STORESP`_ R1, [IP
   * - 0x2B
     -  TODO LINK See :ref:`p-ush_efi_byte_code_virtual_machine` \ [32 {@}R1 {Index16
   * - 0x2C
     -  See :ref:`pop_efi_byte_code_virtual_machine` \ [32 {@}R1 {Index16
   * - 0x2D
     -  See :ref:`cmpi_efi_byte_code_virtual_machine` \ [32 {@}R1 {Index16}, Immed16
   * - 0x2E
     -  See :ref:`cmpi_efi_byte_code_virtual_machine` \ [32 {@}R1 {Index16}, Immed16
   * - 0x2F
     -  See :ref:`cmpi_efi_byte_code_virtual_machine` \ [32 {@}R1 {Index16}, Immed16
   * - 0x30
     -  See :ref:`cmpi_efi_byte_code_virtual_machine` \ [32 {@}R1 {Index16}, Immed16
   * - 0x31
     -  See :ref:`cmpi_efi_byte_code_virtual_machine` \ [32 {@}R1 {Index16}, Immed16
   * - 0x32
     -  See :ref:`movn_efi_byte_code_virtual_machine` \ w {@}R1 {Index16}, {@}R2 {Index16}
   * - 0x33
     -  See :ref:`movn_efi_byte_code_virtual_machine` \ d {@}R1 {Index32}, {@}R2 {Index32}
   * - 0x34
     - Reserved
   * - 0x35
     -  See `PUSHn`_ {@}R1 {Index16
   * - 0x36
     -  See `POPn`_ {@}R1 {Index16
   * - 0x37
     -  See :ref:`movi_efi_byte_code_virtual_machine` \ [b {@}R1 {Index16}, Immed16
   * - 0x38
     -  TODO LINK See :ref:`mo-vin_efi_byte_code_virtual_machine` \ [w {@}R1 {Index16}, Index16
   * - 0x39
     -  TODO LINK See :ref:`mov-rel_efi_byte_code_virtual_machine` \ [w {@}R1 {Index16}, Immed16
   * - 0x3A
     - Reserved
   * - 0x3B
     - Reserved
   * - 0x3C
     - Reserved
   * - 0x3D
     - Reserved
   * - 0x3E
     - Reserved
   * - 0x3F
     - Reserved




