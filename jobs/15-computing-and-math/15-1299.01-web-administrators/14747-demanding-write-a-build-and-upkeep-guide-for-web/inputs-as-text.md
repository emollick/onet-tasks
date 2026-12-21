# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BranchLink\_8.4\_Install\_Guide\_BL-IG-84C.pdf

[Open the file](inputs/BranchLink_8.4_Install_Guide_BL-IG-84C.pdf) · PDF, 27 KB

```
--- page 1 of 14 ---
BranchLink Commerce Server 8.4
Installation and Configuration Guide - Linux
Document BL-IG-84, revision C
March 2026
Applies to 8.4.0, 8.4.1 and 8.4.2
Merrow Systems, Inc.
Customer Support: support@merrowsystems.com

--- page 2 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
2
Contents
4
1 About this guide
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 4
1.1 Conventions
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 4
1.2 Changes in revision C
5
2 Requirements
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 5
2.1 Server
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 5
2.2 Software
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 5
2.3 Network ports
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 5
2.4 Kernel settings
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 5
2.5 Shared documents
6
3 Planning a cluster
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 6
3.1 Node number
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 6
3.2 Peers
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 6
3.3 Values shared by all nodes
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 6
3.4 Scheduled jobs
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 6
3.5 Route name
7
4 Sizing
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
4.1 Main database pool
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
4.2 Request threads
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
4.3 Heap
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
4.4 Example
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 7
4.5 Database server
8
5 Installing the first node of a new cluster
8
6 Adding a node to a running cluster
9
7 Configuration reference
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 9
7.1 Cluster and jobs
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 9
7.2 Database
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 9
7.3 Documents and search
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 10
7.4 Web session
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 10
7.5 Orders
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 10
7.6 Mail and logging
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 10
7.7 Encrypted values
11
8 Java settings

--- page 3 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
3
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 11
8.1 Running as a systemd service
11
9 Front-end web server
12
10 Administration tool
12
11 Status page and logs
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 12
11.1 Status page
 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 12
11.2 Logs
13
12 Hotfixes
13
13 Messages
14
Appendix A Sample properties file

--- page 4 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
4
1 About this guide
This guide tells a Linux administrator how to install BranchLink Commerce Server 8.4, how to join further
nodes to a running cluster, and what each setting does. It covers the application server only. The web
server in front of it, the load balancer and the database server belong to the customer. Chapter 9 gives the
settings BranchLink needs from a front-end web server.
BranchLink ships as one compressed archive that contains the application and the Apache Tomcat 9
runtime it was tested with. Do not replace the bundled Tomcat with the one from your distribution.
1.1 Conventions
$BL_HOME is the directory the archive is installed in. The default is /opt/branchlink. Commands that
start with bl$ run as the BranchLink service account. Commands that start with # run as root.
1.2 Changes in revision C
Section
Change
3.1
Node number range reduced from 1-31 to 1-15. One digit group in the order number is now used for the
sales channel.
4.1
Minimum main pool raised from 25 to 40 after the checkout change in 8.4.0.
7.2
Two connection settings added: maxLifetimeSeconds and keepaliveSeconds.
12
Hotfix procedure rewritten. A hotfix may now ask for an index rebuild.

--- page 5 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
5
2 Requirements
2.1 Server
Item
Minimum
Remarks
Processor
4 cores
8 cores for busy sites
Memory
8 GB
See section 4.3 for heap size
$BL_HOME
4 GB free
Archive is about 400 MB, 1.3 GB unpacked with the web applications
Search index
8 GB free
Local disk only. Network storage is not supported
Logs
10 GB free
30 days at INFO
2.2 Software
Item
Supported
Operating system
Red Hat Enterprise Linux 8.8 or later and 9.2 or later, x86-64. SELinux may be enforcing.
Java
OpenJDK 17, headless package. Java 21 is not supported in 8.4; bl-admin.sh stops with
"unsupported class loader".
Database
PostgreSQL 14, 15 or 16
Front-end web server
nginx 1.22 or later, Apache httpd 2.4
2.3 Network ports
Port
From
To
Use
8080/tcp
Front-end web server on same
host
BranchLink
HTTP. Bind to loopback
8005/tcp
Same host
BranchLink
Shutdown listener. Loopback only
7800/tcp
Every cluster node
Every other cluster node
Cluster membership and cache messages.
Each node opens connections to each other
node, so the port must be open in both
directions between every pair
5432/tcp
Every cluster node
Database server
SQL
2049/tcp
Every cluster node
File server
Shared documents, if NFS is used
2.4 Kernel settings
Set net.core.somaxconn to 8192 and vm.swappiness to 10. Set the open file limit of the service to at
least 16384.
2.5 Shared documents
Invoices, statements and spec sheets are written to the directory named by docs.root. All nodes must
see the same directory and must be able to write to it. BranchLink creates missing subdirectories itself and
does not check what kind of file system it is writing to.

--- page 6 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
6
3 Planning a cluster
A BranchLink cluster is two or more nodes that share one database, one document directory and one
cluster name. Nodes are equal. Any node can take any customer request.
3.1 Node number
Each node has a number from 1 to 15 in cluster.nodeId. The number must be unique in the cluster. It
forms part of every order number the node issues (TC03-0041877 was issued by node 3) and the
sequence behind it is kept in the files of that node, not in the database. For this reason a number that has
issued orders stays with its first server for good. Giving it to another server restarts the sequence and
produces order numbers that already exist.
3.2 Peers
cluster.peers lists the address of every node in the cluster, including the node itself, separated by
commas. The list is read when the service starts. It must be the same on every node: a node accepts a
connection only from an address in its own list. A listed peer that cannot be reached is tried again every 30
seconds and logged once an hour at WARN. This does no harm.
Nodes use the cluster channel to tell each other when a price, a stock level or a customer record has
changed. A node outside the channel keeps serving from its own cache until the entry expires, which is 12
hours for contract prices.
For locks and membership each node also holds two database connections of its own, open for as long as
the service runs. They are not taken from the pools in chapter 4.
3.3 Values shared by all nodes
cluster.name, session.sharedSecret, the database settings and all order.* settings must have
the same meaning on every node. The shared secret signs the login cookie. If it differs on one node,
customers who move to that node are logged out.
3.4 Scheduled jobs
End-of-day batching, statement mailing and cache clean-up run on the node that has
jobs.enabled=true. Exactly one node in a cluster must have it. With none, statements stop. With two,
customers get two of each statement. The scheduler uses its own connection pool, datasource.jobs,
which is opened only on the node where jobs are enabled.
3.5 Route name
If the load balancer keeps a customer on one node by reading the session cookie, set jvmRoute on the
Engine element in conf/server.xml. The value is added to the session identifier after a dot and must be
different on each node.

--- page 7 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
7
4 Sizing
Work in this order: database pool, then request threads, then heap. Each depends on the one before it.
4.1 Main database pool
datasource.main.poolSize is a fixed number. All connections are opened while the service starts, and
the service holds them until it stops, whether or not customers are using the node. If the database refuses
any of them, the service logs FATAL, keeps trying and reports DOWN.
The supported range is 40 to 120 on each node. Below 40 a checkout can hold its request thread while it
waits for its second connection, and a busy node can lock up. Merrow does not support production nodes
below 40.
4.2 Request threads
Set maxThreads on the Connector in conf/server.xml to four times the main pool size. More threads
than this only wait for connections and time out. Fewer leave connections unused. Plan on one thread for
each request in progress at the busiest moment.
4.3 Heap
Heap in MB = 2,048 + (10 x maxThreads). Set -Xms and -Xmx to the same value. The heap must not be
more than half of the physical memory of the server. Change it whenever maxThreads changes.
4.4 Example
Main pool
maxThreads
Heap
Smallest server
60
240
4,448 MB
12 GB
100
400
6,048 MB
12 GB
120
480
6,848 MB
16 GB
4.5 Database server
BranchLink does not know the connection limits of the database server or of the login role. Ask your
database administrator how many connections the BranchLink role may open, and keep the whole cluster,
with everything else that uses the role, inside that number.

--- page 8 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
8
5 Installing the first node of a new cluster
Use this chapter only for a new cluster with an empty database. To add a server to a cluster that is already
running, see chapter 6.
1. Install Java 17 and create the service account and group.
2. Unpack the archive into $BL_HOME and give ownership to the service account.
3. Create the index and log directories and give ownership to the service account.
4. Copy conf/branchlink.properties.sample to conf/branchlink.properties and edit it.
See chapter 7.
5. Create the encryption key of this installation: bl$ bin/bl-admin.sh init-key
6. Encrypt the database password and the shared secret, and paste the results into the properties file:
bl$ bin/bl-admin.sh encrypt
7. Create the schema: bl$ bin/bl-admin.sh schema --init
8. Apply the current hotfix, if there is one. See chapter 12.
9. Build the search index: bl$ bin/bl-admin.sh index --rebuild
10. Create bin/setenv.sh. See chapter 8.
11. Start the service and check the status page. See chapter 11.
6 Adding a node to a running cluster
Follow chapter 5 with these differences.
1. Choose a node number that has never been used in this cluster (3.1).
2. Bring cluster.peers up to date on every node, not only the new one, and restart each of them in
turn (3.2).
3. Do not create the schema. Run schema --check instead. It reads the version and changes nothing.
4. The new node must run the same version and the same hotfix as the rest of the cluster.
5. Build the index on the new node before customers reach it. Until it is built, catalog searches on that
node return no results and no error.

--- page 9 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
9
7 Configuration reference
All settings are in conf/branchlink.properties. A setting that is absent or commented out has its
default value. The file is read once, at start.
7.1 Cluster and jobs
Setting
Default
Meaning
cluster.name
none
Name of the cluster. Same on all nodes
cluster.nodeId
none
1 to 15. See 3.1
cluster.bindAddress
none
Address of this server on which the cluster port listens.
Must be one of the addresses in cluster.peers
cluster.port
7800
Same on all nodes
cluster.peers
none
See 3.2
cluster.heartbeatSeconds
10
Interval between heartbeats on the cluster channel and
on the two lock connections
jobs.enabled
false
See 3.4
7.2 Database
Setting
Default
Meaning
datasource.main.url
none
JDBC URL
datasource.main.user
none
Login role
datasource.main.password
none
Plain text or ENC(...)
datasource.main.poolSize
60
See 4.1
datasource.main.waitSeconds
30
How long a request waits for a free connection
datasource.main.maxLifetimeSeconds
1800
A pooled connection is closed and replaced when it
reaches this age. A connection in use is left until it is
returned
datasource.main.keepaliveSeconds
0
How often an idle pooled connection is exercised with a
short query. 0 means never. Smallest value 30
datasource.jobs.poolSize
10
Connections held by the scheduler. See 3.4
datasource.jobs.*
as main
url, user and password are taken from main if absent
7.3 Documents and search
Setting
Default
Meaning
docs.root
none
See 2.5
docs.sendfileHeader
none
If set, BranchLink hands downloads to the web server
with this header and does not send the file itself
docs.sendfilePrefix
/docs/
Internal path on the web server that maps to docs.root
search.index.path
$BL_HOME/index
Local directory. Each node keeps its own index
search.maxResults
500

--- page 10 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
10
7.4 Web session
Setting
Default
Meaning
session.sharedSecret
none
At least 32 characters. Plain text or ENC(...). See 3.3
session.timeoutMinutes
30
web.externalUrl
none
Address customers use. Goes into e-mail links
7.5 Orders
Setting
Default
Meaning
order.cutoff
17:00
Orders submitted after this time get the next business day
as ship date. The node that takes the order applies it,
using the local time of its Java process
order.cutoff.days
MON-FRI
Days on which same-day shipping is offered
order.numberPrefix
BL
Two letters
order.attachment.maxMb
10
The web server and the Connector must allow at least
this size plus 10 percent
7.6 Mail and logging
Setting
Default
Meaning
mail.smtp.host
localhost
mail.smtp.port
25
mail.from
none
log.dir
$BL_HOME/logs
Also holds catalina.out and index.log
log.level
INFO
ERROR, WARN, INFO, DEBUG
7.7 Encrypted values
bl-admin.sh encrypt turns a secret into an ENC(...) string with the key in conf/.blkey. init-key
creates that file at random and refuses to overwrite one that exists. If the service cannot decrypt a value, it
stops with BL-1107 bad padding.

--- page 11 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
11
8 Java settings
startup.sh reads bin/setenv.sh if it exists. Put all Java options there. A typical file:
#!/bin/sh
CATALINA_OPTS="-Xms4448m -Xmx4448m -XX:+UseG1GC"
CATALINA_OPTS="$CATALINA_OPTS -XX:MaxMetaspaceSize=512m"
CATALINA_OPTS="$CATALINA_OPTS -Duser.timezone=US/Mountain"
CATALINA_OPTS="$CATALINA_OPTS -Dfile.encoding=UTF-8 -Djava.net.preferIPv4Stack=true"
export CATALINA_OPTS
If user.timezone is not set, Java takes the time zone of the operating system. Set it to the zone in which
your order cut-off is stated.
8.1 Running as a systemd service
Use Type=forking with startup.sh and shutdown.sh, and set CATALINA_PID. Allow three minutes
for a start. Merrow does not supply a unit file.
9 Front-end web server
Forward /bl/ to port 8080 on loopback without changing the path. Send the original host name, the client
address in X-Forwarded-For and X-Forwarded-Proto: https. If these are missing, BranchLink
builds links with http and the wrong host. Allow 120 seconds for a reply. Allow request bodies of at least
order.attachment.maxMb plus 10 percent.
If docs.sendfileHeader is X-Accel-Redirect, the web server account needs read access to
docs.root. Documents are created with the umask of the BranchLink service and belong to its group.

--- page 12 of 14 ---
BranchLink 8.4 Installation and Configuration Guide  BL-IG-84 rev C
12
10 Administration tool
bin/bl-admin.sh must be run as the service account. If root runs it, files in the index and log directories
end up owned by root and the service cannot open them.
Command
What it does
Service
version
Shows product and Java version
any
init-key
Creates conf/.blkey
stopped
encrypt [value]
Prints the ENC(...) string for a value. Without a value it asks for one and
does not show it on screen
any
schema --check
Compares the database schema with the installed version. Prints OK or the
difference. Uses one connection
any
schema --init
Creates the schema. Tables that exist are dropped first. There is no prompt
stopped, all nodes
index --rebuild
Deletes and rebuilds the local search index. Allow 30 to 40 minutes for
250,000 items. Uses four connections while it runs. Prints "index READY" at
the end
stopped
patch apply file
Installs a hotfix
stopped
patch rollback id
Removes a hotfix
stopped
patch list
Lists hotfixes and their state
any
11 Status page and logs
11.1 Status page
GET /bl/status needs no login. It returns HTTP 200 and "status":"UP" when the node has its full
database pool, can write to docs.root and has joined the cluster. Otherwise it returns HTTP 503 and
"status":"DOWN".
Field
Meaning
node, version
Node number, product version and hotfix
db
State, pool size and connections in use
docs
UP if a test file could be written to docs.root and removed
cluster.members
Number of nodes this node can see at this moment, itself included
index
READY, BUILDING or EMPTY. Does not affect status
time
Current time of the Java process, with offset from UTC
11.2 Logs

… (the rest is in the original file)
```

