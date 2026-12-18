# KHCM100 Series USB-to-CAN FD Controller ICs

**English** · [简体中文](./README.zh-CN.md) · [Online documentation](https://docs.kunhong-elec.com/en/products/can-communication/CANmeleon-controller-ic.html) · [Revision history](./CHANGELOG.md)

Kunhong’s KHCM100 series integrates a USB 2.0 High-Speed controller and PHY with CAN FD controllers in a 6 × 6 mm QFN48 EP package. For USB adapters, industrial PC interface cards and robot controllers, choose four CAN FD channels or two CAN FD channels plus two UARTs.

## Documentation

| Document | Published | Contents |
| --- | --- | --- |
| [**Download datasheet (PDF)**](https://github.com/kunhong-elec/KH-KHCM-DOC/raw/refs/heads/main/doc/KHCM100/KHCM100-Datasheet-ZH.pdf) | 2026-12-15 | Pin assignments, timing, electrical limits, package and layout |
| [**Product brief**](https://github.com/kunhong-elec/KH-KHCM-DOC/blob/main/doc/KHCM100-Series-Product%20Brief-ZH-CN-V1.3-261215.pdf) | 2026-12-15 | Model comparison, block diagrams and applications |

Both PDFs are **in Simplified Chinese** and cover KHCM104, KHCM102 and KHCM102L. [Current files in this repository](./doc/KHCM100/) · [SHA-256 checksums](./SHA256SUMS)

## Model selection

| Model | Independent CAN / CAN FD channels | UARTs | Firmware slots | Protocol engine |
| --- | ---: | ---: | ---: | --- |
| **KHCM104** | 4 | 0 | 1 | BASE |
| **KHCM102** | 2 | 2 | 6 | ULTRA |
| **KHCM102L** | 2 | 2 | 1 | BASE |

Choose **KHCM104** for four independent CAN buses. For designs combining CAN and serial devices, **KHCM102** stores six firmware images and **KHCM102L** stores one.

## Hardware design

<p align="center">
  <img src="./images/khcm104.webp" width="155" alt="KHCM104 QFN48 EP package">
  <img src="./images/khcm104-functional-block.png" width="540" alt="KHCM104 block diagram showing four CAN FD controllers with external transceivers">
</p>

- **CAN buses** require one external transceiver per channel. The maximum bit rate is 1 Mbit/s for Classical CAN and 12 Mbit/s for the CAN FD data phase. See Sections 5 and 7 of the datasheet for transceivers and termination control.
- **Serial interfaces** on the KHCM102 and KHCM102L provide two independent full-duplex 3.3 V TTL UARTs from 183 baud to 12 Mbaud. Automatic RS-485 direction control requires an external transceiver and compatible firmware.
- **Pins and power** are covered in Sections 4 and 6. Check the pin assignments before drawing your schematic. Use a 3.0–3.6 V supply and an external 24 MHz crystal.

### Open hardware reference designs

| Reference design | Interfaces | Design files and setup |
| --- | --- | --- |
| KHCM104-4C-DEMO | 4 CAN FD | [OSHWHub project](https://oshwhub.com/team_gwjyxoim/project_frcxxozi) · [Board guide](https://docs.kunhong-elec.com/en/products/can-communication/khcm104-4c-demo.html) |
| KHCM102L | 2 CAN FD + 2 UART | [OSHWHub project](https://oshwhub.com/team_gwjyxoim/project_xtanbymh) |

## Firmware and host software

1. Find your IC in the [CANmeleon compatibility matrix](https://canmeleon.com/en/firmware/devices/#compatibility-matrix) and check the required firmware, channel count and driver.
2. The IC starts in USB bootloader mode by default. Use [CANmeleon Device Manager](https://canmeleon.com/en/device-manager/firmware-management/) to install, switch or update firmware.
3. With KCAN firmware, send and receive frames using [kcan-bus on Windows](https://docs.kunhong-elec.com/en/tutorials/can/kcan-bus/README.html) or connect to SocketCAN with the [KH-UCANFD Linux SDK](https://docs.kunhong-elec.com/en/tutorials/technical/linuxsdk/README.html).

For samples, evaluation boards or a schematic review, [contact Kunhong Electronics](https://www.kunhong-elec.com/en/contact) with your part number, interface requirements and target system.
