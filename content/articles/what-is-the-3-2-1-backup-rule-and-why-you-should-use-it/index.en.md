---
title: "Secure your data with the 3-2-1 backup rule."
date: 2023-03-21
lastmod: 2026-12-29
toc: true
draft: false
description: "Set up 3-2-1 photo backups with a laptop, disconnected USB drive, and offsite copy. Restore an older version."
tags: ["backup strategy", "data protection", "cybersecurity", "data redundancy", "data loss prevention", "data recovery", "compliance", "external hard drives", "cloud storage services", "network-attached storage", "backup software", "automated backups", "data security", "disaster recovery", "offsite backup", "redundant backups", "backup best practices", "backup solutions", "storage types", "data safety"]
cover: "/img/cover/A_cartoon_character_with_a_cape_holding_a_shield.webp"
coverAlt: "A cartoon character with a cape holding a shield with the number 3 on it, while standing on top of two storage boxes, one representing a hard drive and the other a cloud, and pointing to a globe representing offsite storage."
coverCaption: ""
---

**The 3-2-1 Backup Rule: Secure Your Data Today**

What would you recover if your laptop failed or a photo folder was overwritten? Keep the working files plus two backups, put one copy offsite, and restore an older file to prove the plan. The worked example below uses a laptop, a disconnected USB drive, and a versioned offsite backup.

{{< youtube id="HuNetlyglz4" enable="true" title="The 3-2-1 Backup Rule and How to Set Up Your Backups #321BackupRule #ExternalHardDrive #CloudStorage" >}}

[Watch on YouTube](https://www.youtube.com/watch?v=HuNetlyglz4)

______

## Understanding the 3-2-1 Backup Rule

The 3-2-1 rule separates copies across storage types and locations:

- **3** copies of your data are created
- **2** different storage types are used
- **1** copy is stored offsite

In essence, you have three copies of your data: the original copy and two backups. These copies are stored across two different storage types, such as an external hard drive and a cloud storage service. Also, one of the backup copies is stored offsite, providing an additional layer of protection against physical disasters such as fires or floods.

The working copy and local backup often share a site. The [CISA backup guidance](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-165a) recommends offline backups and regular restoration checks.

______


### Why You Should Use the 3-2-1 Backup Rule

There are several reasons why you should consider using the 3-2-1 backup rule to protect your data:

- **Protection Against Data Loss**: Data loss can occur for a variety of reasons, including hardware failure, cyber attacks, and natural disasters. By having three copies of your data stored across multiple locations, you can reduce the risk of losing all your data at once.
- **Redundancy**: The 3-2-1 backup rule provides redundancy by having multiple copies of your data stored across different locations and storage types. If one copy fails or becomes corrupted, you can still rely on the other copies to recover your data.
- **Quick and Easy Recovery**: Having multiple copies of your data also makes it easier to recover in the event of data loss. You can quickly restore your data from a backup without having to go through the time-consuming process of recreating lost files.
- **Cost-Effective**: While it may seem costly to create three copies of your data, the 3-2-1 backup rule can be cost-effective in the long run. By preventing data loss and reducing the need for expensive data recovery services, you can save money in the long term.
- **Compliance**: Certain industries may require businesses to have a backup strategy in place to comply with regulations. The 3-2-1 backup rule is a widely accepted standard that can help you meet these requirements.

______


## Implementing the 3-2-1 Backup Rule

Now that you understand the benefits of the 3-2-1 backup rule, it's time to implement it. Here are some tips to help you get started:

- **Choose Your Storage Types**: To implement the 3-2-1 backup rule, you need to choose two different storage types. Some popular options include external hard drives, cloud storage services, and network-attached storage (NAS) devices. Consider the amount of data you need to backup and choose storage types that can accommodate your needs.

- **Automate Your Backups**: Manually creating backups can be time-consuming and error-prone. Instead, consider automating your backups using backup software. Many backup software options are available, both free and paid. Some popular options include [Acronis](https://www.acronis.com/), [Backblaze](https://www.backblaze.com/), and [Carbonite](https://www.carbonite.com/).

- **Test Your Backups**: Creating backups is only the first step. You need to regularly test your backups to ensure that your data is recoverable in the event of data loss. Make sure you have a plan for testing your backups, whether it's a manual process or an automated one.

- **Store Your Backups Offsite**: Storing at least one copy of your backup offsite is an essential component of the 3-2-1 backup rule. Consider using a cloud storage service or storing a physical backup at a separate location from your primary backups.

- **Encrypt Your Backups**: It's important to ensure that your backups are secure from prying eyes. Consider using encryption to protect your backups from unauthorized access. Many backup software options include encryption features, but make sure to research and understand the encryption method being used.

- **Update Your Backups Regularly**: You need to update your backups regularly to ensure that you have the most up-to-date version of your data. Consider using incremental backups, which only back up the changes made since the last backup, to reduce backup time and storage space.

______

## Build a Family Photo Backup Plan

Use one non-sensitive photo. Save a test copy as `restore-check.jpg` and record its original dimensions. Keep real photos outside the test folder.

| Copy | Location | Example schedule |
| --- | --- | --- |
| Working copy | Photo folder on the laptop | Import new photos as usual. |
| Local backup | External USB drive | Run a versioned backup after each import or weekly. Eject and disconnect the drive afterward. |
| Offsite backup | Versioned backup service with protected account access | Run daily. Set retention long enough to recover an overwrite you notice later. |

Sync can propagate changes and deletions. Confirm your service retains prior versions and offers a restore option. Keep account recovery information and any backup encryption key available through a protected path separate from the laptop.

### Restore an Older Version

1. Back up the test folder to both targets. Check the timestamps and confirm the test file appears in each copy.
2. Crop only the test photo. Back up again and confirm both versions appear.
3. Restore the older offsite version to a fresh folder named `restore-test`. If the service downloads to a default folder, move the downloaded copy. Leave the working photo in place.
4. Open the restored copy and compare its dimensions with your original record. Reconnect the USB drive and restore its older version to a separate folder. Check the USB copy’s dimensions against your original record too. Record the version date and restore time for each copy. If either lacks the original, review retention and retest.

For a service or virtual machine, see the [home lab restore drill](/articles/homelab-backup-restore-drill/). It checks whether the restored application works.

## Conclusion

Wrapping up, the 3-2-1 backup rule is an essential backup strategy that ensures your data is stored securely across multiple locations and storage types. With the increasing threat of data loss due to cyber attacks, natural disasters, and hardware failures, you need to have a backup plan in place. By implementing the 3-2-1 backup rule, you can safeguard your valuable data, reduce the risk of data loss, and quickly recover from data loss. Take the time to choose your storage types, automate your backups, test your backups regularly, store your backups offsite, encrypt your backups, and update your backups regularly. By following these steps, you give yourself a separate copy to restore if your working files are lost.