## TradeCounter\_node\_plan\_rev9.xlsx

[Open the file](inputs/TradeCounter_node_plan_rev9.xlsx) · Excel workbook, 9 KB

**Sheet: Nodes**

| TradeCounter web nodes  -  S. Bowman, Network Services  -  rev 9, 2026-07-08 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Host | FQDN | Site | VLAN | IP / prefix | Gateway | vCPU | RAM GB | OS disk GB | /opt GB | /var GB | OS | VM status | Pool status 7/8 |
| pb-web11 | pb-web11.palobreasupply.com | PHX | 120 | 10.20.30.11/24 | 10.20.30.1 | 8 | 16 | 40 | 20 | 40 | RHEL 8.10 | In service | Enabled |
| pb-web12 | pb-web12.palobreasupply.com | PHX | 120 | 10.20.30.12/24 | 10.20.30.1 | 8 | 16 | 40 | 20 | 40 | RHEL 8.10 | In service | Enabled |
| pb-web13 | pb-web13.palobreasupply.com | PHX | 120 | 10.20.30.13/24 | 10.20.30.1 | 8 | 16 | 40 | 20 | 40 | RHEL 9.6 | In service | Enabled (since 6/16) |
| pb-web14 | pb-web14.palobreasupply.com | PHX | 120 | 10.20.30.14/24 | 10.20.30.1 | 8 | 16 | 40 | 20 | 40 | RHEL 9.6 | Base image delivered 7/6 | Member created, disabled |
| pb-web21 | pb-web21.palobreasupply.com | HND | 220 | 10.40.30.21/24 | 10.40.30.1 | 4 | 8 | 40 | 20 | 40 | RHEL 9.6 | Base image due 7/22 | Member created, disabled |
| pb-web22 | pb-web22.palobreasupply.com | HND | 220 | 10.40.30.22/24 | 10.40.30.1 | 4 | 8 | 40 | 20 | 40 | RHEL 9.6 | Base image due 7/22 | Member created, disabled |

**Sheet: Sites and links**

| Item | PHX (Phoenix data center) | HND (Henderson, NV colo) |
|---|---|---|
| DNS resolvers | 10.20.10.53, 10.20.10.54 | 10.40.10.53, 10.40.10.54 |
| NTP | 10.20.10.11, 10.20.10.12 | 10.40.10.11, 10.40.10.12 |
| OS time zone (base image) | America/Phoenix | America/Los\_Angeles |
| Web VLAN | 120   10.20.30.0/24 | 220   10.40.30.0/24 |
| F5 SNAT addresses seen by web nodes | 10.20.5.0/24 | 10.20.6.0/24 |
| Host interface name | ens192 | ens192 |
| Link to other site | 2 x 1 Gb, primary/backup. Round trip 8 ms | same |
| Inter-site firewall | Palo Alto pair pb-fw01/02. All traffic between 10.20.0.0/16 and 10.40.0.0/16 goes through it. Default deny. TCP sessions with no traffic for 900 s are discarded, no reset sent | same pair |
| Inside one VLAN | No firewall between hosts (host firewalld only) | same |

**Sheet: Inter-site rules**

| Rule | Source | Destination | Port | Purpose | Status | Date | Ticket |
|---|---|---|---|---|---|---|---|
| FW-1187 | 10.40.30.21, 10.40.30.22 | pb-db05 10.20.40.5 | 5432/tcp | TradeCounter database | In place | 2026-06-22 | WEB-2291 |
| FW-1188 | 10.40.30.21, 10.40.30.22 | pb-nas02 10.20.40.22 | 2049/tcp | Shared documents | In place | 2026-06-22 | WEB-2291 |
| FW-1189 | 10.40.30.21, 10.40.30.22 | pb-repo01 10.20.20.15 | 443/tcp | Software and RPM repository | In place | 2026-06-22 | WEB-2291 |
| FW-1190 | 10.20.6.0/24 | 10.40.30.21, 10.40.30.22 | 443/tcp | F5 to web nodes, traffic and monitor | In place | 2026-06-22 | WEB-2291 |
| FW-1191 | 10.40.30.0/24 | smtp-relay 10.20.10.25 | 25/tcp | Mail | In place | 2026-06-22 | WEB-2291 |
| FW-1042 | 10.20.10.60 (pb-mon01) | 10.40.0.0/16 | 10050/tcp | Monitoring agent | In place | 2025-02-11 | NET-1870 |
| FW-0988 | 10.20.12.0/24 (admin jump hosts) | 10.40.0.0/16 | 22/tcp | Administration | In place | 2024-09-03 | NET-1544 |
| FW-0991 | 10.40.0.0/16 | 10.20.10.31, 10.20.10.32 | 389, 636, 88/tcp | Directory logins (sssd) | In place | 2024-09-03 | NET-1544 |

**Sheet: F5**

| Item | Value |
|---|---|
| Virtual server | vs\_tradecounter\_443   203.0.113.40:443   tradecounter.palobreasupply.com |
| HTTP redirect | vs\_tradecounter\_80 sends 301 to https |
| Pool | pool\_tradecounter\_443, all nodes both sites, ratio 1 each, least connections |
| Monitor | mon\_tc\_healthz   HTTPS GET /healthz   receive string ok   interval 10, timeout 31 |
| Persistence | JSESSIONID route suffix. Suffix must be web + node digits: web11, web12, web13, web14, web21, web22 |
| TLS | Client side: tradecounter certificate. Server side: re-encrypt to node, certificate not verified |
| X-Forwarded-For | Inserted by HTTP profile |
| Who can do what | Network Services creates members. Operations can enable, disable and force offline (operator role) |

## WEB-2291\_ticket\_export.pdf

