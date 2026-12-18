# KHCM100 文档版本记录 / Document revisions

数据手册和产品简介独立编号。日期以各 PDF 内的修订记录为准。以下链接指向对应版本的中文原件。

The datasheet and product brief have separate revision numbers. Dates follow each PDF’s revision history. The links below open the archived Simplified Chinese editions.

## 数据手册 / Datasheet

### [V1.7 · 2026-12-15](./doc/KHCM100-Series-Datasheet-ZH-CN-V1.7-261215.pdf)

- 新增 KHCM102L（Lite），更新典型应用框图、IOV2 引脚图和接口说明。第 2.1 节补充各型号的固件存储个数和协议引擎，并更新设备管理器链接。
- Added KHCM102L (Lite) and revised the application diagrams, IOV2 pinout and interface descriptions. Section 2.1 now lists firmware slots and protocol engines by model and links to the updated Device Manager page.

## 产品简介 / Product brief

### [V1.3 · 2026-12-15](./doc/KHCM100-Series-Product%20Brief-ZH-CN-V1.3-261215.pdf)

- 新增 KHCM102L（Lite）、典型应用框图和型号对照表。补充各型号的固件存储个数和协议引擎，更新设备管理器链接。
- Added KHCM102L (Lite), application diagrams and a model comparison table. Documented firmware slots and protocol engines for each model and updated the Device Manager link.

## 版本管理 / Maintaining releases

| 文档 / Document | 固定路径 / Current edition | 标签示例 / Example tag |
| --- | --- | --- |
| 数据手册 / Datasheet | [KHCM100-Datasheet-ZH.pdf](./doc/KHCM100/KHCM100-Datasheet-ZH.pdf) | `datasheet-v1.7` |
| 产品简介 / Product brief | [KHCM100-Product-Brief-ZH.pdf](./doc/KHCM100/KHCM100-Product-Brief-ZH.pdf) | `product-brief-v1.3` |

1. 保留历史文件。在 `doc/` 下按原命名格式新增 PDF，文件名以 `-V主版本.次版本-YYMMDD.pdf` 结尾。修订已发布的内容时递增版本号。
2. 在对应文档的小节顶部记录版本、日期和变更，更新两份 README 中的发布日期和产品简介预览链接。README 和产品页的数据手册下载链接使用最新正式发行版中的同名附件，中文使用 Gitee，英文使用 GitHub。
3. 在仓库根目录运行 `python scripts/docs.py --update`，按版本号生成固定文件和 [SHA256SUMS](./SHA256SUMS)。运行 `python scripts/docs.py` 只检查文件。两个仓库的校验清单应一致。
4. 正式发布时，仅为有变更的文档创建独立标签。保留旧标签和旧附件。每次发布正式版时，在两个平台同时上传带版本号的原件和当前的 `KHCM100-Datasheet-ZH.pdf`。即使只更新产品简介，也要附上当前数据手册，确保 `latest` 下载链接可用。

1. Keep past editions. Add each new PDF under `doc/` using the existing name ending in `-Vmajor.minor-YYMMDD.pdf`. Increment the revision for any correction to a published file.
2. Add the revision, date and changes at the top of the relevant section. Update publication dates and product brief preview links in both READMEs. Keep the datasheet download URL on the READMEs and product pages pointed at the latest release asset on Gitee for Chinese and GitHub for English.
3. From the repository root, run `python scripts/docs.py --update` to refresh the fixed paths and [SHA256SUMS](./SHA256SUMS) using the highest revision of each document. Run `python scripts/docs.py` for a read-only check. Compare the manifests across both repositories.
4. At release time, tag only the documents that changed. Preserve previous tags and assets. For every stable release on both platforms, attach the versioned originals and the current `KHCM100-Datasheet-ZH.pdf`. Include this file even for product brief updates so that the `latest` links keep working.
