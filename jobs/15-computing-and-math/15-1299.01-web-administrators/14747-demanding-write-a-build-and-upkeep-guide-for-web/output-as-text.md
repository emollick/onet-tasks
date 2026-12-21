# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_Mary\_TradeCounter\_decisions.docx

[Open the file](output/Note_to_Mary_TradeCounter_decisions.docx) · Word document, 39 KB

**TradeCounter nodes: what has to be decided**

To: Mary Garcia Thursday, July 16, 2026 For Ann's change meeting

**August 14 works if you get two things agreed today: web12 leaves on July 30, and web11, 12 and 13 get a change on July 23.** The runbook assumes both.

##### Today

1.  **Mary: let web12 go on Thursday July 30,** not September 30. The database allows TradeCounter 240 connections. Six nodes need 270 even at the vendor's minimum; five need 228. Luis won't raise the limit before October 17. Five nodes carry 800 requests at once, and this summer's peak was 286. web12 stays as a switched-off spare, and web11 stays in because it runs the scheduled jobs. The other choice is web22 waiting until September 30. Ann needs the request by July 23.

2.  **Mary and Ann: a change on web11, 12 and 13, Thursday July 23, 20:00.** Today is the last day to file it. I do the work (runbook Appendix J). Without it web14 can't be started and July 28 slips. Layla can still begin on Monday. If it is refused, take web13 off the July 26 patch list: it would not come back from the reboot.

3.  **Juan's late orders are our fault.** web13's clock setting is an hour ahead, so it treats 4 pm as 5 pm. All four wrong orders on his list came from web13. The July 23 change fixes it. If he can't wait a week, a director can approve an emergency change.

4.  **Samir and Ann: file the F5 monitor change for July 23 too.** Today a node stays green when the shop on it is down.

##### In the next two weeks

- **Mary, before Layla starts Monday:** approve the runbook. web14 will be its first real run.

- **Samir, Fri July 17:** confirm the file share lets web14, 21 and 22 in. **By Tue July 28 (file by July 21):** open port 7800 both ways between Phoenix and Henderson. It is missing from his list, and web21 and web22 can't join without it.

- **Luis, Fri July 17:** confirm the database lets the three in, and that no orders start TC05, TC06 or TC07.

- **Luis and Susan, Mon July 20:** a TradeCounter database password, probably the live one, is readable in web13's shell history, which is in your folder. Agree how to change it, ideally on July 23. Please delete that file or lock it down.

- **Ann, by July 30:** take web12 off the August 2 and August 30 patch lists. Mark the August 23 and 30 groups "one at a time".

##### Later

- **Susan, Tue Sept 8:** order the new certificate, I send the request that day. The current one ends October 10. New public certificates now last 200 days at most, so this one runs out around the end of March. Our standard still says yearly. Please confirm with Kestrel.

- **Luis, before October 17:** the move is to PostgreSQL 17. BranchLink 8.4 supports only 14 to 16. Ask Merrow, or move to 16.

## RB-WEB-031\_TradeCounter\_Web\_Node\_Runbook.docx

[Open the file](output/RB-WEB-031_TradeCounter_Web_Node_Runbook.docx) · Word document, 210 KB

**TradeCounter web node**

Runbook: build, rebuild and look after a node

| Number   | RB-WEB-031                                                         | Owner       | Mary Garcia, Manager, Web Platform            |
|----------|--------------------------------------------------------------------|-------------|-----------------------------------------------|
| Revision | 1, July 16, 2026, for approval                                     | Next review | October 1, 2026 (web11 gone, certificate due) |
| Covers   | pb-web14, pb-web21, pb-web22, and pb-web13 once Appendix J is done | Approved by |                                               |

**Contents**