[Open the file](inputs/WEB-2291_ticket_export.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
WEB-2291 export
Page 1
WEB-2291 Replace TradeCounter web nodes, RHEL 8 to
RHEL 9
Status
In progress
Reporter
Mary Garcia
Priority
High
Assignee
Arjun Kealoha (inactive user)
Created
2026-04-06 09:12
Updated
2026-07-08 16:40
Labels
tradecounter, web-node
Exported
2026-07-09 07:05 by mgarcia
Description
pb-web11 and pb-web12 are on RHEL 8 and below standard. Build four replacements on RHEL 9 with the same
BranchLink release: pb-web13 first as the pattern, then pb-web14 in Phoenix and pb-web21 and pb-web22 in
Henderson. Old pair retires September 30 once all four have run through peak season.
Comments
Samir Bowman - 2026-04-08 10:31
Addresses reserved, VMs on order. Node plan spreadsheet started, I will keep it current.
Ann Walker - 2026-04-14 15:02
Pool changes are normal changes, one per node. Please do not bundle them. Peak season windows apply from June
1.
Arjun Kealoha - 2026-05-12 14:15
Vendor package unpacked on web13 and started against the test database, pb-dbt02. Works. Java 21 does not, it
has to be 17. Will wipe it and do the real install next week.
Arjun Kealoha - 2026-05-20 10:06
OS part of web13 done. NAS goes by numeric id, our documents belong to 5210:5210, so the branchlink account has
to have that number on every node.
Susan Rose - 2026-06-03 08:10
TLS files are in Vault under web/tradecounter/tls. Same certificate on F5 and nodes. It runs out October 10, so the
September renewal falls in your new runbook, yearly as in STD-014. I place the order with Kestrel when you send me
the CSR. Allow three business days.
Samir Bowman - 2026-06-10 09:44
F5 details are on the F5 tab. Cookie suffix has to match what I have there or stickiness breaks. Monitor is GET
/healthz, same as 11 and 12.
Luis Stone - 2026-06-11 10:36
Who started something at 10:28? The tradecounter role hit its limit of 240 and web11 and web12 were throwing
checkout errors for about three minutes.
Arjun Kealoha - 2026-06-11 10:58
Me, sorry. First real start of web13 with poolSize 120. Stopped it, brought it down to 80, threads and heap to match.
Running clean now. It was not even in the pool yet.

--- page 2 of 2 ---
WEB-2291 export
Page 2
Luis Stone - 2026-06-11 11:20
Seeing 224 for the role now with everything up. That includes 8 from the price loader on pb-batch01, which logs in as
the same role and stays connected around the clock.
I am not raising 240. The memory on pb-db05 is spoken for until we move to the new host on the October 17
weekend. Ask me after that.
Frances Choi (Merrow Systems support) - 2026-06-15 14:22
Case 55190: 8.4.2-HF2 has been withdrawn, it throws NoSuchMethodError at the first catalog search. Please roll it
back and use 8.4.2-HF3, released today. HF3 changes the index format, so rebuild the index after applying it. HF3
works in a cluster with 8.4.2 nodes that have no hotfix as long as each has its own index. The same BranchLink
version with or without HF3 is a supported mix through December.
Arjun Kealoha - 2026-06-15 16:34
HF3 on web13. 11 and 12 have no hotfix and can stay that way until they retire. New nodes get HF3.
Samir Bowman - 2026-06-16 19:55
web13 enabled in the pool 19:50. It was red at first, Arjun opened 443 on the host and it went green.
Samir Bowman - 2026-06-22 13:17
Rules for the two Henderson nodes are in, list is in the spreadsheet. web14, web21 and web22 are in the pool as
disabled members. Operations can enable them.
Ann Walker - 2026-06-24 11:40
web13 is skipped in this month's patch group at Arjun's request and goes with the July one. CHG numbers for the
three pool changes are in the calendar.
Arjun Kealoha - 2026-06-25 14:49
Handover, tomorrow is my last day. web13 is the pattern and it is right. For the next three copy nginx, the unit file,
setenv, server.xml and the properties from it and change the host name and address. The 7800 rule in firewalld is the
same on 11, 12 and 13. web11 runs the scheduled jobs. Secrets are in Vault.
Samir Bowman - 2026-07-07 10:05
Numbers for capacity, since Mary asked. Busiest so far this summer was this morning at 06:50: 286 requests in
progress across the three nodes, split about evenly. Last July's highest was 271.
Luis Stone - 2026-07-08 09:20
Still 224 of 240, for the record.
Mary Garcia - 2026-07-08 16:40
State capture and shell history pulled from web13, config from 11 and 12. Runbook number is RB-WEB-031. Layla
Stevens builds 14, 21 and 22.
```

## WEB-STD-014\_Linux\_Web\_Node\_Standard\_rev6.docx

[Open the file](inputs/WEB-STD-014_Linux_Web_Node_Standard_rev6.docx) · Word document, 39 KB

| **Revision** | **Date**   | **Author** | **Change**                                    |
|--------------|------------|------------|-----------------------------------------------|
| 4            | 2023-08-14 | M. Garcia  | RHEL 9 allowed                                |
| 5            | 2024-06-03 | M. Garcia  | Vault replaces the password spreadsheet       |
| 6            | 2025-01-20 | A. Kealoha | Section 8 rewritten. Section 5 patch playbook |

#### 1 Scope

Every Linux server that answers web traffic for customers, branches or suppliers. Applies to new builds from the revision date. Older nodes are brought up to standard when they are replaced.

#### 2 Base image

Network Services delivers each server with:

- RHEL 9.6 minimal, registered, release pinned to 9.6 (extended update support). Packages come from pb-repo01.

- Host name, address, DNS, NTP and OS time zone set for its site. Servers keep the local time zone of the site they stand in.

- Separate /opt and /var volumes, 4 GB swap.

- Directory login for administrators (sssd), sudo for Operations and Web Platform, monitoring agent on 10050/tcp.

- firewalld running, zone public on the one interface, ssh and 10050/tcp open, all else closed.

Monitoring raises no alerts for a new server until Operations takes it out of maintenance in Zabbix.

#### 3 Accounts and files

- Applications run under their own account with no login shell. The numeric id comes from the file server team if the application uses shared storage.

- Software goes in /opt, served files in /srv, data in /var/lib, logs in /var/log.

- Installers come from https://pb-repo01.palobreasupply.com/software/. Compare the SHA-256 sum before use.

#### 4 SELinux and host firewall

- SELinux stays enforcing. Permissive mode may be used for minutes while a fault is traced, never left on.

- Open only the ports the service needs, and only to the addresses that need them.

#### 5 Packages and patching

- Java and web server packages are held with dnf versionlock at the tested version. Everything else is patched monthly.

- The patch playbook runs on the group's Sunday: dnf update, then restorecon -RF on /etc, /opt and /srv (local file systems only), then reboot. It takes the node out of the F5 pool first and puts it back when the F5 monitor is green.

- No one watches the playbook. Failures go to the on-call phone.

#### 6 Certificates

- Public certificates come from Kestrel Trust Services through Information Security.

- Public certificates are bought for one year. The service owner renews each September or in the eleventh month, whichever is sooner, and puts the date in the calendar.

- Certificate files go in /etc/pki/tls/certs, keys in /etc/pki/tls/private, readable by root only.

#### 7 Secrets

Passwords, keys and shared secrets are kept in Vault and nowhere else. They are never written in tickets, e-mail, scripts or documents. Documents give the Vault path.

| **Path**                 | **Contents**                                         |
|--------------------------|------------------------------------------------------|
| web/tradecounter/db      | tradecounter database role password                  |
| web/tradecounter/session | BranchLink shared session secret, current value      |
| web/tradecounter/tls     | tradecounter.crt, intermediate.crt, tradecounter.key |

Operations shift staff can read web/\* from the jump hosts at https://vault.palobreasupply.com.

#### 8 Runbooks

A web platform runbook is written for an Operations Technician II on a night shift: at home with a shell, sudo, vi, systemctl and the F5 screens, has not worked on this application, and works alone.

- Word document, number from the RB-WEB register, with revision, owner and next review date.

- It has to work for building a new node, for rebuilding a lost one and for routine upkeep.

- Copies of configuration files go in an appendix in full. Values that change from server to server are listed in one table.

- A technician must be able to stop at any step and hand over to the next shift.

#### 9 Changes

- Building a server that is not yet in service needs no change record. Anything that restarts, reloads or reconfigures a production service does.

- Normal changes to customer-facing systems are done Tuesday or Thursday, 20:00 to 23:00, from June 1 to August 31.

- A normal change request reaches Change Management at least five business days before its window. Emergency changes need a director.

## change\_calendar\_Q3\_2026.csv

[Open the file](inputs/change_calendar_Q3_2026.csv) · CSV table, 2 KB

| change\_id | title | systems | start | end | type | status | owner | notes |
|---|---|---|---|---|---|---|---|---|
| CHG-4389 | June patch group B | pb-web13; pb-cms02; pb-cms03 | 2026-06-28 02:00 | 2026-06-28 04:00 | Standard | Closed | Operations | pb-web13 left out at A. Kealoha request, only just in service. Goes with July |
| CHG-4388 | June patch group C | pb-web11; pb-web12; pb-batch01 | 2026-07-05 02:00 | 2026-07-05 04:00 | Standard | Closed | Operations | One at a time |
| CHG-4396 | Monthly price file format change | pb-batch01 | 2026-07-07 20:00 | 2026-07-07 21:00 | Normal | Closed | L. Stone |   |
| CHG-4401 | July patch group A | pb-cms01; pb-mon01 | 2026-07-19 02:00 | 2026-07-19 04:00 | Standard | Approved | Operations |   |
| CHG-4402 | July patch group B | pb-web13; pb-cms02; pb-cms03 | 2026-07-26 02:00 | 2026-07-26 04:00 | Standard | Approved | Operations | Patch playbook, includes reboot |
| CHG-4403 | July patch group C | pb-web11; pb-web12; pb-batch01 | 2026-08-02 02:00 | 2026-08-02 04:00 | Standard | Approved | Operations | One at a time |
| CHG-4409 | Branch router replacement, Yuma | br-yum-rt1 | 2026-07-21 21:00 | 2026-07-21 23:00 | Normal | Approved | S. Bowman |   |
| CHG-4415 | ERP quarter-end close, no ERP or database changes | ERP; pb-db05 | 2026-07-01 00:00 | 2026-07-08 23:59 | Freeze | Closed | A. Walker |   |
| CHG-4418 | Henderson UPS maintenance | HND colo power feed B | 2026-07-30 22:00 | 2026-07-31 02:00 | Vendor | Scheduled | S. Bowman | Feed A stays up |
| CHG-4431 | TradeCounter: enable pb-web14 in pool | F5; pb-web14 | 2026-07-28 20:00 | 2026-07-28 23:00 | Normal | Approved | M. Garcia | WEB-2291 |
| CHG-4432 | TradeCounter: enable pb-web21 in pool | F5; pb-web21 | 2026-08-04 20:00 | 2026-08-04 23:00 | Normal | Approved | M. Garcia | WEB-2291 |
| CHG-4435 | F5 firmware 17.5 to 17.5.2 | F5 pair | 2026-08-06 20:00 | 2026-08-06 23:00 | Normal | Approved | S. Bowman | No pool changes this night |
| CHG-4433 | TradeCounter: enable pb-web22 in pool | F5; pb-web22 | 2026-08-11 20:00 | 2026-08-11 23:00 | Normal | Approved | M. Garcia | WEB-2291 |
| CHG-4441 | August patch group B | pb-web13; pb-web14; pb-cms02; pb-cms03 | 2026-08-23 02:00 | 2026-08-23 04:00 | Standard | Draft | Operations |   |
| CHG-4442 | August patch group C | pb-web11; pb-web12; pb-web21; pb-web22; pb-batch01 | 2026-08-30 02:00 | 2026-08-30 04:00 | Standard | Draft | Operations |   |
| CHG-4450 | Retire pb-web11 and pb-web12 | F5; pb-web11; pb-web12 | 2026-09-30 20:00 | 2026-09-30 23:00 | Normal | Draft | M. Garcia | WEB-2291 |
| CHG-4460 | pb-db05 move to PostgreSQL 17, new host | pb-db05; pb-db06 | 2026-10-17 20:00 | 2026-10-18 06:00 | Normal | Draft | L. Stone | More memory. Connection limits reviewed then |

## late\_afternoon\_orders.eml

[Open the file](inputs/late_afternoon_orders.eml) · email, 2 KB

```
From: Juan Thomas <juan.thomas@palobreasupply.com>
To: Mary Garcia <mary.garcia@palobreasupply.com>
Date: Tue, 07 Jul 2026 17:48:12 -0700
Subject: late afternoon orders going next day

Mary,

Need somebody to look at this when the new servers are done, it is making my counters look bad. Contractors put an order in on TradeCounter a little after 4, the truck has not even been loaded, and the confirmation says ships next business day. Counter tells them to put it in again and half the time the second one comes up same day. So now we have duplicates to clean up too.

I do not see it in the morning and I do not see it after 5 when it is supposed to roll. Nobody remembers it before the middle of June. Branch 017 and branch 042 kept a list for me:

  entered (Phoenix time)   order          ship date given
  Mon 6/22  4:12 pm        TC03-0012290   Tue 6/23
  Mon 6/22  4:20 pm        TC01-0688412   Mon 6/22   (same order keyed again)
  Wed 6/24  4:41 pm        TC03-0016903   Thu 6/25
  Wed 6/24  4:44 pm        TC02-0671155   Wed 6/24
  Mon 6/29  3:52 pm        TC03-0023871   Mon 6/29
  Mon 6/29  4:05 pm        TC03-0023990   Tue 6/30
  Thu 7/2   4:33 pm        TC01-0695027   Thu 7/2
  Thu 7/2   4:58 pm        TC03-0031416   Fri 7/3
  Mon 7/6   5:06 pm        TC02-0683340   Tue 7/7    (this one is right)

To be clear on the rule because I get asked: cut-off is 5:00 pm Phoenix time, every branch, all year. El Paso, Albuquerque and Las Vegas all go by Phoenix because the linehaul leaves from here.

It is 112 degrees and every one of these is somebody's compressor. Thanks.

Juan Thomas
Director, Branch Operations
Palo Brea Supply Company
```

## web11\_web12\_branchlink\_config.txt

[Open the file](inputs/web11_web12_branchlink_config.txt) · text, 5 KB

```
Config pulled from pb-web11 and pb-web12, 2026-07-08. Passwords already ENC. Full files, nothing trimmed except server.xml.

==== pb-web11:/opt/branchlink/conf/branchlink.properties ====
# node ids: 1 = pb-web11, 2 = pb-web12, 3 = pb-web13
# 4 = pb-web10 (retired 2024-11)
# BranchLink Commerce Server 8.4 - node configuration
# /opt/branchlink/conf/branchlink.properties

# --- cluster -------------------------------------------------
cluster.name=TRADECOUNTER-PROD
cluster.nodeId=1
cluster.bindAddress=10.20.30.11
cluster.port=7800
cluster.peers=10.20.30.11,10.20.30.12,10.20.30.13

# --- jobs ----------------------------------------------------
jobs.enabled=true

# --- database ------------------------------------------------
datasource.main.url=jdbc:postgresql://pb-db05.palobreasupply.com:5432/tradecounter
datasource.main.user=tradecounter
datasource.main.password=ENC(Hn3rT8xVq0cLw5ZyB2uKfg==)
datasource.main.poolSize=60
#datasource.main.waitSeconds=30
#datasource.main.maxLifetimeSeconds=1800
#datasource.main.keepaliveSeconds=0
#datasource.jobs.poolSize=10

# --- documents and search ------------------------------------
docs.root=/srv/tradecounter/docs
docs.sendfileHeader=X-Accel-Redirect
docs.sendfilePrefix=/docs/
search.index.path=/var/lib/branchlink/index

# --- web session ---------------------------------------------
session.sharedSecret=ENC(vB9sQe4RjY1mXo7WcT0kLhG6nPd3aUz8iFy2KtM5Jr0=)
session.timeoutMinutes=45
web.externalUrl=https://tradecounter.palobreasupply.com

# --- orders --------------------------------------------------
order.cutoff=17:00
order.cutoff.days=MON-FRI
order.numberPrefix=TC
order.attachment.maxMb=20

# --- mail ----------------------------------------------------
mail.smtp.host=smtp-relay.palobreasupply.com
mail.smtp.port=25
mail.from=tradecounter@palobreasupply.com

# --- logging -------------------------------------------------
log.dir=/var/log/branchlink
log.level=INFO

==== pb-web11:/opt/branchlink/bin/setenv.sh ====
#!/bin/sh
# /opt/branchlink/bin/setenv.sh - read by startup.sh / shutdown.sh
CATALINA_OPTS="-Xms4448m -Xmx4448m -XX:+UseG1GC"
CATALINA_OPTS="$CATALINA_OPTS -XX:MaxMetaspaceSize=512m"
CATALINA_OPTS="$CATALINA_OPTS -Duser.timezone=America/Phoenix"
CATALINA_OPTS="$CATALINA_OPTS -Dfile.encoding=UTF-8 -Djava.net.preferIPv4Stack=true"
CATALINA_OPTS="$CATALINA_OPTS -XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=/var/log/branchlink"
export CATALINA_OPTS

==== pb-web11:/opt/branchlink/conf/server.xml (Connector and Engine only) ====
    <Connector address="127.0.0.1" port="8080" protocol="org.apache.coyote.http11.Http11NioProtocol"
               maxThreads="240" minSpareThreads="25" acceptCount="200"
    <Engine name="Catalina" defaultHost="localhost" jvmRoute="web11">

==== pb-web12:/opt/branchlink/conf/branchlink.properties ====
# BranchLink Commerce Server 8.4 - node configuration
# /opt/branchlink/conf/branchlink.properties

# --- cluster -------------------------------------------------
cluster.name=TRADECOUNTER-PROD
cluster.nodeId=2
cluster.bindAddress=10.20.30.12
cluster.port=7800
cluster.peers=10.20.30.11,10.20.30.12,10.20.30.13

# --- jobs ----------------------------------------------------
jobs.enabled=false

# --- database ------------------------------------------------
datasource.main.url=jdbc:postgresql://pb-db05.palobreasupply.com:5432/tradecounter
datasource.main.user=tradecounter
datasource.main.password=ENC(aM6yPj1Dk9RoSb4EtVw7Xg==)
datasource.main.poolSize=60
#datasource.main.waitSeconds=30
#datasource.main.maxLifetimeSeconds=1800
#datasource.main.keepaliveSeconds=0
#datasource.jobs.poolSize=10

# --- documents and search ------------------------------------
docs.root=/srv/tradecounter/docs
docs.sendfileHeader=X-Accel-Redirect
docs.sendfilePrefix=/docs/
search.index.path=/var/lib/branchlink/index

# --- web session ---------------------------------------------
session.sharedSecret=ENC(c8LxN2qHzO5fTgW1bUe7JmKs0RyA4dVi9XpQ3oGtSn4=)
session.timeoutMinutes=45
web.externalUrl=https://tradecounter.palobreasupply.com

# --- orders --------------------------------------------------
order.cutoff=17:00
order.cutoff.days=MON-FRI
order.numberPrefix=TC
order.attachment.maxMb=20

# --- mail ----------------------------------------------------
mail.smtp.host=smtp-relay.palobreasupply.com
mail.smtp.port=25
mail.from=tradecounter@palobreasupply.com

# --- logging -------------------------------------------------
log.dir=/var/log/branchlink
log.level=INFO

==== pb-web12:/opt/branchlink/bin/setenv.sh ====
#!/bin/sh
# /opt/branchlink/bin/setenv.sh - read by startup.sh / shutdown.sh
CATALINA_OPTS="-Xms4448m -Xmx4448m -XX:+UseG1GC"
CATALINA_OPTS="$CATALINA_OPTS -XX:MaxMetaspaceSize=512m"
CATALINA_OPTS="$CATALINA_OPTS -Duser.timezone=America/Phoenix"
CATALINA_OPTS="$CATALINA_OPTS -Dfile.encoding=UTF-8 -Djava.net.preferIPv4Stack=true"
CATALINA_OPTS="$CATALINA_OPTS -XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=/var/log/branchlink"
export CATALINA_OPTS

==== pb-web12:/opt/branchlink/conf/server.xml (Connector and Engine only) ====
    <Connector address="127.0.0.1" port="8080" protocol="org.apache.coyote.http11.Http11NioProtocol"
               maxThreads="240" minSpareThreads="25" acceptCount="200"
    <Engine name="Catalina" defaultHost="localhost" jvmRoute="web12">
```

## web13\_shell\_history.txt

[Open the file](inputs/web13_shell_history.txt) · text, 18 KB

```
Shell history recovered from pb-web13.palobreasupply.com
Pulled 2026-07-08 08:31 MST   HISTTIMEFORMAT='%F %T  '
Earlier entries are from the base image and other work and were trimmed.

===== /home/akealoha/.bash_history =====
  412  2026-05-12 13:08:11  hostnamectl
  413  2026-05-12 13:08:35  cat /etc/redhat-release
  414  2026-05-12 13:08:48  df -h
  415  2026-05-12 13:09:17  free -m
  416  2026-05-12 13:10:02  lsblk
  417  2026-05-12 13:10:09  sudo dnf repolist
  418  2026-05-12 13:10:17  cd /tmp
  419  2026-05-12 13:10:55  curl -sSO https://pb-repo01.palobreasupply.com/software/branchlink/8.4.2/branchlink-8.4.2-linux-x64.tar.gz
  420  2026-05-12 13:11:05  ls -lh branchlink-8.4.2-linux-x64.tar.gz
  421  2026-05-12 13:11:32  sudo dnf install -y java-21-openjdk-headless
  422  2026-05-12 13:12:38  java -version
  423  2026-05-12 13:12:45  tar xzf branchlink-8.4.2-linux-x64.tar.gz -C ~
  424  2026-05-12 13:13:21  cd ~/branchlink-8.4.2
  425  2026-05-12 13:13:38  ls
  426  2026-05-12 13:13:44  ls conf bin
  427  2026-05-12 13:13:53  less README.txt
  428  2026-05-12 13:14:24  cp conf/branchlink.properties.sample conf/branchlink.properties
  429  2026-05-12 13:14:54  vi conf/branchlink.properties
  430  2026-05-12 13:18:05  bin/bl-admin.sh version
  431  2026-05-12 13:18:14  sudo dnf remove -y java-21-openjdk-headless
  432  2026-05-12 13:18:53  sudo dnf install -y java-17-openjdk-headless
  433  2026-05-12 13:19:49  bin/bl-admin.sh version
  434  2026-05-12 13:19:56  bin/bl-admin.sh init-key
  435  2026-05-12 13:20:36  bin/bl-admin.sh encrypt
  436  2026-05-12 13:20:47  vi conf/branchlink.properties
  437  2026-05-12 13:27:27  grep url conf/branchlink.properties
  438  2026-05-12 13:28:11  # trial against test db pb-dbt02 first
  439  2026-05-12 13:28:52  nc -zv pb-dbt02 5432
  440  2026-05-12 13:28:59  bin/bl-admin.sh schema --check
  441  2026-05-12 13:29:39  bin/bl-admin.sh schema --init
  442  2026-05-12 13:30:20  bin/bl-admin.sh schema --check
  443  2026-05-12 13:30:49  bin/bl-admin.sh index --rebuild
  444  2026-05-12 14:06:02  bin/startup.sh
  445  2026-05-12 14:06:08  tail -f logs/catalina.out
  446  2026-05-12 14:08:21  curl -s http://127.0.0.1:8080/bl/status
  447  2026-05-12 14:08:43  bin/shutdown.sh
  448  2026-05-13 08:40:52  cd ~/branchlink-8.4.2
  449  2026-05-13 08:41:05  bin/startup.sh
  450  2026-05-13 08:41:43  curl -s http://127.0.0.1:8080/bl/status | python3 -m json.tool
  451  2026-05-13 08:41:54  tail -200 logs/catalina.out
  452  2026-05-13 08:42:34  grep -i warn logs/catalina.out | tail
  453  2026-05-13 08:42:57  ss -ltnp | grep java
  454  2026-05-13 08:43:36  bin/shutdown.sh
  455  2026-05-13 08:44:23  ps -ef | grep java
  456  2026-05-13 08:44:38  # ok it runs. start again properly next week
  457  2026-05-13 08:44:48  cd ~
  458  2026-05-13 08:45:29  rm -rf branchlink-8.4.2
  459  2026-05-19 07:31:20  sudo subscription-manager release --show
  460  2026-05-19 07:32:04  sudo subscription-manager release --set=9.6
  461  2026-05-19 07:32:20  sudo dnf clean all
  462  2026-05-19 07:32:47  sudo dnf -y update
  463  2026-05-19 07:37:17  hostnamectl
  464  2026-05-19 07:37:56  sudo hostnamectl set-hostname pb-web13.palobreasupply.com
  465  2026-05-19 07:38:45  cat /etc/resolv.conf
  466  2026-05-19 07:38:53  timedatectl
  467  2026-05-19 07:39:33  sudo timedatectl set-timezone US/Mountain
  468  2026-05-19 07:39:40  date
  469  2026-05-19 07:40:23  sudo timedatectl set-timezone America/Phoenix
  470  2026-05-19 07:40:40  date
  471  2026-05-19 07:41:15  chronyc sources
  472  2026-05-19 07:42:02  getenforce
  473  2026-05-19 07:42:40  sudo firewall-cmd --get-active-zones
  474  2026-05-19 07:43:11  sudo firewall-cmd --list-all
  475  2026-05-19 07:44:04  sudo reboot
  476  2026-05-19 07:58:03  uname -r
  477  2026-05-19 07:58:36  uptime
  478  2026-05-19 07:59:17  sudo dnf install -y nginx
  479  2026-05-19 08:00:15  nginx -v
  480  2026-05-19 08:00:42  # 1.20 - security wants 1.24
  481  2026-05-19 08:01:05  sudo dnf remove -y nginx nginx-core nginx-filesystem
  482  2026-05-19 08:01:24  dnf module list nginx
  483  2026-05-19 08:02:18  sudo dnf module enable -y nginx:1.24
  484  2026-05-19 08:02:33  sudo dnf install -y nginx
  485  2026-05-19 08:03:46  nginx -v
  486  2026-05-19 08:04:39  sudo dnf install -y python3-dnf-plugin-versionlock
  487  2026-05-19 08:05:23  sudo dnf versionlock add 'nginx*'
  488  2026-05-19 08:05:32  sudo dnf versionlock list
  489  2026-05-19 08:06:12  rpm -qa | grep -i openjdk
  490  2026-05-19 08:06:35  sudo dnf versionlock add 'java-17-openjdk*'
  491  2026-05-19 08:07:12  sudo dnf install -y nfs-utils tar curl bind-utils nmap-ncat
  492  2026-05-19 08:08:12  sudo vi /etc/sysctl.d/90-branchlink.conf
  493  2026-05-19 08:13:26  sudo sysctl --system | tail -5
  494  2026-05-19 08:13:48  sysctl net.core.somaxconn vm.swappiness
  495  2026-05-20 09:12:44  sudo useradd -r -s /sbin/nologin -d /opt/branchlink branchlink
  496  2026-05-20 09:12:52  id branchlink
  497  2026-05-20 09:13:03  cp /tmp/branchlink-8.4.2-linux-x64.tar.gz ~
  498  2026-05-20 09:13:39  tar xzf branchlink-8.4.2-linux-x64.tar.gz
  499  2026-05-20 09:14:09  sudo mv branchlink-8.4.2 /opt/branchlink
  500  2026-05-20 09:14:23  sudo chown -R branchlink:branchlink /opt/branchlink
  501  2026-05-20 09:15:15  ls -l /opt/branchlink
  502  2026-05-20 09:15:40  sudo mkdir -p /var/lib/branchlink/index /var/log/branchlink
  503  2026-05-20 09:15:53  sudo chown -R branchlink:branchlink /var/lib/branchlink /var/log/branchlink
  504  2026-05-20 09:16:28  sudo -i
  505  2026-06-03 08:22:31  cd /etc/nginx
  506  2026-06-03 08:22:37  sudo cp nginx.conf nginx.conf.rpmorig
  507  2026-06-03 08:23:23  sudo vi nginx.conf
  508  2026-06-03 08:29:16  sudo vi conf.d/tradecounter.conf
  509  2026-06-03 08:33:36  sudo nginx -t
  510  2026-06-03 08:34:01  ls -l /etc/pki/tls/certs /etc/pki/tls/private
  511  2026-06-03 08:34:49  cd ~
  512  2026-06-03 08:35:15  mkdir certs; chmod 700 certs; cd certs
  513  2026-06-03 08:35:57  vi tradecounter.crt
  514  2026-06-03 08:42:28  vi intermediate.crt
  515  2026-06-03 08:48:16  vi tradecounter.key
  516  2026-06-03 08:50:11  openssl x509 -in tradecounter.crt -noout -subject -dates
  517  2026-06-03 08:50:32  cat intermediate.crt tradecounter.crt > tradecounter-fullchain.pem
  518  2026-06-03 08:51:06  sudo cp tradecounter-fullchain.pem /etc/pki/tls/certs/
  519  2026-06-03 08:51:54  sudo cp tradecounter.key /etc/pki/tls/private/
  520  2026-06-03 08:52:40  sudo nginx -t
  521  2026-06-03 08:52:48  # key values mismatch
  522  2026-06-03 08:52:55  openssl x509 -in tradecounter.crt -noout -modulus | openssl md5
  523  2026-06-03 08:53:45  openssl rsa -in tradecounter.key -noout -modulus | openssl md5
  524  2026-06-03 08:54:33  cat tradecounter.crt intermediate.crt > tradecounter-fullchain.pem
  525  2026-06-03 08:54:56  sudo cp tradecounter-fullchain.pem /etc/pki/tls/certs/
  526  2026-06-03 08:55:41  sudo chmod 600 /etc/pki/tls/private/tradecounter.key
  527  2026-06-03 08:56:21  sudo restorecon -v /etc/pki/tls/certs/tradecounter-fullchain.pem /etc/pki/tls/private/tradecounter.key
  528  2026-06-03 08:57:08  sudo nginx -t
  529  2026-06-03 08:57:40  sudo systemctl enable --now nginx
  530  2026-06-03 08:58:02  systemctl status nginx
  531  2026-06-03 08:58:51  curl -sk https://127.0.0.1/healthz
  532  2026-06-03 08:59:19  shred -u tradecounter.key
  533  2026-06-03 09:00:05  cd ~
  534  2026-06-03 09:00:31  curl -sSO https://pb-repo01.palobreasupply.com/software/tradecounter/static/tradecounter-static-2026.06.tar.gz
  535  2026-06-03 09:00:36  sudo tar xzf tradecounter-static-2026.06.tar.gz -C /srv/tradecounter/static
  536  2026-06-03 09:01:09  ls /srv/tradecounter/static
  537  2026-06-03 09:01:35  curl -skI https://127.0.0.1/static/css/tradecounter.css
  538  2026-06-03 09:01:49  sudo tail /var/log/nginx/tradecounter.error.log
  539  2026-06-03 09:02:32  ls -l /srv/tradecounter/static/css
  540  2026-06-03 09:02:43  ls -Z /srv/tradecounter/static
  541  2026-06-03 09:03:18  sudo chcon -R -t httpd_sys_content_t /srv/tradecounter/static
  542  2026-06-03 09:03:25  curl -skI https://127.0.0.1/static/css/tradecounter.css
  543  2026-06-03 09:03:42  getsebool -a | grep httpd | grep nfs
  544  2026-06-03 09:04:35  sudo setsebool -P httpd_use_nfs on
  545  2026-06-03 09:04:57  semanage boolean -l | grep httpd_use_nfs
  546  2026-06-03 09:05:09  sudo dnf install -y policycoreutils-python-utils
  547  2026-06-03 09:06:25  sudo semanage boolean -l | grep httpd_use_nfs
  548  2026-06-10 13:02:19  cd /opt/branchlink
  549  2026-06-10 13:02:48  sudo -u branchlink cp conf/branchlink.properties.sample conf/branchlink.properties
  550  2026-06-10 13:03:17  sudo -u branchlink bin/bl-admin.sh init-key
  551  2026-06-10 13:03:52  sudo ls -l conf/.blkey
  552  2026-06-10 13:04:01  sudo -u branchlink bin/bl-admin.sh encrypt 'S0noran-Quail_88'
  553  2026-06-10 13:04:15  sudo -u branchlink bin/bl-admin.sh encrypt
  554  2026-06-10 13:04:47  sudo vi conf/branchlink.properties
  555  2026-06-10 13:10:57  sudo vi bin/setenv.sh
  556  2026-06-10 13:13:28  sudo vi conf/server.xml
  557  2026-06-10 13:19:40  sudo chown branchlink:branchlink bin/setenv.sh conf/*
  558  2026-06-10 13:20:01  sudo chmod 640 conf/branchlink.properties conf/server.xml
  559  2026-06-10 13:20:50  sudo chmod 750 bin/setenv.sh
  560  2026-06-10 13:21:20  nc -zv pb-db05 5432
  561  2026-06-10 13:21:46  sudo -u branchlink bin/bl-admin.sh schema --check
  562  2026-06-10 13:22:33  nc -zv 10.20.30.11 7800
  563  2026-06-10 13:23:01  nc -zv 10.20.30.12 7800
  564  2026-06-10 13:23:19  sudo firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="10.20.30.0/24" port port="7800" protocol="tcp" accept'
  565  2026-06-10 13:23:32  sudo firewall-cmd --reload
  566  2026-06-10 13:23:41  sudo firewall-cmd --list-all
  567  2026-06-10 13:23:56  sudo bin/bl-admin.sh index --rebuild
  568  2026-06-10 13:59:18  sudo tail -5 /var/log/branchlink/index.log
  569  2026-06-11 09:47:05  sudo systemctl start branchlink
  570  2026-06-11 09:47:23  sudo tail -f /var/log/branchlink/catalina.out
  571  2026-06-11 09:50:31  # index dir owned by root. doh
  572  2026-06-11 09:51:12  sudo systemctl stop branchlink
  573  2026-06-11 09:51:27  sudo ls -l /var/lib/branchlink/index
  574  2026-06-11 09:51:47  sudo rm -rf /var/lib/branchlink/index/*
  575  2026-06-11 09:52:09  sudo chown -R branchlink:branchlink /var/lib/branchlink /var/log/branchlink /opt/branchlink
  576  2026-06-11 09:52:13  sudo -u branchlink /opt/branchlink/bin/bl-admin.sh index --rebuild
  577  2026-06-11 10:28:23  sudo systemctl start branchlink
  578  2026-06-11 10:29:01  sudo tail -100 /var/log/branchlink/catalina.out
  579  2026-06-11 10:29:28  sudo grep FATAL /var/log/branchlink/catalina.out | head
  580  2026-06-11 10:30:11  sudo grep -c "too many connections" /var/log/branchlink/catalina.out
  581  2026-06-11 10:30:51  sudo systemctl stop branchlink
  582  2026-06-11 10:31:15  sudo vi /opt/branchlink/conf/branchlink.properties
  583  2026-06-11 10:38:20  sudo grep poolSize /opt/branchlink/conf/branchlink.properties
  584  2026-06-11 10:38:56  sudo vi /opt/branchlink/conf/server.xml
  585  2026-06-11 10:46:14  sudo vi /opt/branchlink/bin/setenv.sh
  586  2026-06-11 10:48:28  sudo systemctl start branchlink
  587  2026-06-11 10:49:01  sudo tail -50 /var/log/branchlink/catalina.out
  588  2026-06-11 10:49:54  curl -s http://127.0.0.1:8080/bl/status
  589  2026-06-11 10:50:41  curl -sk --resolve tradecounter.palobreasupply.com:443:127.0.0.1 https://tradecounter.palobreasupply.com/bl/status
  590  2026-06-11 10:51:36  sudo tail -3 /var/log/nginx/tradecounter.error.log
  591  2026-06-11 10:52:15  sudo ausearch -m avc -ts recent | grep nginx | tail -2
  592  2026-06-11 10:52:44  sudo setsebool httpd_can_network_connect on
  593  2026-06-11 10:53:13  curl -sk --resolve tradecounter.palobreasupply.com:443:127.0.0.1 https://tradecounter.palobreasupply.com/bl/status
  594  2026-06-15 10:15:40  cd ~
  595  2026-06-15 10:16:09  curl -sSO https://pb-repo01.palobreasupply.com/software/branchlink/8.4.2/BL-8.4.2-HF2.zip
  596  2026-06-15 10:16:19  sudo systemctl stop branchlink
  597  2026-06-15 10:16:53  sudo cp BL-8.4.2-HF2.zip /var/lib/branchlink/ && sudo chown branchlink: /var/lib/branchlink/BL-8.4.2-HF2.zip
  598  2026-06-15 10:17:37  sudo -u branchlink /opt/branchlink/bin/bl-admin.sh patch apply /var/lib/branchlink/BL-8.4.2-HF2.zip
  599  2026-06-15 10:18:06  sudo -u branchlink /opt/branchlink/bin/bl-admin.sh patch list
  600  2026-06-15 10:18:13  sudo systemctl start branchlink
  601  2026-06-15 10:18:29  curl -s http://127.0.0.1:8080/bl/status
  602  2026-06-15 10:18:37  sudo tail -100 /var/log/branchlink/catalina.out
  603  2026-06-15 10:18:54  sudo grep -A5 NoSuchMethod /var/log/branchlink/catalina.out | head -20
  604  2026-06-15 15:51:02  # HF2 pulled by vendor, HF3 replaces it
  605  2026-06-15 15:51:16  curl -sSO https://pb-repo01.palobreasupply.com/software/branchlink/8.4.2/BL-8.4.2-HF3.zip
  606  2026-06-15 15:51:27  sha256sum BL-8.4.2-HF3.zip
  607  2026-06-15 15:51:52  sudo systemctl stop branchlink
  608  2026-06-15 15:52:34  sudo -u branchlink /opt/branchlink/bin/bl-admin.sh patch rollback HF2
  609  2026-06-15 15:52:41  sudo cp BL-8.4.2-HF3.zip /var/lib/branchlink/ && sudo chown branchlink: /var/lib/branchlink/BL-8.4.2-HF3.zip
  610  2026-06-15 15:52:51  sudo -u branchlink /opt/branchlink/bin/bl-admin.sh patch apply /var/lib/branchlink/BL-8.4.2-HF3.zip
  611  2026-06-15 15:52:55  sudo -u branchlink /opt/branchlink/bin/bl-admin.sh patch list
  612  2026-06-15 15:53:35  sudo -u branchlink /opt/branchlink/bin/bl-admin.sh index --rebuild
  613  2026-06-15 16:28:23  sudo systemctl start branchlink
  614  2026-06-15 16:28:50  curl -s http://127.0.0.1:8080/bl/status
  615  2026-06-15 16:29:33  sudo rm /var/lib/branchlink/BL-8.4.2-HF2.zip
  616  2026-06-15 16:29:38  sudo mkdir -p /root/install
  617  2026-06-15 16:29:46  sudo mv ~/BL-8.4.2-HF3.zip ~/branchlink-8.4.2-linux-x64.tar.gz ~/tradecounter-static-2026.06.tar.gz /root/install/
  618  2026-06-15 16:30:03  rm ~/BL-8.4.2-HF2.zip
  619  2026-06-15 16:30:46  sudo vi /etc/logrotate.d/branchlink
  620  2026-06-15 16:33:30  sudo logrotate -d /etc/logrotate.d/branchlink
  621  2026-06-16 19:44:18  curl -s http://127.0.0.1:8080/bl/status
  622  2026-06-16 19:44:38  curl -sk https://10.20.30.13/healthz
  623  2026-06-16 19:45:04  sudo firewall-cmd --list-all
  624  2026-06-16 19:45:46  # samir says monitor down from f5
  625  2026-06-16 19:46:13  sudo firewall-cmd --add-rich-rule='rule family="ipv4" source address="10.20.5.0/24" service name="https" accept'
  626  2026-06-16 19:46:47  sudo firewall-cmd --list-all
  627  2026-06-16 19:46:58  sudo tail -f /var/log/nginx/tradecounter.access.log
  628  2026-06-16 19:50:13  sudo tail -f /var/log/branchlink/catalina.out
  629  2026-06-16 19:53:48  ss -tn state established '( sport = :443 )' | wc -l
  630  2026-06-16 19:54:22  ss -tn state established '( dport = :5432 )' | wc -l
  631  2026-06-16 19:54:45  uptime
  632  2026-06-18 08:05:33  uptime
  633  2026-06-18 08:05:46  df -h
  634  2026-06-18 08:05:56  sudo tail -50 /var/log/nginx/tradecounter.error.log
  635  2026-06-18 08:06:47  sudo grep -c WARN /var/log/branchlink/catalina.out
  636  2026-06-18 08:07:12  curl -s http://127.0.0.1:8080/bl/status
  637  2026-06-18 08:08:03  sudo du -sh /var/log/branchlink /var/lib/branchlink
  638  2026-06-18 08:08:23  ls -l /var/log/branchlink | tail
  639  2026-06-25 14:20:09  curl -s http://127.0.0.1:8080/bl/status
  640  2026-06-25 14:20:57  sudo dnf check-update
  641  2026-06-25 14:21:11  sudo dnf versionlock list
  642  2026-06-25 14:21:48  free -m
  643  2026-06-25 14:21:53  top -b -n1 | head -20
  644  2026-06-25 14:22:10  sudo cat /opt/branchlink/conf/branchlink.properties | grep -v ENC
  645  2026-06-25 14:22:47  history | tail -50
  646  2026-06-25 14:23:14  exit

===== /root/.bash_history =====
   88  2026-05-20 09:21:07  mkdir -p /srv/tradecounter/docs /srv/tradecounter/static
   89  2026-05-20 09:21:55  showmount -e pb-nas02
   90  2026-05-20 09:22:33  mount -t nfs4 -o rw,hard,nfsvers=4.2 pb-nas02.palobreasupply.com:/export/tradecounter/docs /srv/tradecounter/docs
   91  2026-05-20 09:22:38  df -h /srv/tradecounter/docs
   92  2026-05-20 09:23:30  ls -ln /srv/tradecounter/docs | head
   93  2026-05-20 09:24:07  sudo -u branchlink touch /srv/tradecounter/docs/.web13test
   94  2026-05-20 09:24:30  id branchlink
   95  2026-05-20 09:25:15  # nas wants 5210
   96  2026-05-20 09:25:24  pkill -u branchlink
   97  2026-05-20 09:26:12  usermod -u 5210 branchlink
   98  2026-05-20 09:26:32  groupmod -g 5210 branchlink
   99  2026-05-20 09:27:09  id branchlink
  100  2026-05-20 09:27:36  chown -R branchlink:branchlink /opt/branchlink /var/lib/branchlink /var/log/branchlink
  101  2026-05-20 09:27:50  sudo -u branchlink touch /srv/tradecounter/docs/.web13test
  102  2026-05-20 09:28:16  ls -ln /srv/tradecounter/docs/.web13test
  103  2026-05-20 09:29:09  rm /srv/tradecounter/docs/.web13test
  104  2026-05-20 09:29:27  usermod -aG branchlink nginx
  105  2026-05-20 09:30:05  id nginx
  106  2026-05-20 09:30:43  vi /etc/systemd/system/branchlink.service
  107  2026-05-20 09:36:53  systemctl daemon-reload
  108  2026-05-20 09:37:18  systemctl start branchlink
  109  2026-05-20 09:38:02  systemctl status branchlink
  110  2026-05-20 09:38:20  journalctl -u branchlink -n 40 --no-pager
  111  2026-05-20 09:39:03  ls -l /opt/branchlink/bin/startup.sh
  112  2026-05-20 09:39:58  file /opt/branchlink/bin/startup.sh
  113  2026-05-20 09:40:52  vi /etc/systemd/system/branchlink.service
  114  2026-05-20 09:44:23  systemctl daemon-reload
  115  2026-05-20 09:45:18  systemctl start branchlink
  116  2026-05-20 09:45:37  systemctl status branchlink
  117  2026-05-20 09:46:06  setenforce 0
  118  2026-05-20 09:46:57  systemctl start branchlink
  119  2026-05-20 09:47:52  systemctl status branchlink
  120  2026-05-20 09:48:10  systemctl stop branchlink
  121  2026-05-20 09:48:26  ls -Z /opt/branchlink/bin/startup.sh
  122  2026-05-20 09:49:03  ausearch -m avc -ts recent | tail
  123  2026-05-20 09:49:38  restorecon -Rv /opt/branchlink | tail -3
  124  2026-05-20 09:50:04  ls -Z /opt/branchlink/bin/startup.sh
  125  2026-05-20 09:50:54  setenforce 1
  126  2026-05-20 09:50:59  systemctl start branchlink
  127  2026-05-20 09:51:04  systemctl status branchlink
  128  2026-05-20 09:51:58  journalctl -u branchlink -n 20 --no-pager
  129  2026-05-20 09:52:19  systemctl stop branchlink
  130  2026-05-20 09:52:53  exit
```

## web13\_state\_capture\_2026-07-08.txt

[Open the file](inputs/web13_state_capture_2026-07-08.txt) · text, 28 KB

```
pb-node-capture.sh v3.1   host: pb-web13.palobreasupply.com   run as: root   started: 2026-07-08 08:16:38 MST


######## 01 HOST ###########################################################

[root@pb-web13 ~]# hostnamectl
 Static hostname: pb-web13.palobreasupply.com
       Icon name: computer-vm
         Chassis: vm
      Machine ID: 5b0f3de19c6c4e0ab7728de1f3a94c17
         Boot ID: 0c7be2d45f814b7e9cf2a2d0f5e6b318
  Virtualization: vmware
Operating System: Red Hat Enterprise Linux 9.6 (Plow)
     CPE OS Name: cpe:/o:redhat:enterprise_linux:9::baseos
          Kernel: Linux 5.14.0-570.17.1.el9_6.x86_64
    Architecture: x86-64
 Hardware Vendor: VMware, Inc.
  Hardware Model: VMware7,1

[root@pb-web13 ~]# uptime
 08:16:39 up 50 days, 20 min,  1 user,  load average: 0.61, 0.74, 0.70

[root@pb-web13 ~]# timedatectl
               Local time: Wed 2026-07-08 08:16:39 MST
           Universal time: Wed 2026-07-08 15:16:39 UTC
                 RTC time: Wed 2026-07-08 15:16:39
                Time zone: America/Phoenix (MST, -0700)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: no

[root@pb-web13 ~]# nproc; free -m
8
               total        used        free      shared  buff/cache   available
Mem:           15731        7402        1216          41        7113        8012
Swap:           4095           0        4095

[root@pb-web13 ~]# df -hT -x tmpfs -x devtmpfs
Filesystem                                              Type  Size  Used Avail Use% Mounted on
/dev/mapper/rhel-root                                   xfs    40G  6.1G   34G  16% /
/dev/mapper/rhel-opt                                    xfs    20G  1.3G   19G   7% /opt
/dev/mapper/rhel-var                                    xfs    40G   11G   30G  27% /var
/dev/sda2                                               xfs   960M  402M  559M  42% /boot
pb-nas02.palobreasupply.com:/export/tradecounter/docs   nfs4  2.0T  1.3T  729G  65% /srv/tradecounter/docs

[root@pb-web13 ~]# cat /etc/fstab
#
# /etc/fstab
# Created by anaconda on Mon May 11 16:02:27 2026
#
/dev/mapper/rhel-root   /                       xfs     defaults        0 0
UUID=6f1c2b7a-41de-4c0c-93d4-0a3f5f2e8b71 /boot xfs     defaults        0 0
/dev/mapper/rhel-opt    /opt                    xfs     defaults        0 0
/dev/mapper/rhel-var    /var                    xfs     defaults        0 0
/dev/mapper/rhel-swap   none                    swap    defaults        0 0

[root@pb-web13 ~]# mount | grep nfs
pb-nas02.palobreasupply.com:/export/tradecounter/docs on /srv/tradecounter/docs type nfs4 (rw,relatime,vers=4.2,rsize=1048576,wsize=1048576,namlen=255,hard,proto=tcp,timeo=600,retrans=2,sec=sys,clientaddr=10.20.30.13,local_lock=none,addr=10.20.40.22)


######## 02 NETWORK ########################################################

[root@pb-web13 ~]# ip -br addr
lo               UNKNOWN        127.0.0.1/8 
ens192           UP             10.20.30.13/24 

[root@pb-web13 ~]# ip route
default via 10.20.30.1 dev ens192 proto static metric 100 
10.20.30.0/24 dev ens192 proto kernel scope link src 10.20.30.13 metric 100 

[root@pb-web13 ~]# cat /etc/resolv.conf
# Generated by NetworkManager
search palobreasupply.com
nameserver 10.20.10.53
nameserver 10.20.10.54

[root@pb-web13 ~]# chronyc -n sources
MS Name/IP address         Stratum Poll Reach LastRx Last sample
===============================================================================
^* 10.20.10.11                   2  10   377   412    +38us[  +51us] +/-   11ms
^+ 10.20.10.12                   2  10   377   180   -102us[ -102us] +/-   13ms

[root@pb-web13 ~]# ss -ltnp
State  Recv-Q Send-Q      Local Address:Port  Peer Address:PortProcess
LISTEN 0      128               0.0.0.0:22         0.0.0.0:*    users:(("sshd",pid=1041,fd=3))
LISTEN 0      511               0.0.0.0:443        0.0.0.0:*    users:(("nginx",pid=61879,fd=6),("nginx",pid=61878,fd=6),("nginx",pid=61877,fd=6),("nginx",pid=61876,fd=6),("nginx",pid=61875,fd=6),("nginx",pid=61874,fd=6),("nginx",pid=61873,fd=6),("nginx",pid=61872,fd=6),("nginx",pid=61871,fd=6))
LISTEN 0      200             127.0.0.1:8080       0.0.0.0:*    users:(("java",pid=98214,fd=47))
LISTEN 0      1               127.0.0.1:8005       0.0.0.0:*    users:(("java",pid=98214,fd=412))
LISTEN 0      50            10.20.30.13:7800       0.0.0.0:*    users:(("java",pid=98214,fd=205))
LISTEN 0      4096              0.0.0.0:10050      0.0.0.0:*    users:(("zabbix_agent2",pid=1077,fd=8))

[root@pb-web13 ~]# ss -tn state established '( dport = :5432 )' | tail -n +2 | wc -l
82

[root@pb-web13 ~]# firewall-cmd --state; firewall-cmd --get-default-zone
running
public

[root@pb-web13 ~]# firewall-cmd --zone=public --list-all
public (active)
  target: default
  icmp-block-inversion: no
  interfaces: ens192
  sources: 
  services: dhcpv6-client ssh
  ports: 10050/tcp
  protocols: 
  forward: yes
  masquerade: no
  forward-ports: 
  source-ports: 
  icmp-blocks: 
  rich rules: 
	rule family="ipv4" source address="10.20.30.0/24" port port="7800" protocol="tcp" accept
	rule family="ipv4" source address="10.20.5.0/24" service name="https" accept

[root@pb-web13 ~]# firewall-cmd --zone=public --list-all --permanent
public
  target: default
  icmp-block-inversion: no
  interfaces: 
  sources: 
  services: dhcpv6-client ssh
  ports: 10050/tcp
  protocols: 
  forward: yes
  masquerade: no
  forward-ports: 
  source-ports: 
  icmp-blocks: 
  rich rules: 
	rule family="ipv4" source address="10.20.30.0/24" port port="7800" protocol="tcp" accept


######## 03 PACKAGES #######################################################

[root@pb-web13 ~]# subscription-manager release --show
Release: 9.6

[root@pb-web13 ~]# dnf module list --enabled
Red Hat Enterprise Linux 9 for x86_64 - AppStream (RPMs)
Name          Stream          Profiles          Summary
nginx         1.24 [e]        common            nginx webserver

Hint: [d]efault, [e]nabled, [x]disabled, [i]nstalled

[root@pb-web13 ~]# dnf versionlock list
nginx-1:1.24.0-4.module+el9.6.0+22785+4f0bc9a1.*
nginx-core-1:1.24.0-4.module+el9.6.0+22785+4f0bc9a1.*
nginx-filesystem-1:1.24.0-4.module+el9.6.0+22785+4f0bc9a1.*
java-17-openjdk-headless-1:17.0.15.0.6-2.el9.*

[root@pb-web13 ~]# rpm -qa | sort | grep -v -e '^lib' -e '^python3-' -e '^perl'  # trimmed
acl-2.3.1-4.el9.x86_64
audit-3.1.5-4.el9.x86_64
authselect-1.2.6-3.el9.x86_64
basesystem-11-13.el9.noarch
bash-5.1.8-9.el9.x86_64
bind-utils-9.16.23-29.el9_6.x86_64
bzip2-libs-1.0.8-10.el9_5.x86_64
ca-certificates-2024.2.69_v8.0.303-91.4.el9_4.noarch
chrony-4.6.1-1.el9.x86_64
copy-jdk-configs-4.0-3.el9.noarch
coreutils-8.32-39.el9.x86_64
cronie-1.5.7-13.el9.x86_64
crypto-policies-20250128-1.git5269e22.el9.noarch
curl-7.76.1-31.el9.x86_64
dbus-broker-28-7.el9.x86_64
dnf-4.14.0-25.el9.noarch
e2fsprogs-1.46.5-7.el9.x86_64
file-5.39-16.el9.x86_64
firewalld-1.3.4-9.el9_5.noarch
glibc-2.34-168.el9_6.14.x86_64
gnupg2-2.3.3-4.el9.x86_64
gssproxy-0.8.4-7.el9.x86_64
gzip-1.12-1.el9.x86_64
iproute-6.11.0-1.el9.x86_64
java-17-openjdk-headless-17.0.15.0.6-2.el9.x86_64
javapackages-filesystem-6.4.0-1.el9.noarch
kernel-5.14.0-503.40.1.el9_5.x86_64
kernel-5.14.0-570.17.1.el9_6.x86_64
less-590-5.el9.x86_64
libnfsidmap-2.5.4-34.el9.x86_64
logrotate-3.18.0-9.el9.x86_64
lvm2-2.03.28-6.el9.x86_64
nfs-utils-2.5.4-34.el9.x86_64
nginx-1.24.0-4.module+el9.6.0+22785+4f0bc9a1.x86_64
nginx-core-1.24.0-4.module+el9.6.0+22785+4f0bc9a1.x86_64
nginx-filesystem-1.24.0-4.module+el9.6.0+22785+4f0bc9a1.noarch
nmap-ncat-7.92-3.el9.x86_64
open-vm-tools-12.5.0-1.el9.x86_64
openssh-server-8.7p1-45.el9.x86_64
openssl-3.2.2-6.el9_5.1.x86_64
policycoreutils-3.6-2.1.el9.x86_64
policycoreutils-python-utils-3.6-2.1.el9.noarch
python3-3.9.21-2.el9.x86_64
python3-dnf-plugin-versionlock-4.3.0-20.el9.noarch
rpcbind-1.2.6-7.el9.x86_64
rsync-3.2.5-3.el9.x86_64
rsyslog-8.2412.0-1.el9.x86_64
selinux-policy-38.1.53-5.el9_6.noarch
selinux-policy-targeted-38.1.53-5.el9_6.noarch
sssd-2.9.6-4.el9.x86_64
subscription-manager-1.29.45-1.el9.x86_64
sudo-1.9.5p2-10.el9.x86_64
systemd-252-51.el9.x86_64
tar-1.34-7.el9.x86_64
tuned-2.25.1-1.el9.noarch
tzdata-2025b-1.el9.noarch
tzdata-java-2025b-1.el9.noarch
unzip-6.0-58.el9_5.x86_64
vim-enhanced-8.2.2637-22.el9_6.x86_64
xfsprogs-6.4.0-5.el9.x86_64
zabbix-agent2-7.0.12-release1.el9.x86_64
zlib-1.2.11-40.el9.x86_64

[root@pb-web13 ~]# ls -l /root/install; sha256sum /root/install/*
total 418764
-rw-r--r--. 1 akealoha akealoha   4183306 Jun 15 15:51 BL-8.4.2-HF3.zip
-rw-r--r--. 1 akealoha akealoha 412905517 May 20 09:13 branchlink-8.4.2-linux-x64.tar.gz
-rw-r--r--. 1 akealoha akealoha  11722048 Jun  3 09:00 tradecounter-static-2026.06.tar.gz
41d7b2c95e0f6a83c7d1940be28f5376a90ec4d815bf72603ce84a19d057fb26  /root/install/BL-8.4.2-HF3.zip
9c1e5f0a7d3b42c86e14f9b07a52d8e3316fbc4907ae61d258730bc94fe1a6d7  /root/install/branchlink-8.4.2-linux-x64.tar.gz
e07a64b1d93c58f2460bd71e8c25a90f7b134ed690c8f25ab3719de4056c82ba  /root/install/tradecounter-static-2026.06.tar.gz


######## 04 ACCOUNTS AND FILES #############################################

[root@pb-web13 ~]# id branchlink; id nginx; getent passwd branchlink
uid=5210(branchlink) gid=5210(branchlink) groups=5210(branchlink)
uid=991(nginx) gid=991(nginx) groups=991(nginx),5210(branchlink)
branchlink:x:5210:5210::/opt/branchlink:/sbin/nologin

[root@pb-web13 ~]# ls -ldZ /opt/branchlink /opt/branchlink/* /opt/branchlink/conf/* /opt/branchlink/conf/.blkey /opt/branchlink/bin/*
drwxr-xr-x. 10 branchlink branchlink system_u:object_r:usr_t:s0   158 Jun 10 13:03 /opt/branchlink
-rw-r--r--.  1 branchlink branchlink system_u:object_r:usr_t:s0  3127 Feb 24 11:40 /opt/branchlink/README.txt
drwxr-xr-x.  2 branchlink branchlink system_u:object_r:bin_t:s0   140 Jun 11 10:48 /opt/branchlink/bin
drwxr-x---.  2 branchlink branchlink system_u:object_r:usr_t:s0   196 Jun 11 10:44 /opt/branchlink/conf
drwxr-xr-x.  3 branchlink branchlink system_u:object_r:usr_t:s0  8192 Feb 24 11:40 /opt/branchlink/lib
drwxr-xr-x.  4 branchlink branchlink system_u:object_r:usr_t:s0    52 Jun 15 15:52 /opt/branchlink/patches
drwxr-xr-x.  2 branchlink branchlink system_u:object_r:usr_t:s0     6 Feb 24 11:40 /opt/branchlink/temp
drwxr-xr-x.  4 branchlink branchlink system_u:object_r:usr_t:s0    36 Jun 11 09:48 /opt/branchlink/webapps
drwxr-xr-x.  3 branchlink branchlink system_u:object_r:usr_t:s0    22 Jun 11 09:48 /opt/branchlink/work
-r--------.  1 branchlink branchlink system_u:object_r:usr_t:s0    44 Jun 10 13:04 /opt/branchlink/conf/.blkey
-rw-r-----.  1 branchlink branchlink system_u:object_r:usr_t:s0  1659 Jun 11 10:38 /opt/branchlink/conf/branchlink.properties
-rw-r--r--.  1 branchlink branchlink system_u:object_r:usr_t:s0  5340 Feb 24 11:40 /opt/branchlink/conf/branchlink.properties.sample
-rw-r--r--.  1 branchlink branchlink system_u:object_r:usr_t:s0  1822 Feb 24 11:40 /opt/branchlink/conf/context.xml
-rw-r-----.  1 branchlink branchlink system_u:object_r:usr_t:s0  1435 Jun 11 10:46 /opt/branchlink/conf/server.xml
-rw-r--r--.  1 branchlink branchlink system_u:object_r:usr_t:s0 72113 Feb 24 11:40 /opt/branchlink/conf/web.xml
-rwxr-xr-x.  1 branchlink branchlink system_u:object_r:bin_t:s0  9874 Feb 24 11:40 /opt/branchlink/bin/bl-admin.sh
-rwxr-xr-x.  1 branchlink branchlink system_u:object_r:bin_t:s0 25317 Feb 24 11:40 /opt/branchlink/bin/catalina.sh
-rwxr-x---.  1 branchlink branchlink system_u:object_r:bin_t:s0   448 Jun 11 10:48 /opt/branchlink/bin/setenv.sh
-rwxr-xr-x.  1 branchlink branchlink system_u:object_r:bin_t:s0  1902 Feb 24 11:40 /opt/branchlink/bin/shutdown.sh
-rwxr-xr-x.  1 branchlink branchlink system_u:object_r:bin_t:s0  1904 Feb 24 11:40 /opt/branchlink/bin/startup.sh

[root@pb-web13 ~]# ls -ldZ /srv/tradecounter /srv/tradecounter/* /srv/tradecounter/static/* /var/lib/branchlink/* /var/log/branchlink
drwxr-xr-x.  4 root       root       unconfined_u:object_r:var_t:s0                  32 May 20 09:21 /srv/tradecounter
drwxrws---. 41 branchlink branchlink system_u:object_r:nfs_t:s0                    4096 Jul  8 00:04 /srv/tradecounter/docs
drwxr-xr-x.  6 root       root       unconfined_u:object_r:httpd_sys_content_t:s0    59 Jun  3 09:00 /srv/tradecounter/static
drwxr-xr-x.  2 root       root       unconfined_u:object_r:httpd_sys_content_t:s0   184 Jun  1 14:20 /srv/tradecounter/static/css
drwxr-xr-x.  2 root       root       unconfined_u:object_r:httpd_sys_content_t:s0    96 Jun  1 14:20 /srv/tradecounter/static/fonts
drwxr-xr-x. 14 root       root       unconfined_u:object_r:httpd_sys_content_t:s0  4096 Jun  1 14:20 /srv/tradecounter/static/img
drwxr-xr-x.  2 root       root       unconfined_u:object_r:httpd_sys_content_t:s0   227 Jun  1 14:20 /srv/tradecounter/static/js
drwxr-xr-x.  3 branchlink branchlink unconfined_u:object_r:var_lib_t:s0            4096 Jun 15 16:27 /var/lib/branchlink/index
drwxr-xr-x.  2 branchlink branchlink unconfined_u:object_r:var_log_t:s0            8192 Jul  8 00:00 /var/log/branchlink

[root@pb-web13 ~]# ls -lZ /etc/pki/tls/certs/tradecounter-fullchain.pem /etc/pki/tls/private/tradecounter.key
-rw-r--r--. 1 root root system_u:object_r:cert_t:s0 4006 Jun  3 08:54 /etc/pki/tls/certs/tradecounter-fullchain.pem
-rw-------. 1 root root system_u:object_r:cert_t:s0 1704 Jun  3 08:55 /etc/pki/tls/private/tradecounter.key

[root@pb-web13 ~]# openssl x509 -in /etc/pki/tls/certs/tradecounter-fullchain.pem -noout -subject -issuer -serial -dates -ext subjectAltName
subject=C = US, ST = Arizona, L = Phoenix, O = Palo Brea Supply Company, CN = tradecounter.palobreasupply.com
issuer=C = US, O = Kestrel Trust Services, CN = Kestrel Public OV TLS CA 3
serial=0B7E41C9D2586FA3301E94D7C60A5B12
notBefore=Sep  9 00:00:00 2025 GMT
notAfter=Oct 10 23:59:59 2026 GMT
X509v3 Subject Alternative Name: 
    DNS:tradecounter.palobreasupply.com


######## 05 SELINUX AND KERNEL #############################################

[root@pb-web13 ~]# sestatus
SELinux status:                 enabled
SELinuxfs mount:                /sys/fs/selinux
SELinux root directory:         /etc/selinux
Loaded policy name:             targeted
Current mode:                   enforcing
Mode from config file:          enforcing
Policy MLS status:              enabled
Policy deny_unknown status:     allowed
Memory protection checking:     actual (secure)
Max kernel policy version:      33

[root@pb-web13 ~]# semanage boolean -l | grep ^httpd_  # trimmed
SELinux boolean                State  Default Description

httpd_anon_write               (off , off)  Allow httpd to anon write
httpd_builtin_scripting        (on  ,  on)  Allow httpd to builtin scripting
httpd_can_connect_ldap         (off , off)  Allow httpd to can connect ldap
httpd_can_network_connect      (on  , off)  Allow httpd to can network connect
httpd_can_network_connect_db   (off , off)  Allow httpd to can network connect db
httpd_can_network_relay        (off , off)  Allow httpd to can network relay
httpd_can_sendmail             (off , off)  Allow httpd to can sendmail
httpd_enable_cgi               (on  ,  on)  Allow httpd to enable cgi
httpd_enable_homedirs          (off , off)  Allow httpd to enable homedirs
httpd_graceful_shutdown        (off , off)  Allow httpd to graceful shutdown
httpd_read_user_content        (off , off)  Allow httpd to read user content
httpd_sys_script_anon_write    (off , off)  Allow httpd to sys script anon write
httpd_tty_comm                 (off , off)  Allow httpd to tty comm
httpd_unified                  (off , off)  Allow httpd to unified
httpd_use_cifs                 (off , off)  Allow httpd to use cifs
httpd_use_nfs                  (on  ,  on)  Allow httpd to use nfs

[root@pb-web13 ~]# semanage fcontext -l -C


[root@pb-web13 ~]# sysctl net.core.somaxconn vm.swappiness net.ipv4.tcp_keepalive_time net.ipv4.ip_local_port_range
net.core.somaxconn = 8192
vm.swappiness = 10
net.ipv4.tcp_keepalive_time = 7200
net.ipv4.ip_local_port_range = 32768	60999

[root@pb-web13 ~]# cat /etc/sysctl.d/90-branchlink.conf
# BranchLink 8.4 install guide, section 2.4
net.core.somaxconn = 8192
vm.swappiness = 10


######## 06 SERVICES #######################################################

[root@pb-web13 ~]# systemctl list-unit-files --type=service --state=enabled,disabled | grep -v @
UNIT FILE                          STATE    PRESET
auditd.service                     enabled  enabled
branchlink.service                 disabled disabled
chronyd.service                    enabled  enabled
crond.service                      enabled  enabled
dbus-broker.service                enabled  enabled
firewalld.service                  enabled  enabled
NetworkManager-wait-online.service enabled  disabled
NetworkManager.service             enabled  enabled
nfs-server.service                 disabled disabled
nginx.service                      enabled  disabled
rpcbind.service                    disabled enabled
rsyslog.service                    enabled  enabled
sshd.service                       enabled  enabled
sssd.service                       enabled  enabled
tuned.service                      enabled  enabled
vmtoolsd.service                   enabled  enabled
zabbix-agent2.service              enabled  disabled

[root@pb-web13 ~]# systemctl status branchlink nginx --no-pager -n0
● branchlink.service - BranchLink Commerce Server
     Loaded: loaded (/etc/systemd/system/branchlink.service; disabled; preset: disabled)
     Active: active (running) since Mon 2026-06-15 16:28:24 MST; 3 weeks 1 day ago
   Main PID: 98214 (java)
      Tasks: 138 (limit: 100321)
     Memory: 5.9G
     CGroup: /system.slice/branchlink.service
             └─98214 /usr/lib/jvm/jre-17-openjdk/bin/java -Djava.util.logging.config.file=/opt/branchlink/conf/logging...

● nginx.service - The nginx HTTP and reverse proxy server
     Loaded: loaded (/usr/lib/systemd/system/nginx.service; enabled; preset: disabled)
     Active: active (running) since Wed 2026-06-03 08:57:41 MST; 1 month 4 days ago
   Main PID: 61871 (nginx)
      Tasks: 9 (limit: 100321)
     Memory: 28.4M

[root@pb-web13 ~]# systemctl cat branchlink
# /etc/systemd/system/branchlink.service
[Unit]
Description=BranchLink Commerce Server
After=network-online.target remote-fs.target
Wants=network-online.target

[Service]
Type=forking
User=branchlink
Group=branchlink
RuntimeDirectory=branchlink
Environment=JAVA_HOME=/usr/lib/jvm/jre-17-openjdk
Environment=CATALINA_HOME=/opt/branchlink
Environment=CATALINA_PID=/run/branchlink/branchlink.pid
PIDFile=/run/branchlink/branchlink.pid
ExecStart=/opt/branchlink/bin/startup.sh
ExecStop=/opt/branchlink/bin/shutdown.sh 30 -force
SuccessExitStatus=143
LimitNOFILE=16384
UMask=0027
TimeoutStartSec=180
Restart=on-failure
RestartSec=15

[Install]
WantedBy=multi-user.target

[root@pb-web13 ~]# sudo -u branchlink /opt/branchlink/bin/bl-admin.sh version; sudo -u branchlink /opt/branchlink/bin/bl-admin.sh patch list
BranchLink Commerce Server 8.4.2 (build 84217)  Java 17.0.15
HF3   applied      2026-06-15 15:52   BL-8.4.2-HF3.zip
HF2   rolled back  2026-06-15 15:52   BL-8.4.2-HF2.zip

[root@pb-web13 ~]# curl -s http://127.0.0.1:8080/bl/status | python3 -m json.tool
{
    "status": "UP",
    "node": 3,
    "version": "8.4.2-HF3",
    "db": {
        "status": "UP",
        "poolSize": 80,
        "active": 9
    },
    "docs": "UP",
    "cluster": {
        "name": "TRADECOUNTER-PROD",
        "members": 3
    },
    "index": "READY",
    "time": "2026-07-08T09:16:41-06:00"
}

[root@pb-web13 ~]# curl -sk https://127.0.0.1/healthz
ok


######## 07 NGINX ##########################################################

[root@pb-web13 ~]# nginx -v
nginx version: nginx/1.24.0

[root@pb-web13 ~]# nginx -t
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful

[root@pb-web13 ~]# cat /etc/nginx/nginx.conf
# /etc/nginx/nginx.conf
user nginx;
worker_processes auto;
worker_rlimit_nofile 16384;

… (the rest is in the original file)
```
