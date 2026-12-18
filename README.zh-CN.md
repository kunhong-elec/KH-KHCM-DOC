# KHCM100 系列 USB 转 CAN FD 控制芯片

**简体中文** · [English](./README.md) · [在线技术文档](https://docs.kunhong-elec.com/zh/products/can-communication/CANmeleon-controller-ic.html) · [版本记录](./CHANGELOG.md)

鲲弘 KHCM100 系列将 USB 2.0 高速接口、PHY 和 CAN FD 控制器集成在一颗 6 × 6 mm 的 QFN48 EP 芯片中。设计 USB-CAN FD 适配器、工控机接口卡或机器人主板时，可选用四路 CAN FD，或两路 CAN FD 加两路 UART。

## 技术资料

| 资料 | 发布日期 | 主要内容 |
| --- | --- | --- |
| [**下载数据手册（PDF）**](https://gitee.com/ChengDu-KunHong/kh-khcm-doc/releases/download/latest/KHCM100-Datasheet-ZH.pdf) | 2026-12-15 | 引脚定义、接口时序、电气特性、封装与布线 |
| [**产品简介**](https://gitee.com/ChengDu-KunHong/kh-khcm-doc/blob/master/doc/KHCM100-Series-Product%20Brief-ZH-CN-V1.3-261215.pdf) | 2026-12-15 | 型号对比、功能框图与典型应用 |

两份 PDF 均为简体中文，覆盖 KHCM104、KHCM102 和 KHCM102L。[仓库内最新版](./doc/KHCM100/) · [SHA-256 校验值](./SHA256SUMS)

## 型号选择

| 型号 | 独立 CAN / CAN FD | UART | 固件存储个数 | 协议引擎 |
| --- | ---: | ---: | ---: | --- |
| **KHCM104** | 4 路 | 无 | 1 | BASE |
| **KHCM102** | 2 路 | 2 路 | 6 | ULTRA |
| **KHCM102L** | 2 路 | 2 路 | 1 | BASE |

需要四条独立 CAN 总线时选 **KHCM104**。需要同时接入 CAN 和串口设备时，**KHCM102** 可存储 6 个固件，**KHCM102L** 可存储 1 个。

## 硬件设计

<p align="center">
  <img src="./images/khcm104.webp" width="155" alt="KHCM104 的 QFN48 EP 封装">
  <img src="./images/khcm104-functional-block.png" width="540" alt="KHCM104 功能框图，四路 CAN FD 控制器分别连接外部收发器">
</p>

- **CAN 总线**　每路 CAN 需外接收发器。经典 CAN 最高 1 Mbit/s，CAN FD 数据段最高 12 Mbit/s。收发器与终端控制电路见数据手册第 5、7 章。
- **双串口**　KHCM102 和 KHCM102L 提供两路独立全双工 3.3 V TTL UART，波特率为 183 baud 至 12 Mbaud。使用 RS-485 自动换向需要外接收发器和配套固件。
- **引脚与供电**　绘制原理图前，按第 4 章核对引脚定义。供电范围为 3.0～3.6 V，外接 24 MHz 晶振。电源、复位和时钟设计见第 6 章。

### 开源参考设计

| 参考设计 | 接口配置 | 设计文件与调试指南 |
| --- | --- | --- |
| KHCM104-4C-DEMO | 4 路 CAN FD | [立创开源工程](https://oshwhub.com/team_gwjyxoim/project_frcxxozi) · [评估板文档](https://docs.kunhong-elec.com/zh/products/can-communication/khcm104-4c-demo.html) |
| KHCM102L | 2 路 CAN FD + 2 路 UART | [立创开源工程](https://oshwhub.com/team_gwjyxoim/project_xtanbymh) |

## 固件与上位机

1. 在 [CANmeleon 兼容矩阵](https://canmeleon.com/zh/firmware/devices/#compatibility-matrix) 中按芯片型号选择固件，核对所需通道和驱动。
2. 芯片出厂默认处于 USB 引导模式。使用 [CANmeleon 设备管理器](https://canmeleon.com/zh/device-manager/firmware-management/) 安装、切换或更新固件。
3. 使用 KCAN 固件时，Windows 可用 [kcan-bus](https://docs.kunhong-elec.com/zh/tutorials/can/kcan-bus/README.html) 收发报文，Linux 可通过 [KH-UCANFD Linux SDK](https://docs.kunhong-elec.com/zh/tutorials/technical/linuxsdk/README.html) 接入 SocketCAN。

如需样片、评估板或原理图审阅，请[联系鲲弘电子](https://www.kunhong-elec.com/contact)，并说明芯片型号、接口数量和目标系统。