[**1 Read this first 2**](#read-this-first)

> [1.1 What you are building 2](#what-you-are-building)
>
> [1.2 Six rules that protect customers 2](#six-rules-that-protect-customers)
>
> [1.3 If you get stuck 2](#if-you-get-stuck)
>
> [1.4 Which parts to use 3](#which-parts-to-use)
>
> [1.5 Dates for the three nodes 3](#dates-for-the-three-nodes)
>
> [1.6 How the steps are written 3](#how-the-steps-are-written)

[**2 Values 4**](#values)

[**3 Check and update the server 6**](#check-and-update-the-server)

[**4 Account, document share and software 8**](#account-document-share-and-software)

[**5 nginx 10**](#nginx)

[**6 Set up BranchLink 12**](#set-up-branchlink)

[**7 First start 14**](#first-start)

[**8 Put the node into the pool 16**](#put-the-node-into-the-pool)

[**9 Looking after the nodes 17**](#looking-after-the-nodes)

> [9.1 Take a node out of the pool and put it back 17](#take-a-node-out-of-the-pool-and-put-it-back)
>
> [9.2 Monthly patching 17](#monthly-patching)
>
> [9.3 Newer Java or nginx 17](#newer-java-or-nginx)
>
> [9.4 Certificate 18](#certificate)
>
> [9.5 Hotfix or new BranchLink version 18](#hotfix-or-new-branchlink-version)
>
> [9.6 Passwords and settings 19](#passwords-and-settings)
>
> [9.7 Retire a node 19](#retire-a-node)
>
> [9.8 Add a node later 20](#add-a-node-later)
>
> [9.9 Rebuild a lost node 20](#rebuild-a-lost-node)

[**10 When something is wrong 21**](#when-something-is-wrong)

[**Appendices A to I: the files 22**](#appendices-a-to-i-the-files)

> [Appendix A nginx.conf 22](#appendix-a-nginx.conf)
>
> [Appendix B tradecounter.conf 23](#appendix-b-tradecounter.conf)
>
> [Appendix C branchlink.service 24](#appendix-c-branchlink.service)
>
> [Appendix D branchlink.properties 25](#appendix-d-branchlink.properties)
>
> [Appendix E server.xml 26](#appendix-e-server.xml)
>
> [Appendix F setenv.sh 26](#appendix-f-setenv.sh)
>
> [Appendix G log rotation 27](#appendix-g-log-rotation)
>
> [Appendix H kernel values 27](#appendix-h-kernel-values)
>
> [Appendix I tc-nodecheck 28](#appendix-i-tc-nodecheck)

[**Appendix J One-time change on web11, web12 and web13 30**](#appendix-j-one-time-change-on-web11-web12-and-web13)

[**Appendix K What differs from web13, and what was assumed 32**](#appendix-k-what-differs-from-web13-and-what-was-assumed)

[**Appendix L Build record 33**](#appendix-l-build-record)

#### 1 Read this first

##### 1.1 What you are building

TradeCounter is the ordering site for contractors and branches. Several identical servers, called nodes, share the work. Each node runs two programs. **nginx** is the web server: it takes the encrypted connection, serves pictures and style sheets, and passes everything else on. **BranchLink** is the shop itself, a Java program from Merrow Systems. The F5 spreads customers over the nodes.

(picture: Customers reach the F5 on port 443. The F5 passes them to nginx on the node. nginx passes them to BranchLink on port 8080. BranchLink uses the database, the file share, and every other node on port 7800.)

##### 1.2 Six rules that protect customers

| **Rule**                                                                         | **Why**                                                                                                                                                                                                |
|----------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Do not start BranchLink on a new node until the gate in step 7.1 says go.** | BranchLink opens all its database connections when it starts, in the F5 pool or not. All nodes share 240. On June 11 a first start used them up and customers could not check out for three minutes.   |
| **2. Never run schema --init.**                                                  | It drops every TradeCounter table, live, and does not ask first. The vendor guide lists it for a new cluster. This is not a new cluster. The only safe form is schema --check.                         |
| **3. Never give a node a number that has taken orders on another server.**       | The node number is part of every order number, and the counter is kept on the node. A second server with the same number issues order numbers that already exist. Table 3 has the numbers.             |
| **4. Run bl-admin.sh only as sudo -u branchlink.**                               | Run as root, it leaves files that BranchLink cannot open.                                                                                                                                              |
| **5. Do not copy files from web13 or any other node.**                           | Encrypted values work only on the server they were made on. web13 also has faults you would copy (Appendix K). Use the appendices.                                                                     |
| **6. Green on the F5 may not mean the shop works.**                              | The monitor asks for /healthz, which nginx answers by itself. It stays green with BranchLink stopped. A change to the monitor has been asked for. Until it is made, trust tc-nodecheck and not the F5. |

##### 1.3 If you get stuck

Nothing in Parts 3 to 7 is urgent. The node has no customers. If a step does not give what this book says, look in Part 10. If that does not clear it, do this and go no further:

systemctl disable --now branchlink

That gives back the database connections. Then write in ticket WEB-2291 the step number, the command and what it printed. Web Platform picks it up in the morning. **Never paste a password, key or ENC value into the ticket.**

If customers are affected, use step 8.6 to take the node out of the pool, then call the on-call phone.

##### 1.4 Which parts to use

| **Job**                                        | **Use**                                                           |
|------------------------------------------------|-------------------------------------------------------------------|
| Build web14, web21 or web22                    | Parts 3 to 8 in order. Print Appendix L and fill it in as you go. |
| Prepare web11, web12 and web13 (once, July 23) | Appendix J. Web Platform does this.                               |
| Take a node out for a while and put it back    | 9.1                                                               |
| Patching, certificate, hotfix, password        | 9.2 to 9.6                                                        |
| Retire a node, including web12 and web11       | 9.7                                                               |
| Add a node later                               | 9.8                                                               |
| Rebuild a lost node                            | 9.9                                                               |
| Something is wrong                             | Part 10                                                           |

##### 1.5 Dates for the three nodes

[TABLE]

Thu Aug 13 is the last change night before August 14. No pool changes on Thu Aug 6, the F5 firmware is done then. Times in this book are Phoenix time. Two dates rest on decisions not made when this was written: the July 23 change and web12 leaving on July 30. Step 7.1 catches it if either has not happened.

**Working time.** The index build in step 7.2 takes 30 to 40 minutes by itself. The build can be stopped and handed over after any step. Good places are marked in green. At the end of each shift, write the last finished step number in WEB-2291 and hand over the Appendix L sheet.

##### 1.6 How the steps are written

- Commands are on a blue background. Run one blue block at a time and read the text under it before the next. Every command is run on the new node as root (sudo -i), unless the step says otherwise.

- Text after "You should see" is what a good result looks like. Dates, sizes and process numbers will differ.

- Do the steps in order. Some fail later, with no message now, if they are swapped.

- If you log out and back in, run sudo -i and . /root/node.env again before you continue.

#### 2 Values

**Table 1. Values that differ from node to node**

| **Name in the steps**                       | **web14**                   | **web21**                   | **web22**                   |
|---------------------------------------------|-----------------------------|-----------------------------|-----------------------------|
| NODE (also the cookie route the F5 expects) | web14                       | web21                       | web22                       |
| NODE_ID (BranchLink node number)            | 5                           | 6                           | 7                           |
| NODE_IP                                     | 10.20.30.14                 | 10.40.30.21                 | 10.40.30.22                 |
| SNAT_NET (where F5 traffic comes from)      | 10.20.5.0/24                | 10.20.6.0/24                | 10.20.6.0/24                |
| Full name                                   | pb-web14.palobreasupply.com | pb-web21.palobreasupply.com | pb-web22.palobreasupply.com |
| Site                                        | Phoenix (PHX)               | Henderson (HND)             | Henderson (HND)             |
| Gateway                                     | 10.20.30.1                  | 10.40.30.1                  | 10.40.30.1                  |
| DNS servers                                 | 10.20.10.53, 10.20.10.54    | 10.40.10.53, 10.40.10.54    | 10.40.10.53, 10.40.10.54    |
| Time servers                                | 10.20.10.11, 10.20.10.12    | 10.40.10.11, 10.40.10.12    | 10.40.10.11, 10.40.10.12    |
| Server time zone (leave as delivered)       | America/Phoenix             | America/Los_Angeles         | America/Los_Angeles         |
| CPU / memory                                | 8 / 16 GB                   | 4 / 8 GB                    | 4 / 8 GB                    |

The Henderson servers run on Los Angeles time, but BranchLink must run on Phoenix time on every node because the 5:00 pm order cut-off is Phoenix time all year. The file in Appendix F sets that. In summer the two clocks agree, so a mistake would not show until November.

**Table 2. Values that are the same on every node**

[TABLE]

**Table 3. Node numbers. Update this table whenever a number is used**

| **Number** | **Server** | **State**                                                   |
|------------|------------|-------------------------------------------------------------|
| 1          | pb-web11   | In service until Sept 30, 2026. Runs the scheduled jobs.    |
| 2          | pb-web12   | In service. Planned out July 30, 2026.                      |
| 3          | pb-web13   | In service since June 16, 2026                              |
| 4          | pb-web10   | Retired November 2024. **Do not use again.**                |
| 5          | pb-web14   | Reserved for this build                                     |
| 6          | pb-web21   | Reserved for this build                                     |
| 7          | pb-web22   | Reserved for this build                                     |
| 8 to 15    | none       | Free. Take the lowest. 15 is the highest BranchLink allows. |

Each running node holds its pool plus 2 lock connections, so 42. The node with the scheduled jobs holds 10 more. The price loader on pb-batch01 holds 8 at all times. The limit for the role is 240 and stays there until at least the database move on October 17.

**Table 4. Database connections, limit 240**

| **When**                                | **Nodes running**      | **Connections**         |
|-----------------------------------------|------------------------|-------------------------|
| July 8, as found (pools 60, 60, 80)     | 11, 12, 13             | 224                     |
| After the July 23 change (all pools 40) | 11, 12, 13             | 144                     |
| web14 started                           | 11, 12, 13, 14         | 186                     |
| web21 started and web12 stopped         | 11, 13, 14, 21         | 186                     |
| web22 started                           | 11, 13, 14, 21, 22     | 228                     |
| If all six ran                          | 11, 12, 13, 14, 21, 22 | **270, over the limit** |
| web11 retired, jobs moved to web13      | 13, 14, 21, 22         | 186                     |

web21 may be started before web12 is stopped. That makes five nodes and 228. The sixth is the one that does not fit.

#### 3 Check and update the server

###### 3.1 Log in and write down which node this is

From a jump host, log in to the new node and become root. Check the name at the prompt. Start a printed Appendix L sheet.

ssh pb-web14 \# or pb-web21, pb-web22

sudo -i

###### 3.2 Create the values file

This file holds the four values that make this node different. Run the first command, paste the block, press Enter, then Ctrl+D. Shown for web14. **For web21 or web22, change the four values to your column in Table 1 before you paste.** Check that Word has not turned the quotes into curly ones.

cat \> /root/node.env

NODE=web14

NODE_ID=5

NODE_IP=10.20.30.14

SNAT_NET=10.20.5.0/24

cfgsum() { tr -d '\r' \< "\$1" \| sed 's/\[\[:space:\]\]\*\$//' \| grep -v '^\$' \| sha256sum \| cut -c1-10; }

Load it and check it against the server:

. /root/node.env

\[ "\$(hostname -s)" = "pb-\$NODE" \] && ip -br addr \| grep -q " \$NODE_IP/" && echo NAME AND ADDRESS OK

echo \$NODE \$NODE_ID \$NODE_IP \$SNAT_NET

You should see:

NAME AND ADDRESS OK

web14 5 10.20.30.14 10.20.5.0/24

Compare the second line with Table 1, value by value. cfgsum is a small helper. It prints a short checksum so you can tell whether a pasted file arrived whole.

###### 3.3 Check the delivered server

Network Services delivers the server with the operating system set up. Check it before you build on it.

cat /etc/redhat-release; subscription-manager release --show

nproc; free -m; df -h / /opt /var; swapon --show

ip route \| head -1; grep nameserver /etc/resolv.conf

timedatectl \| grep -E 'zone\|synchronized'; chronyc -n sources

getenforce; firewall-cmd --state; firewall-cmd --get-active-zones

| **Check**                  | **Right**                                                          |
|----------------------------|--------------------------------------------------------------------|
| Release                    | Red Hat Enterprise Linux 9.6, and Release: 9.6                     |
| CPU, memory                | As Table 1. free shows a few hundred MB less than the full figure. |
| Disks                      | / 40 GB, /opt 20 GB and /var 40 GB, each its own line. Swap 4 GB.  |
| Gateway, DNS, time servers | As Table 1. One time server has ^\* in front of it.                |
| Time zone                  | As Table 1. Leave it. Clock synchronized: yes.                     |
| Security                   | Enforcing, running, zone public on ens192                          |

**If anything differs:** stop. It goes back to Network Services (Samir Bowman). Do not correct it yourself.

###### 3.4 Bring the system up to date

dnf clean all

dnf -y update

reboot

Wait two minutes, log in again, then:

sudo -i

. /root/node.env

subscription-manager release --show

It must still say Release: 9.6.

###### 3.5 Install the packages and hold the tested versions

Give the exact versions. Plain dnf install nginx brings 1.20, which is too old.

dnf module enable -y nginx:1.24

dnf install -y nginx-1.24.0-4.module+el9.6.0+22785+4f0bc9a1 \\

java-17-openjdk-headless-17.0.15.0.6-2.el9 \\

nfs-utils tar curl bind-utils nmap-ncat \\

policycoreutils-python-utils python3-dnf-plugin-versionlock

dnf versionlock add nginx nginx-core nginx-filesystem java-17-openjdk-headless

nginx -v; java -version; dnf versionlock list

You should see:

nginx version: nginx/1.24.0

openjdk version "17.0.15" ...

nginx-1:1.24.0-4.module+el9.6.0+22785+4f0bc9a1.\*

nginx-core-1:1.24.0-4.module+el9.6.0+22785+4f0bc9a1.\*

nginx-filesystem-1:1.24.0-4.module+el9.6.0+22785+4f0bc9a1.\*

java-17-openjdk-headless-1:17.0.15.0.6-2.el9.\*

**If dnf cannot find a version:** stop. The nodes must match. Web Platform decides on another version.

###### 3.6 Set the kernel values

Paste **Appendix H** into the file (paste, Enter, Ctrl+D), then load it.

cat \> /etc/sysctl.d/90-branchlink.conf \# paste Appendix H, Enter, Ctrl+D

cfgsum /etc/sysctl.d/90-branchlink.conf

sysctl --system \> /dev/null; sysctl net.core.somaxconn vm.swappiness

You should see:

9929532a62

net.core.somaxconn = 8192

vm.swappiness = 10

###### 3.7 Check the network paths

nc -zv -w5 pb-db05.palobreasupply.com 5432

nc -zv -w5 pb-nas02.palobreasupply.com 2049

nc -zv -w5 pb-repo01.palobreasupply.com 443

nc -zv -w5 smtp-relay.palobreasupply.com 25

Each must say Connected. **If one does not:** note which, carry on to the end of Part 3, and tell Network Services. The database is needed at step 6.8, the share at step 4.3. Port 7800 to the other nodes is tested in step 7.1.

| **Safe to stop here.** The server is a plain, updated Linux machine. Nothing of TradeCounter is on it. |
|--------------------------------------------------------------------------------------------------------|

#### 4 Account, document share and software

###### 4.1 Create the BranchLink account with number 5210

The file share knows our files by number, not by name. With any other number BranchLink cannot write invoices.

getent passwd 5210; getent group 5210 \# must print nothing

groupadd -g 5210 branchlink

useradd -r -u 5210 -g 5210 -s /sbin/nologin -d /opt/branchlink branchlink

usermod -aG branchlink nginx

id branchlink; id nginx

You should see:

uid=5210(branchlink) gid=5210(branchlink) groups=5210(branchlink)

uid=991(nginx) gid=991(nginx) groups=991(nginx),5210(branchlink)

The number of nginx itself may differ. It must be in group 5210 so it can hand out documents. A warning about the number being outside the system range is harmless.

###### 4.2 Create the folders

mkdir -p /srv/tradecounter/docs /srv/tradecounter/static /root/install

mkdir -p /var/lib/branchlink/index /var/log/branchlink

chown -R branchlink:branchlink /var/lib/branchlink /var/log/branchlink

ls -ld /srv/tradecounter/docs

Leave /srv/tradecounter/docs owned by root. If the share is ever missing, BranchLink then fails where you can see it and does not write invoices to the local disk.

###### 4.3 Mount the document share, now and at every boot

echo 'pb-nas02.palobreasupply.com:/export/tradecounter/docs /srv/tradecounter/docs nfs4 rw,hard,nfsvers=4.2,\_netdev 0 0' \>\> /etc/fstab

systemctl daemon-reload

mount /srv/tradecounter/docs

findmnt /srv/tradecounter/docs

ls -ldn /srv/tradecounter/docs

Run the echo line only once. findmnt must show type nfs4. The folder must belong to 5210 5210. Then test writing:

sudo -u branchlink touch /srv/tradecounter/docs/.\$NODE-test

ls -ln /srv/tradecounter/docs/.\$NODE-test

sudo -u branchlink rm /srv/tradecounter/docs/.\$NODE-test

You should see:

-rw-r--r--. 1 5210 5210 0 Jul 20 23:10 /srv/tradecounter/docs/.web14-test

**If the mount says "access denied by server":** the share does not let this address in. Stop and pass it to Network Services. **If touch says "Permission denied":** check id branchlink. These are live customer documents, so change nothing else in this folder.

###### 4.4 Download the software and check it

cd /root/install

U=https://pb-repo01.palobreasupply.com/software

curl -fsSO \$U/branchlink/8.4.2/branchlink-8.4.2-linux-x64.tar.gz

curl -fsSO \$U/branchlink/8.4.2/BL-8.4.2-HF3.zip

curl -fsSO \$U/tradecounter/static/tradecounter-static-2026.06.tar.gz

sha256sum \*

You should see:

41d7b2c95e0f6a83c7d1940be28f5376a90ec4d815bf72603ce84a19d057fb26 BL-8.4.2-HF3.zip

9c1e5f0a7d3b42c86e14f9b07a52d8e3316fbc4907ae61d258730bc94fe1a6d7 branchlink-8.4.2-linux-x64.tar.gz

e07a64b1d93c58f2460bd71e8c25a90f7b134ed690c8f25ab3719de4056c82ba tradecounter-static-2026.06.tar.gz

These sums were taken from the files installed on web13. **If one differs:** delete the file and download it once more. If it still differs, stop.

###### 4.5 Unpack BranchLink

ls -d /opt/branchlink \# must say: No such file or directory

tar xzf /root/install/branchlink-8.4.2-linux-x64.tar.gz -C /opt --no-same-owner

mv /opt/branchlink-8.4.2 /opt/branchlink

chown -R branchlink:branchlink /opt/branchlink

chmod 750 /opt/branchlink/conf

restorecon -RF /opt/branchlink

ls -Z /opt/branchlink/bin/startup.sh

The last line must contain bin_t. Without restorecon the files keep the wrong security label and the service will not start.

###### 4.6 Unpack the static files and label them for good

tar xzf /root/install/tradecounter-static-2026.06.tar.gz -C /srv/tradecounter/static --no-same-owner

semanage fcontext -a -t httpd_sys_content_t '/srv/tradecounter/static(/.\*)?'

restorecon -RF /srv/tradecounter/static

ls -Z /srv/tradecounter/static

You should see the folders css fonts img js, each with httpd_sys_content_t. The semanage line matters. The monthly patch run resets labels, and without it the site loses its pictures and style sheets that night.

| **Safe to stop here.** Software is in place. Nothing runs, and nothing starts at boot. |
|----------------------------------------------------------------------------------------|

#### 5 nginx

###### 5.1 Install the certificate and key

On the jump host, open https://vault.palobreasupply.com, path web/tradecounter/tls. It has three items. Paste each into its file: run the command, paste, Enter, Ctrl+D.

umask 077

cat \> /etc/pki/tls/private/tradecounter.key \# paste tradecounter.key, Enter, Ctrl+D

umask 022

cat \> /root/install/tradecounter.crt \# paste tradecounter.crt, Enter, Ctrl+D

cat \> /root/install/intermediate.crt \# paste intermediate.crt, Enter, Ctrl+D

Join the two certificates. **Our certificate goes first, the intermediate second.**

cd /root/install

cat tradecounter.crt intermediate.crt \> /etc/pki/tls/certs/tradecounter-fullchain.pem

chmod 600 /etc/pki/tls/private/tradecounter.key

restorecon -F /etc/pki/tls/certs/tradecounter-fullchain.pem /etc/pki/tls/private/tradecounter.key

openssl x509 -in /etc/pki/tls/certs/tradecounter-fullchain.pem -noout -subject -enddate

openssl x509 -in /etc/pki/tls/certs/tradecounter-fullchain.pem -noout -pubkey \| sha256sum

openssl pkey -in /etc/pki/tls/private/tradecounter.key -pubout \| sha256sum

The subject must end in CN = tradecounter.palobreasupply.com. In July to September 2026 the end date is Oct 10 23:59:59 2026 GMT. The two long sums must be the same. **If they differ,** the key and certificate do not belong together, or the order is wrong. Paste again. The key must not be left in any other file.

###### 5.2 Install the two nginx files

Paste **Appendix A** into the first file and **Appendix B** into the second (paste, Enter, Ctrl+D).

cp -p /etc/nginx/nginx.conf /etc/nginx/nginx.conf.rpmorig

cat \> /etc/nginx/nginx.conf \# paste Appendix A, Enter, Ctrl+D

cat \> /etc/nginx/conf.d/tradecounter.conf \# paste Appendix B, Enter, Ctrl+D

cfgsum /etc/nginx/nginx.conf; cfgsum /etc/nginx/conf.d/tradecounter.conf

You should see:

46687ad54f

2228c49fc4

**If a sum differs,** the paste is not complete or a character changed. Paste that file again. Then put in this site's F5 address and test:

sed -i "s#@SNAT_NET@#\$SNAT_NET#" /etc/nginx/conf.d/tradecounter.conf

grep set_real_ip_from /etc/nginx/conf.d/tradecounter.conf

nginx -t

The address must match Table 1. nginx -t must say syntax is ok and test is successful.

###### 5.3 Let nginx reach BranchLink and the file share

setsebool -P httpd_can_network_connect on

setsebool -P httpd_use_nfs on

semanage boolean -l \| grep -E '^httpd\_(can_network_connect\|use_nfs) '

Both lines must show (on , on). The second "on" is what counts after a reboot. -P sets it.

###### 5.4 Open the firewall on this server

HTTPS only from the F5. Port 7800 from the web networks of both sites, so the nodes can talk to each other.

firewall-cmd --permanent --add-rich-rule="rule family=ipv4 source address=\$SNAT_NET service name=https accept"

firewall-cmd --permanent --add-rich-rule='rule family=ipv4 source address=10.20.30.0/24 port port=7800 protocol=tcp accept'

firewall-cmd --permanent --add-rich-rule='rule family=ipv4 source address=10.40.30.0/24 port port=7800 protocol=tcp accept'

firewall-cmd --reload

firewall-cmd --list-rich-rules

You should see three rules. Check the F5 address against Table 1.

###### 5.5 Start nginx and test it

systemctl enable --now nginx

curl -sk https://127.0.0.1/healthz

curl -skI https://127.0.0.1/static/css/tradecounter.css \| head -1

curl -sk -o /dev/null -w '%{http_code}\n' https://127.0.0.1/bl/status

You should see:

ok

HTTP/2 200

502

502 is right at this point: nginx works and BranchLink is not running yet. **If the second line says 403,** redo the label commands in step 4.6. On the F5 this member may go green now, or only after step 7.3, depending on the monitor (rule 6). Either is fine. It is disabled, so no customer can reach it.

| **Safe to stop here.** nginx runs and starts at boot. BranchLink is not set up yet. |
|-------------------------------------------------------------------------------------|

#### 6 Set up BranchLink

Do not start BranchLink anywhere in this part.

###### 6.1 Install the three BranchLink files

Paste **Appendix D**, **E** and **F** (paste, Enter, Ctrl+D each time).

cd /opt/branchlink

cp -p conf/server.xml conf/server.xml.vendor

cat \> conf/branchlink.properties \# paste Appendix D, Enter, Ctrl+D

cat \> conf/server.xml \# paste Appendix E, Enter, Ctrl+D

cat \> bin/setenv.sh \# paste Appendix F, Enter, Ctrl+D

cfgsum conf/branchlink.properties; cfgsum conf/server.xml; cfgsum bin/setenv.sh

You should see:

54260f1e6e

c35adb0ef1

19fceb32f6

###### 6.2 Put in this node's values

sed -i "s#@NODE@#\$NODE#; s#@NODE_ID@#\$NODE_ID#; s#@NODE_IP@#\$NODE_IP#" conf/branchlink.properties conf/server.xml

chown branchlink:branchlink conf/branchlink.properties conf/server.xml bin/setenv.sh

chmod 640 conf/branchlink.properties conf/server.xml

chmod 750 bin/setenv.sh

restorecon -F conf/branchlink.properties conf/server.xml bin/setenv.sh

grep -E 'nodeId\|bindAddress\|peers' conf/branchlink.properties; grep jvmRoute conf/server.xml

You should see, for web14:

cluster.nodeId=5

cluster.bindAddress=10.20.30.14

cluster.peers=10.20.30.11,10.20.30.12,10.20.30.13,10.20.30.14,10.40.30.21,10.40.30.22

\<Engine name="Catalina" defaultHost="localhost" jvmRoute="web14"\>

Compare with Table 1. A wrong node number damages order numbers. A wrong jvmRoute makes customers jump between nodes.

###### 6.3 Encrypt the two secrets on this node

Create this node's own key, then encrypt the two secrets with it. encrypt asks for the value and does not show it. **Do not put the value on the command line,** it would stay in the shell history. First the password from Vault web/tradecounter/db, then the secret from web/tradecounter/session.

sudo -u branchlink bin/bl-admin.sh init-key

sudo -u branchlink bin/bl-admin.sh encrypt \# paste the database password, Enter

sudo -u branchlink bin/bl-admin.sh encrypt \# paste the session secret, Enter

Each encrypt prints one ENC(...) string. Open the file:

vi conf/branchlink.properties

Replace ENC(@DB_PASSWORD@) with the first string and ENC(@SESSION_SECRET@) with the second, brackets included. Save, then check that nothing is left to fill in:

grep -nE '@\[A-Z\_\]+@' conf/branchlink.properties conf/server.xml /etc/nginx/conf.d/tradecounter.conf

ls -l conf/.blkey conf/branchlink.properties

grep must print nothing. Both files belong to branchlink. If init-key says the key already exists, someone has done this step. Keep that key.

###### 6.4 Install the service file

Paste **Appendix C** (paste, Enter, Ctrl+D). **Do not enable or start the service.** That comes in Part 7.

cat \> /etc/systemd/system/branchlink.service \# paste Appendix C, Enter, Ctrl+D

cfgsum /etc/systemd/system/branchlink.service

systemctl daemon-reload

systemctl is-enabled branchlink

The sum must be 815b15f629 and the last line disabled.

###### 6.5 Install log rotation

Paste **Appendix G**.

cat \> /etc/logrotate.d/branchlink \# paste Appendix G, Enter, Ctrl+D

cfgsum /etc/logrotate.d/branchlink

logrotate -d /etc/logrotate.d/branchlink 2\>&1 \| grep -i error

The sum must be 45a51585c5. The second command must print nothing.

###### 6.6 Install the check script

Paste **Appendix I**. This script only reads. You will use it after every change from now on.

cat \> /usr/local/sbin/tc-nodecheck \# paste Appendix I, Enter, Ctrl+D

cfgsum /usr/local/sbin/tc-nodecheck

chmod 755 /usr/local/sbin/tc-nodecheck

bash -n /usr/local/sbin/tc-nodecheck

The sum must be 243842ceea. The last command must print nothing.

###### 6.7 Apply hotfix HF3

cp /root/install/BL-8.4.2-HF3.zip /var/lib/branchlink/

chown branchlink:branchlink /var/lib/branchlink/BL-8.4.2-HF3.zip

cd /opt/branchlink

sudo -u branchlink bin/bl-admin.sh patch apply /var/lib/branchlink/BL-8.4.2-HF3.zip

sudo -u branchlink bin/bl-admin.sh patch list

sudo -u branchlink bin/bl-admin.sh version

rm /var/lib/branchlink/BL-8.4.2-HF3.zip

patch list must show HF3 applied. version must show 8.4.2 and Java 17.0.15. The hotfix says an index rebuild is required. That is step 7.2.

###### 6.8 Check the database

| **STOP.** The word is --check. The other option, --init, deletes the live database. |
|-------------------------------------------------------------------------------------|

sudo -u branchlink bin/bl-admin.sh schema --check

You should see OK. This uses one database connection for a moment and is safe while customers are ordering. **If it cannot log in:** redo step 6.3 for the password. **If the database refuses this server's address, or it prints a difference:** stop. Pass it to Luis Stone (database).

| **Safe to stop here.** Everything is installed. BranchLink has never started and will not start at boot. This is as far as web14 can go before the July 23 change is closed. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 7 First start

###### 7.1 The gate: may this node start?

Do this on the same night as the start, not earlier. All answers must be yes.

**A. Are web11, web12 and web13 ready?** web14 only: the July 23 change (Appendix J) is closed as done. Check on any of the three:

ssh -t pb-web13 "sudo grep -E 'peers\|poolSize' /opt/branchlink/conf/branchlink.properties"

All six addresses must be in cluster.peers and the pool must be 40.

**B. Is there room in the database?** On a jump host, count the connections of each node:

for h in web11 web12 web13 web14 web21 web22; do

printf '%s ' \$h; ssh pb-\$h "ss -Htn state established '( dport = :5432 )' \| wc -l"

done

Add the numbers up and add 8 for the price loader. A server that is not built yet gives an error or 0. Count it as 0.

| **Starting** | **Total before should be** | **Go if the total is** | **Total after** |
|--------------|----------------------------|------------------------|-----------------|
| web14        | 144                        | 198 or less            | 186             |
| web21        | 144 (web12 stopped) or 186 | 198 or less            | 186 or 228      |
| web22        | 186, with web12 showing 0  | 198 or less            | 228             |

| **STOP.** If the total is over 198, do not start. The node needs 42 and the limit is 240. For web22 it means web12 is still running. |
|--------------------------------------------------------------------------------------------------------------------------------------|

**C. Can the nodes reach each other?** web21 and web22 only. Port 7800 must be open through the inter-site firewall both ways. From the new node:

for a in 11 13 14; do nc -zv -w5 10.20.30.\$a 7800; done

Then the other way. Listen on the new node, and test from web13 in a second window:

timeout 120 nc -lk \$NODE_IP 7800 \# on the new node

ssh pb-web13 "nc -zv -w5 10.40.30.21 7800" \# from a jump host; .22 for web22

Every line must say Connected. **If not:** stop, the rule is missing. Tell Network Services.

**D. Is the database password still the one you encrypted?** In Vault, look at the date on web/tradecounter/db. If it is later than your step 6.3, encrypt the new password and replace it in the file. If Vault also gives a new login name, put that in datasource.main.user.

###### 7.2 Build the search index

Allow 30 to 40 minutes. Keep the window open. If the connection drops, run it again from the start.

cd /opt/branchlink

sudo -u branchlink bin/bl-admin.sh index --rebuild

ls -ldn /var/lib/branchlink/index

It ends with index READY. The folder must belong to 5210 5210. Without an index, searches on this node find nothing and show no error.

###### 7.3 Start BranchLink and watch the log

Open a second window on the node first and follow the log there:

tail -F /var/log/branchlink/catalina.out

In the first window:

systemctl start branchlink

After 60 to 90 seconds the log must show BL-0001 node 5 ready (6 for web21, 7 for web22).

[TABLE]

###### 7.4 Check the node

Give tc-nodecheck the number of nodes that now run BranchLink, **this one included**. That is every node that showed more than 0 in step 7.1 B, plus one. **web14: 4. web21: 4 if web12 is stopped, 5 if not. web22: 5.** The commands in this book show 4.

systemctl enable branchlink

tc-nodecheck 4

Every line must start with PASS and the last line must be RESULT ALL PASS. **If not,** look up the line in Part 10. Then count the connections again as in 7.1 B. The total must match "Total after".

###### 7.5 Prove that it survives a patch night

The monthly patch run resets the security labels and reboots, with no one watching. Do the same now:

restorecon -RF /etc /opt /srv/tradecounter/static

reboot

Wait four minutes, log in, and check again with the same number:

sudo -i

. /root/node.env

tc-nodecheck 4

It must be ALL PASS with nothing started by hand. **If it is not, the node is not ready for the pool,** even if you can repair it by hand.

###### 7.6 Leave it running overnight

Leave BranchLink running without customers for at least one night. The next shift checks:

tc-nodecheck 4

grep -cE 'FATAL\|BL-1702\|BL-1402\|BL-1405' /var/log/branchlink/catalina.out

The count must be 0. BL-1702 on a Henderson node means idle connections are being cut between the sites. BL-1402 means another node does not have this one in its list.

| **Safe to stop here.** The node runs, holds its 42 connections and knows the other nodes. No customer reaches it. Next is the change night. |
|---------------------------------------------------------------------------------------------------------------------------------------------|

#### 8 Put the node into the pool

Only in its change window: web14 CHG-4431, web21 CHG-4432, web22 CHG-4433. One node per night.

###### 8.1 Check the change and the node

See that the change is approved and open it. Then, with the number of running nodes as in 7.4:

. /root/node.env

tc-nodecheck 4

ALL PASS, or the node does not go in tonight.

###### 8.2 Check the other nodes

In the F5, pool_tradecounter_443: all other running members are green and enabled. If one is down, stop. Sort that out first.

###### 8.3 Enable the member

In the F5, open the pool member for this node. It must be green. Set it to **Enabled** and update. Write the time down.

###### 8.4 Watch it for 30 minutes

tail -f /var/log/nginx/tradecounter.access.log

Customer requests must appear within a minute or two. The number right after the closing quote of the request is the result. 200, 302 and 304 are good. A single 502 or 503 is worth a look, a run of them means take the node out (8.6). The first address on each line must be a customer's, not 10.20.5.x or 10.20.6.x. After 10 and after 30 minutes:

tc-nodecheck 4 \| tail -12

tail -5 /var/log/nginx/tradecounter.error.log

grep -E 'FATAL\|BL-1' /var/log/branchlink/catalina.out \| tail

###### 8.5 See a real order

grep -oE "TC\$(printf %02d \$NODE_ID)-\[0-9\]+" /var/log/nginx/tradecounter.access.log \| sort -u \| tail -3

An order number such as TC05-0000012 shows that customers check out on this node. In a quiet hour there may be none. Note that, and the day shift looks again.

###### 8.6 If it goes wrong: take it out again

In the F5, set the member to **Forced Offline**. That moves its customers to the other nodes at once. Then run systemctl stop branchlink, put the time in the change record and call the on-call phone if customers were affected. The node can stay stopped. The next change night is the next try, with a new record.

###### 8.7 Finish

- Take the node out of maintenance in Zabbix. Until you do, nobody is told when it breaks.

- Close the change with the result of tc-nodecheck.

- Remove the certificate copies: rm /root/install/\*.crt

- Update WEB-2291. File the Appendix L sheet with it.

- Tell Web Platform to mark the node in service in Table 3.

#### 9 Looking after the nodes

Anything that restarts, reloads or changes a node in the pool needs a change record. From June 1 to August 31 that is Tuesday or Thursday, 20:00 to 23:00, and the request must be in five business days before. Work on one node at a time.

##### 9.1 Take a node out of the pool and put it back

Other procedures use this one.

**Out**

1.  Check that all other members are green and enabled.

2.  In the F5, set the member to **Disabled**. Customers who are on it stay, new ones go elsewhere.

3.  Wait 15 minutes. Then set it to **Forced Offline**. Customers left on it move to another node and stay logged in.

4.  If BranchLink has to be down: systemctl stop branchlink

**In**

- If you stopped it: systemctl start branchlink, then wait for BL-0001 node N ready in /var/log/branchlink/catalina.out.

- Run tc-nodecheck N, N being the number of nodes running. It must say ALL PASS. web11 and web12 do not have this script. There, curl -s http://127.0.0.1:8080/bl/status must begin with "status":"UP" and show the right number of members.

- In the F5, set the member to **Enabled**. Watch the access log for five minutes.

Taking a node out of the F5 does not free its database connections. Stopping BranchLink does.

##### 9.2 Monthly patching

The patch playbook does it on the group's Sunday at 02:00: out of the pool, dnf update, security labels reset, reboot, back into the pool when the F5 monitor is green. nginx and Java are held and do not move.

| **Group** | **Nodes**                                  | **Next dates**                  |
|-----------|--------------------------------------------|---------------------------------|
| B         | web13, web14                               | July 26 (web13 only), August 23 |
| C         | web21, web22, and web11 until September 30 | August 2 (web11), August 30     |


… (the rest is in the original file)
