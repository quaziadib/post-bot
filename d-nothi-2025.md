# Page 34

# Appendix 1: Description of the Services

## Terms of Reference

### 1. Background

The Government of the People's Republic of Bangladesh had taken the initiative to ensure that Government services are made available to citizens electronically through the improvement of online infrastructure, and Internet connectivity, or by making the country digitally empowered in the field of technology.

E-Governance is the public sector's use of information and communication technologies with the aim of improving information and service delivery, encouraging citizen participation in the decision-making process and making government more accountable, transparent and effective at the forefront. Traditional filing system in Government of Bangladesh is, therefore, was started to transform into an electronic decision support system, ICT enabled filing, noting, work-flow and its associated solutions can supplement the initiative of smart government. To bring transparency, dynamism in the administrative process and also to improve the efficiency, Bangladesh government has already launched a digital file management system. Better mechanisms to manage continuous change and improvements are also a part of this initiative. In collaboration with Government offices, a2i had taken initiative to introduce a centralized file management system for Government offices named as Nothi. Currently 12000+ offices are covered by the Nothi System.

"Digital File management system is a nationwide GoB document filing, handling and management system. Currently this System is being used by 12000+ Government offices for 100000+ users from Ministry to Upazilla level offices across Bangladesh. There can have different improvement requests, change requests and information demand as post-implementation user requirements in addition to the regular maintenance of this product and improve the system's performance in terms of better concurrency, low bandwidth usage, offline capability and many more micro service, cloud native features, new development".

### 2. About the Organization

a2i, a multinational digital transformation organization founded in Bangladesh, accelerates the inclusive digitization of public services thereby widening access and decentralizes delivery. It evolved from the flagship Aspire to Innovate program of the government's Digital Bangladesh Vision 2021 initiative, supported by UNDP. Bangladesh's now aspires to become a prosperous, developed, poverty-free and equitable nation with its bold 'SMART Bangladesh Vision 2041' - an aspirational strategic plan to transform the economy to reach High-Income Country status by 2041 and achieve the 2030 Sustainable Development Goals along the way.

Soon to be formally established as Bangladesh's national innovation agency, a2i builds on the Government of Bangladesh's efforts to champion the cause of 'digital equity' and fosters an adaptive, national system for collective strategizing, planning, action and learning to catalyze truly unprecedented transformations in public service delivery. It also works as an innovation intermediary through a 'whole-of-government' approach and supports the government to be on the forefront of integrating new, mission-driven innovation policy and whole-of-society approaches to achieve the SDGs. Through UNDP's Accelerator Labs network, and by leveraging the South-South Network for Public Service Innovation, a2i is also working to support the digital progress of other

Page 1 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

![img-0.jpeg](img-0.jpeg)

![img-1.jpeg](img-1.jpeg)

---

# Page 35

least developed countries (LDCs) and many developing countries including Fiji, Jordan, the Maldives, the Philippines, and Yemen with funding, advice and technologies.

### 3. Review of the Existing System

Nothi started its journey in 2016. During Covid time when the lockdown happened, it was the major tool to complete office activities in government offices. Across 64 Districts and 495 Upazillas, 10K+ offices are currently using the Nothi system for their official activities. From 52 Ministries and their field offices, Nothi is a groundbreaking platform that consolidates 100K+ Nothi users.

The system also offers user-friendly Android and iOS apps, with over 20K app downloads.

The section provides brief description of existing system for better understanding:

![img-0.jpeg](img-0.jpeg)

Figure Name: Nothi Existing High-Level Architecture (need to change)

#### We can illustrate the Nothi platform from various perspectives:

- **Office User Perspective:**

- **Dashboard:** There is a dashboard for official users to monitor the activities of their Dak, nothi Status by hourly, daily, weekly, by-weekly and monthly data. They can also view their office wise performance or activity from the report panel.

- **Workflow management:** Nothi workflow management contains the flowing part:

Page 2 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

![img-1.jpeg](img-1.jpeg)

![img-2.jpeg](img-2.jpeg)

---

# Page 36

- Managing the Dak (Flow starts with Dak receiving and continue with Dak processing and ends with Dak disposing in different way)
- Managing the Nothi (Flow starts with Note/Onuchched receive or create and continue with Approval of Note and ends with Note disposing in various way)
- Managing the Potro (Flow starts with creation of Khoshra potro, and continue with potro review and approval and ends with Potrojari)
- Event triggering and notification (this part of the engine generates notification on various events (like dak receive, nothi receive, pending tasks, etc), dispatches notification to concerned users and logs the notification for future reference)
- Permission management, task management and other components are also part of the workflow management of Nothi available.
- There is an integration management as part of workflow to integrate the Nothi with other system
- The workflow also includes File Management and Digital Signatures
- Configuration: Office user can configure various parameters in different module to personalize his/her tasks, like,
- Setting the items for various Dak Box
- Setting the notification parameter
- Setting the folders in different modules
- Setting the decision text for different modules
- Setting the items for various Nothi Box


# - Office Admin User Perspective:

- Configuration: Admin user can carry out various configuration in the Nothi system for his office, like, configuring header for potrojari, configuring decision type, report setting etc.
- Office section and organogram: Can manage office section and organogram for his/her office
- Officer assign/release: Can assign/release officers for the office/section
- Nothi Permission: Can manage permission related tasks for nothi.
- Guard file setting: Can manage guard file related settings.
- Integration configuration: Can manage zero coding integration for some components with Nothi


## - Office/Section Head Perspective

- Dashboard: Office/Section head have summarized the dashboard for his office.
- Approval: Office/Section head can carry out final approval for any process in the system
- Permission: Office/Section head assign/revoke certain permission for certain user from Nothi
- Archiving: Office/Section head can give final approval for archiving
- There are few other processes also available only for Office/Section head.


## - System/Global Admin Perspective

---

# Page 37

There are certain users in the system those who can work with Nothi as a System level or Global Admin

- System level user can manage some configuration for all offices
- System level user can merge/split offices
- System level user can configure the system globally for Archiving related

## System Perspective:

- **Workflow engine:** The workflow engine of nothi that maintains the business process of the entire nothi system. The major activities are to monitor and manage the state of activities according to the defined process that includes the flow of information, sending "Dak" or note to authorized user, user access control, permission to access the information, create tasks, and events. It is also capable of sending a file to a user and is required to rollback the file based on the condition.
- **Queue Manager:** The Queue Manager is an important component of the Nothi system. It manages various tasks and facilitates seamless and smooth operations within the Nothi.
- **Offline:** System provides offline functionalities for various tasks.
- **Accessibility:** System provides the compliance for accessibility.
- **Smart Search:** System provides the free text and role-based searching.
- **Inter-office communication:** System provides office-to-office communication for Dak, Nothi, and Potros.
- **Integration:** Nothi has zero coding integration with other systems through its integration portal.
- **Logging:** System provides various logging features to analyze the user behavior and security later on.
- **Audit Trail:** System has audit trails functionalities.
- **OLAP/OLTP:** System provides OLAP for Reporting and Dashboard and provides OLTP for all real-time transactions.
- **Multi-Tenant:** System has multi-tenant models for both horizontal and vertical scaling.
- There are other components (e.g., PDF maker, Zipper, File Downloader, etc.) available in the system to make it's robust, secure, and highly scalable enterprise-grade system to cater to all government offices.

## Technology Platform of existing system

|  Platform | Web Application, Android App, iOS App  |
| --- | --- |
|  Back-end Language | Java, PHP 8, Python, Go, Swift  |
|  Front-end Language and Tools | HTML/CSS/Javascript, React, Vue.js, jQuery  |

Page 4 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

![img-0.jpeg](img-0.jpeg)

![img-1.jpeg](img-1.jpeg)

---

# Page 38

|  Framework | Laravel, Spring, Django, CakePHP  |
| --- | --- |
|  Programming Paradigm | MVC  |
|  Architecture | Micro-Service based (RestAPI with JWT)  |
|  Database/Storage | MySQL, Mongo, MariaBD  |
|  Logging | ELK  |
|  Queuing | RabbitMQ  |
|  Data Exchange | JSON based with JWT  |
|  Offline | Browser Based  |
|  Operating System | Linux  |

# 4.Objective of the assignment

The overall objectives of this assignment will be the following:

1. To achieve the vision of "ICT Masterplan 2041" by establishing paperless administration for smart public service delivery.
2. To focus on improving the overall user experience and smooth operation by making the system more intuitive, user-friendly, and accessible to all officers and technological proficiency levels.
3. To establish Governance and Policy Framework for Change Management, Operations Management, Configuration Standard Management, Process \& Procedures.
4. Enhancement and development of the components to ensure the system remains up-to-date according to the user requirements with the latest relevant technologies and smooth operation.
5. To ensure all non-functional requirements like PMC, ITSM, Security and audit, QA, Support and maintenance etc. according to established Governance and Policy Framework.
6. To adapt the emerging technologies like AI/ML to enhance the functionality and efficiency of the system.
7. To develop various components of the system as reusable building blocks for the future needs of smart office management.

## 5. Scope of the assignment

Page 5 of 48 Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

---

# Page 39

The firm will be required to complete the development and enhancement of D-Nothi as a platform and its components as an individual module to meet the vision of smart office by following the Agile methodology and perform the relevant activities accordingly within a proposed stipulated time.

The ultimate scope of this assignment is to design, develop, and implement D-Nothi as an integrated system. For detailed clarification and understanding the required high-level functional scope of major features are described in the "Functional Requirement" part below. The existing features of Dnothi system should be available and enhancement of the features are required to stable the services.

Covering all the possible scopes, the firm may propose their best architecture, operational methodology for this system in their technical proposal including the project management, change management, process and policy etc.

Along with this, there are a few offices are working with existing Enothi system. The consulting firm is responsible to migrate at least 300 Enothi offices to Dnothi system.

Apart from this, the system's scope is described hereunder from the high-level perspective into 2(two sections) 1. Functional Requirements and 2. Non-functional requirements.

# 5.1. Functional Requirement

### 5.1.1. Web Development

### 5.1.1.1. Dashboard

## 1. Existing features of Dashboard

$>$ Currently Dashboard is providing role-based data visualization
$>$ Section wise, officer wise, Office head wise different data visualizations are available.
$>$ Drill down functionalities is available for some data points.
$>$ Dashboard to reports is interlinked for detailed information.
$>$ Dashboard is showing near real-time data for each office.
$>$ Dashboard data sources are utilizing OLTP-OLAP approach.
$>$ Dashboard is using both RDMS and noSQL data source.

## 2. Enhancement of Dashboard

$>$ The graph, chart, tabular view of existing system should be improved for responsiveness.
$>$ Existing dashboard should be enhanced to comply with accessibility.
$>$ Existing dashboard should be enhanced for better navigation.

---

# Page 40

- UI/UX should be improved for seamless user experience along with other modules.
- Data visualization should incorporate a lazy loading approach.


# 3. New Development

## A. Dashboard for User:

- Should have the option to personalize with dashboard items.
- Dashboard view should be compatible to export data or view as pdf using browser print option.
- Dashboard should fetch data not from the live database.


## B. Dashboard for Administrator:

- The system admin will have a dashboard to view the system wide information like active user, total user by office layer, active or inactive offices. Count of note, nothi, "Dak", potrojari including the weekly/monthly/ yearly comparison.


## C. Dashboard for Office Head/Section Head:

- Provide all functionalities for Office Head/Section head/ similar to user.


### 5.1.1.2. Dak Module

## a. Existing features of Dak

- Users can upload manually received or received by Email Dak.
- Users can receive Dak from other offices.
- Users can share Dakbox with another user.
- Users can work with different dak related boxes like, inbox, outbox, archive box, nothijato box, nothite uposthapito box, etc.
- Users can categorize dak by creating a tag/folder.
- Users can prepare various Dak related reports.
- Users can create Dak Seal.
- Users can digitize scan copies of Dak by using integrated $3^{\text {rd }}$ party image to text.
- Users can share Dak attachment using WhatsApp and by email.
- Users can rollback "sent Dak" based on configurable rules.
- Receiving Dak creates Dak register automatically.
- System can receive from $3^{\text {rd }}$ party system.
- Dak module can be integrated with a 3rd party system to receive any memo, application as Dak.
- Users can do text-based search to retrieve a Dak. The text-based search globally role based from all sources of Dak. It also provides auto suggestion or spell correction based on the data sources.
- Users can sort the Dak.

Page 7 of 48
Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

---

# Page 41

$>$ Users can forward multiple Dak together.
$>$ Users can track by "Dak Gotobidhi"

# 4. Enhancement of Dak

$>$ Enhance the existing UI/UX of dak Module.
$>$ Enhance the Image to text or any other integration configurable. For example, the system should provide a configuration window to configure with a 3rd party system or tools by their choice. (Enhance the integration points of text to speech, spell checker and any others in a configurable way.
$>$ System should provide the functionality to download the Dak Attachment as a zip file.
$>$ Folder view should be more intuitive and drag-n-drop functionality should be provided.
$>$ Along with the above enhancement, the system should also enhance based on the identified observations and technologically feasible features complying with existing technology frameworks from the user from time to time.
$>$ Queuing of the Dak for various processes should provide visibility to users.
$>$ Dak tracking view should be enhanced to provide a graph-like view.
$>$ Enhance the existing code logic, queries and database table structure to avoid system slowness and to improve system performance.

## 5. New requirement of Dak:

$>$ Dak upload should provide a scanner to the Dak creation process.
$>$ System should receive Dak from email.
$>$ System should provide Dak print functionality to print along with selectable or all attachments (pdf and image)
$>$ Dak should be open in new tab within the same browser.

### 5.1.1.3. Nothi Module

## a. Existing Features of Nothi Module

## Nothi

$>$ User can create/edit/delete Nothi Types as per the Secretariat Guideline
$>$ User can create various types of Nothi
$>$ User can define Nothi flow by assigning desk/designations
$>$ User can manage permission for Nothi
$>$ User can manage Nothi sharing
$>$ User can work with various Nothi List from Nothi Inbox, Outbox, Other Office Nothi Inbox and Other Office Nothi Outbox
$>$ User can view permitted Nothi with various attributes and ordering

---

# Page 42

- User can navigate pending Nothi as per different designation
- User can revert back a Nothi from other user based on the rules
- User can use color code to mark the importance of Nothi
- User can manage archivable Nothi and initiate archiving process from Nothi Module


# Note

- User can do various work in a Note (create/edit/dispose etc)
- User can manage Note list in a various way
- User can use color code to mark the importance of Note
- User can manage permission for the Note
- User can manage the sharing of the Note
- User can view the permitted Note with various attributes and ordering
- User can view multiple note side by side either within same tab or in different tab or different window
- User can navigate Note reference and switch back-and-forth
- User can print the Note content as per permission
- User can download the Note content as per permission
- User can publish a letter from Note to Portal
- User can clone a letter from Note
- User can perform Endorsement in Letter


## Onuchched

- User can create/edit Onuchched
- User can use various types of reference with Onuchched
- User can attach various types of files with Onuchched
- User can create Dispose Onuchched as per Secreteriate Guideline
- User can print the Onuchched or list of Onuchched
- User can work with Pataka in a Onuchched
- User can download the Onuchched or list of Onuchched
- User can see the Onuchched with Draft Potro
- User can create a Draft Potro from Onuchched
- User can share a Onuchched for review with other permitted user


## Summary Nothi

- User can work with different types of Summary Nothi (e.g. Summary Nothi for Secretary/Minister or PM or President)
- Users can map the signatory of Summary Nothi as per office need based on Secretariate Guideline.

---

# Page 43

- User can use all other features available in Nothi/Note/Onuchched while working with Summary Nothi

### Searching

- User can search permitted Nothi using pre-defined parameters or using Smart Search
- User can search permitted Note using pre-defined parameters or using Smart Search
- User can search onuchched in permitted Notes using Smart Search
- User can perform the searching within the scope of search box availability (e.g., search box from Inbox will show the permitted result set only from Inbox)

### Settings

- User can set Nothi Type Code, Section Code, Length of code digits
- User can set various file parameters (e.g., allowable file size, file types etc.) to work with Onuchched
- User can set various view parameters to personalize the view
- User can set various list parameters to personalize the list
- User can set various Notification parameters related to Nothi, Note and Onuchched
- Follow up notification for Urgent, very urgent, important etc. word notification

### Reporting

- User can use various Nothi related reports e.g., Sent List by office/section, Received List by office/section etc.
- User can see the list of archivable Nothi by office/section/category
- User can download the reports in PDF/Excel Format
- User can do some customization for Report view like Pagination Setting, Ordering etc.

### 6. Enhancement of Nothi Module

#### Nothi

- Enhance the existing UI/UX of Nothi
- User should be able to delete a Nothi based on rules
- User should be able to trash a Nothi based on the rules
- User should be able to clone a Nothi Permission from Other Nothi
- System should be able to work with Permission related meta-data embedded with a Dak
- System should provide Book view type for various Nothi related Box
- System should provide Task creation function from Pending Nothi
- System should provide Reminder option for a Pending Nothi

Page 10 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

![img-0.jpeg](img-0.jpeg)

![img-1.jpeg](img-1.jpeg)

---

# Page 44

- Karjodibos, niyontrito, sakkhorkari should be assigned by office head, section head, section admin and office admin.
- Enhance the existing code logic, queries and database table structure to avoid system slowness and to improve system performance.
- Along with the above, continuous enhancement will be needed time-to-time with the identified observations and technologically feasible features complying with existing technology frameworks.


# Note

$>$ Enhance the existing UI/UX of Note
$>$ System should provide a Note Cloning feature
$>$ System should provide a list for Pending Notes
$>$ System should provide features to incorporate configurable color coding
$>$ System should provide Task creation function from Pending Note, Notice, Resolution and Others.
$>$ System should provide Reminder option for a Pending Note
$>$ System should provide Permission cloning feature for new Nothi.
$>$ System should provide function to Download the Note with attachment as PDF or HTML
$>$ System should provide function to Download a Nothi with attachment as PDF or HTML.
$>$ Along with the above, continuous enhancement will be needed time-to-time with the identified observations and technologically feasible features complying with existing technology frameworks.

## Onuchched

$>$ Enhance the existing UI/UX of Onuchched
$>$ System should provide template creation function for the Onuchched
$>$ System should provide a cloning function for the Onuchched
$>$ System should provide separate reference view for the Onuchched
$>$ System should provide Pataka management in a better way
$>$ Along with the above, continuous enhancement will be needed time-to-time with the identified observations and technologically feasible features complying with existing technology framework.

## Summary Nothi

$>$ Enhance the existing UI/UX of Summary Nothi
$>$ Along with the above, continuous enhancement will be needed time-to-time with the identified observations and technologically feasible features complying with existing technology framework.

---

# Page 45

# 7. New requirement of Nothi Module

## Nothi / Note / Onucheched

- Nothi opening and creation with proper approval from proper authority like Section head of office head.
- Summary table for Nothi list.
- Nothi index should be created according to nothi creation date and time. Index number should be permanent.

### 5.1.1.4. Potro Module

#### a. Existing Features of Potro Module

- User can create Khoshra Potro from different template either directly or from any Note
- User can do various tasks with the draft potro list
- User can manage and work with Potrojari group
- User can forward or approve the potro
- User can sign the potro using digital signature
- User can see the Potrojari status
- User can see retry with failed Potro

## 8. Enhancement of Potro Module

- Enhance the existing UI/UX of Potro Module
- Enhance the Templates for better print format
- Enhance the system to clone Potrojari Group
- Enhance the system to automatic update of employee information in any Potrojari Group
- Add visual indication for any mismatch Employee Profile added in Potrojari Group
- Enhance the system to categorically view the Khoshra Potro List
- Enhance the queuing for better dispatching of Potro
- Enhance the Notification to get summary of Pending Potro List by Email or in In-System Notification Box

## New requirement of Potro Module

- Add a feature to trash draft potro.
- Add a feature to add sign to every pages of potro.
- Add a feature to notify all related Note user after approval of a Potro of that Note
- Add a feature to insert page number on draft potro.

![img-0.jpeg](img-0.jpeg)

![img-1.jpeg](img-1.jpeg)

---

# Page 46

# 5.1.1.5. Archiving

## a. Existing features of Archiving System

$>$ User can see the Dashboard for Archiving Summary
$>$ User can work with Archivable Nothi List
$>$ User can work see the pending list
$>$ User can see the Archived list
$>$ User can download the Archivable Nothi
$>$ User can revert back Archived Nothi based on Rules

## 9. Enhancement of Archiving System

$>$ Enhance the Dashboard to make it Drill-Downable
$>$ Enhance Notification for Archiving
$>$ Add functionality for Searching
$>$ Add functionality for separate view of Archived Nothi
$>$ Add functionality for usage statistics of Archived Nothi

### 5.1.1.6. System Notification

## a. Existing functionalities of Notification

$>$ Push Notification for some events e.g. Dak/Nothi Receive, Password Change, etc.
$>$ Pre-defined text in notification

### 5.1.1.7. API gateway

API Gateway acts as a central gateway for availing access to all relevant service consumers. API Gateway provides a centralized platform which acts as a reverse proxy, receiving requests and routing API requests from clients and forwarding them to the appropriate backend services.

API Gateway acts as a central gateway for providing access to service consumers.
It functions as a reverse proxy, receiving requests from clients and routing them to the appropriate backend services.

The API Gateway provides a centralized platform for managing APIs and their access.
It ensures that service consumers can conveniently access the relevant APIs.

The API Gateway plays a crucial role in facilitating the interaction between clients and backend services.

---

# Page 47

# Expected output

Balances of incoming traffic to ensure high-quality service by distributing the load across backend services. Supports management of multiple API gateways.

Allows API consumers to request permission for specific services from administrators. Administrators can manage user access to the API gateway, including creating users, assigning roles, and setting permissions.

Provides a dashboard with charts, graphs, and visualizations to track metrics such as response times, error rates, and usage patterns. Supports consumer-wise reporting and data monitoring.

Generates reports and visualizations to analyze API traffic.
The API management platform supports the integration of external services and internal components, offering features for API lifecycle management, load balancing, user access management, and comprehensive metrics and reporting.

System should have proper capabilities to manage and scale API/ Services traffic and enforces rate limiting and dynamic throttling based on usage quotas and bandwidth quotas.

System should provide a pluggable analytics framework for API/ Services usage, like, requests, responses, faults, throttling, subscriptions etc.

System should track consumer analytics per API/Services, per API/ Services version, per tiers and per consumers
10. the consultant firm can deploy multiple API Gateway based on the service or traffic pattern.

### 5.1.1.8. Free Text Searching

## a. Existing features of Free Text Searching

$>$ User can Search various documents using free text
$>$ User can get spelling suggestions on the searched text
$>$ User can get related document suggestion

## 11. Enhancement of Free Text Searching

$>$ Enhance the Search result layout
$>$ Enhance the spelling correction and word database

### 5.1.1.9. Product Portal

An extensive interactive product portal should be available for peer industry/developer access

---

# Page 48

# a. Expected output:

- Introductory page including the graph or chart of total process nothi, daily login user count, total "Dak" received and process etc. the data can be provided from the nothi system.
- API documentation.
- Online product manual in html version.
- Release notes should be available.
- Any other document that should be available publicly.


### 5.1.1.10. Settings

- System should provide functionalities to label the different UI elements as per his/her office needs.
- System should provide different view for Global parameter and local parameter.
- System should provide over-riding function for parameter setting by Admin user. For example, Office Admin can override the setting for Section Admin and Super Admin can override the setting for Office Admin, etc.


### 5.1.1.11. Reporting

- Enhance the existing UI/UX of Reporting Module
- Provide reporting in a categorical way like Pre-Template Based, Column-Based setting.
- Provide queue-based export function for Reports.
- Prepare reports for the administrator to analysis the usage of Nothi and Dak by office, ministry wise.
- View the utilization and monthly/ yearly bills (integration may require with billing system)


### 5.1.1.12. Notification System

This will be an independent module to cater the service generated from other application. The consulting firm will provide details plan including the integration, security and service monitoring. Other than this, below will be the key features of the notification module.

---

# Page 49

# a. New Development:

- Should have capacity to notify the user by in-app, SMS, email, flush message, Telegram, WhatsApp, Slack etc
- Should have capacity to count the usage of notification.
- Should have the capacity to provide event wise notification.
- Should have the capacity to keep the history of the notification.

P

### 5.1.1.13. Office Migration:

The consulting will be responsible to migrate 300 Enothi offices to Dnothi system.

## 12. Expected output:

While deploying an existing office in D-Nothi some additional activities needed to be performed along with similar activities outlined above in new office deployment:
1.1 During deployment preparation following activities need to be ensured




**Footnotes:**

1 Collect office information from training server
2 Enlist the office in a batch
3 Share the batch list with A2I
1.2 During Deployment planning following activities need to be ensured
1 Validate the office name and other information
2 Validate organogram and users
3 Make batch for Deployment
4 Select destination clusters for deployment
5 Update CMDB for the office
1.3 During Deployment following activities needed to be performed
1 Take Backup of office database
2 Copy Office database backup to D-Nothi Environment
3 Restore office database environment D-Nothi Db-cluster
4 Check restored bd with source db for db integrity

---

# Page 50



# 5.1.1.14. Audit Trail

The Audit Trail system, which currently tracks service updates, publishing, unpublishing, and desk changes, will be enhanced with new features. The new version of the Audit Trail will record all activities of users associated with the platform, including changes made to service-related data. It will provide a comprehensive history tracking facility for both service recipients and service providers. Additionally, admin users will have the ability to create reports from this component, enabling them to gather valuable insights and analyze the recorded data.

Existing Development: The current Audit Trail system can keep a record of service updates, publishing, unpublishing, desk changes, etc.

New Development: New version of Audit trail will have the following features-

- It will keep a record of all the activities of all the users associated with this platform.
- If any data related to the services are changed must be recorded as whom, when, and what has been changed.
- Service recipient-wise full history tracking facility.
- Service provider-wise full history tracking facility.
- All changes will be available for reporting.


### 5.1.1.15. Security and Privacy policy

The system's authentication and permission system are robust to ensure the highest level of security. The following measures will be placed to prevent any kind of security breach:

**Footnotes:**

5 Execute Migration scripts one by one
6 Check migration script logs after each migration
7 Update office domain table and configuration
8 Confirm all rundown steps
1.4 During Post Deployment phase, following activities needed to be performed
1 Cross check Users count
2 Cross check Designation count
3 Cross check Nothi Count
4 Random Verification of Migrated data
5 Random rundown modules wise using support tool

---

# Page 51

- **Invalid Input:** In order to cover data integrity and user access, all incoming data will be validated, checked, and purified before acting on that.
- **URL restriction:** The system should have the feature to protect it from accessing the content by guessing and this will automatically be prohibited.
- **Protected Administration Panel:** The admin panel URLs of the portals will be different from the well-known portal URLs. The communication between the user's browser and the administration panel will be SSL encrypted to prevent data hijacking through network protocols.
- **Password Hashing:** All kinds of passwords in the system will be hashed using a one-way algorithm and random salts will be used to strengthen the hashing mechanism.
- **Session and Cookies:** User sessions and cookies will always be re-generated uniquely each time they log in.
- **Disclosure of Sensitive Information:** In case of any system failure or error condition, no sensitive information (ex: database credential, Database or table name, URL, directory) will be displayed on the site. All kinds of errors will be suppressed and logged and will be only accessible by the administrators with proper rights.
- **CSRF Prevention:** In order to prevent CSRF (Cross-Site Request Forgery) attack, automatic tokens will be generated for each form so that unauthorized submission of forms cannot take place.
- **SQL Injection:** Ensure prepared statements and proper escaping to prevent SQL and Code injections.
- **Cross Site Scripting Prevention:** The contents submitted by the end users (ex: comments) should always be filtered to remove all malicious scripts so that XSS (Cross-Site Scripting) cannot take place.

## 5.1.2. Mobile App Development (IOS and Android)

### a. Existing Features:

- Update and upgrade the app with the SDK upgradation.
- Enhance the Apps to incorporate the features mentioned DAK Module, Nothi, and Potrojari Module with identified observations and technologically feasible features complying with existing technology framework.
- Take necessary steps to publish the app in App store and Play store account provided by A2I.

### 13. Enhancement:

- Extensive enhancement of UI/UX for seamless journey throughout the application.
- Conventional error or alert message for failure of communicating with API gateway or Nothi system.

### 14. New Development:

- Mobile users can switch normal mode to dark mode and vice versa.

Page 18 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

![img-0.jpeg](img-0.jpeg)

![img-1.jpeg](img-1.jpeg)

---

# Page 52

- Creating "khasra Templates", which are available on the Nothi web version.
- Fingerprint setup to unlock instead of credential.
- In app notification.
- Push Notification.
- Customizable color theme.
- The supplier will maintain standard compliance while developing or enhancing the application.
- Mobile application should have basic or fundamental functionalities to use Nothi application.
- Along with the above, continuous development will be needed time-to-time with the identified observations and technologically feasible features complying with existing technology frameworks.

---

# Page 53

# 5.2. Non- Functional requirement

### 5.2.1. Project Management

## Scope of works

The project management plan serves as a comprehensive document outlining the execution, monitoring, control, and closure of a project. It brings together and incorporates all subsidiary management plans, baselines, and essential information required for effective project management. The project management team assure the system performance with optimized resource utilization also share performance index \& upgrade with discussing all stockholders. The specific requirements of the project dictate the inclusion of relevant components within the project management plan.

Initiation: Initiation will mark the initial phase of the project lifecycle. During this stage, the project's value and feasibility will be assessed. The identification of all project stakeholders will also take place in this phase.

Planning: After receiving approval, the project will require a robust plan to lead and ensure the team's adherence to schedule and budget. A meticulously crafted project plan will provide guidance on resource allocation, securing financing, and procuring necessary materials. It will provide clear direction to the team in terms of delivering high-quality outcomes, mitigating risks, fostering stakeholder acceptance, communicating benefits, and effectively managing suppliers. Additionally, the project plan will equip the team with the necessary preparation to tackle any obstacles that may arise throughout the project and facilitate their comprehension of the project's cost, scope, and timeframe.

Execution: The upcoming phase, often synonymous with project management, will be the Execution phase. Its primary objective is to construct deliverables that meet customer requirements. Team leaders will play a crucial role in accomplishing this by allocating resources and ensuring team members remain dedicated to their assigned tasks.

Monitoring and Control: Monitoring and Control will be integrated with Execution as they frequently take place concurrently. While teams carry out the project plan, they will continuously monitor their progress. This constant vigilance will facilitate the smooth progression of the project.

---

# Page 54

Closure: Project will be considered closed once the team delivers the completed project to A2I. This crucial phase in the project lifecycle enables the team to assess and document the project, subsequently transitioning to the next endeavor.

# 15. Expected output

- Project Plan.
- Resource Planning.
- Process, policy, guidelines (Following standards like CMMI, ISO), Reports, presentation preparation as and when required.
- Introduce and maintain Product life cycle Management.
- Preparing guideline for User, Management and Technical.
- Adjustment of planning for urgent delivery as per management decision.
- Collaboration between all stakeholders.
- Proactive approach for issue identification, arrange solution and escalation.
- Arrange team building activity.
- Capacity building planning.
- Stablish and follow the change management process.
- Any other project management tasks assigned by a2i related to Nothi.


### 5.2.2. Change Management

The Change Management process aims to effectively manage and implement changes, enhancements, and updates to the system while minimizing disruption and maximizing user acceptance. It involves identifying, planning, communicating, and controlling changes to ensure smooth transitions and successful adoption by government officials and users. The supplier will be responsible to follow and maintain the $7^{\prime} \mathrm{R}$ of change management process.
$7^{\prime} \mathrm{R}$ are:

- Who RAISED the change?
- What is the REASON for the change?
- What is the RETURN required from the change?
- What are the RISKS involved in the change?
- What RESOURCES are required to deliver the change?
- Who is RESPONSIBLE for the build, test and implementation of the change?)

The Change Management process shall include the following functionalities:

1. Change Request Management: Establish a systematic process (Following CMMI/ITIL/any standard) for submitting, evaluating, and approving change requests, considering their impact, priority, and alignment with Business as well as organizational objectives.

---

# Page 55

2. **Change Planning and Documentation:** Develop change plans that outline the objectives, scope, timelines, resource requirements, and risks associated with proposed changes. Document all changes and associated processes (Incident, release).

3. **Stakeholder Communication:** Establish effective communication channels and strategies to keep stakeholders informed about upcoming changes, their benefits, and potential impacts. Provide regular updates and address concerns or queries.

4. **Training and User Support:** Develop training materials, conduct training sessions, and provide user support to ensure users understand the changes, their implications, and how to utilize the updated Nothi effectively.

5. **Change Implementation and Testing:** Execute changes following a structured and controlled approach, including proper testing, validation, and quality assurance. Minimize disruptions and errors during implementation.

6. **Post-Implementation Evaluation:** Monitor the effectiveness and performance of implemented changes, gather feedback from stakeholders, and evaluate the impact of changes on the Nothi's efficiency and user satisfaction.

![img-0.jpeg](img-0.jpeg)

Existing change management Process

### Expected Deliverables

1. **Change Management Plan:**
Detailed documentation outlining the approach, objectives, scope, and timelines for managing changes within the Nothi System. Change request processes, evaluation criteria, and approval mechanisms are described.

2. **Change Request Forms and Templates:**
Development of standardized forms and templates for submitting, evaluating, and approving change requests. Documentation of change details, including impact assessment, risk analysis, and resource requirements.

3. **Communication and Stakeholder Engagement Strategies:**

Page 22 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

![img-1.jpeg](img-1.jpeg)

---

# Page 56

Documentation of communication plans and strategies to effectively engage and inform stakeholders about upcoming changes, benefits, and potential impacts, have to prepare the communication materials, such as emails, support Tool and presentations, to keep stakeholders informed.

### 4. Training Materials and User Support:

Training materials, user guides, and documentation explaining the changes, their implications, and how to effectively use the updated Nothi. Conducting training sessions and providing user support to ensure smooth user adoption of the changes.

### 5. Change Implementation and Testing Reports:

Documentation of the change implementation process, including testing activities, quality assurance measures, and implementation schedules. Reporting on the outcomes of the change implementation, highlighting any issues, resolutions, and lessons learned.

### 6. Post-Implementation Evaluation and Improvement Reports:

Evaluation reports assessing the effectiveness of implemented changes, gathering feedback from stakeholders, and identifying areas for further improvement. Recommendations for continuous improvement to enhance the efficiency and user satisfaction of the Nothi.

### 5.2.3. UI/UX

#### Scope of Work

The scope of work for UX in the Nothi system would involve some activities and considerations. The consultant firm can adhere to the latest suitable standards, procedures, methodology to design the UI/UX.

#### 1. User Research and Analysis:

To achieve a clear knowledge about the target audience, their mission and visions, user research will be conducted which may involve interviews, questionnaires, surveys, workshops with government officials who will use Nothi.

#### Expected Output

- Consulting firm will ensure user persona and their characteristics analysis.
- Consulting firm also ensures user feedback and data analysis.
- Consulting firm will provide User-centered design approach.
- Consulting firm considers demographics and accessibility requirements.

Page 23 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

![img-0.jpeg](img-0.jpeg)

![img-1.jpeg](img-1.jpeg)

---

# Page 57

# 16. Interactive Interaction:

To interact with the system, consulting firms will take some steps such as creating different users, representing different user groups and developing users' workflow considering goals and tasks. These stakeholders will guide further design decisions and ensure the quality.

To develop UI/UX design Consultant firm may use the Double Diamond Process as a design framework following the four phases like Discover, Define, Develop, Deliver.

Phase 1: Discover - Explore and understand user needs, goals, and requirements
Phase 2: Define - Refine problem statements and define project goals
Phase 3: Develop - Ideate, prototype, and iterate on design solutions
Phase 4: Deliver - Finalize UI/UX design and prepare for implementation. The process will go through the four phases in loop continuously

## Expected output

- Required personas can create user profiles.
- These profiles represent diverse user groups of government officials.
- Consulting firm will develop user workflows and scenarios.
- Consulting firm will align goals and tasks for the Nothi system
- Consulting firm will use stakeholder insights for design decisions to ensure quality and user satisfaction


## 17. Information Architecture Planning (IAP):

To represent the system's features and functionalities, a well-structured information architecture should be developed which includes designing clear navigation paths and organizing information in a way that is easy to understand and access.

## Expected output

- Consulting firm will incorporate user feedback on organization
- IAP will optimize information hierarchy
- It ensures seamless user experience


## 18. Wireframing and Prototyping Iterations:

To visualize the layout and structure of the Nothi system, Consulting firm will design wireframes and low fidelity prototypes.

## Expected output

Page 24 of 48
Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

---

# Page 58

- Consulting firm will design wireframes for Nothi system and create low-fidelity prototypes
- It will visualize layout and structure to incorporate essential functionalities
- Consulting firm will receive feedback on wireframes and prototypes to refine design based on iterations.
- Consulting firm will test usability and navigation flow to ensure intuitive user interface and validate design decisions through prototyping

## 19. Feedback Incorporation and Communication with Stakeholders:

To refine the user interface, Consulting firms work on the design based on the user feedback and stakeholder input.

### Expected output

- Consulting firm will gather user feedback on the user interface to collect stakeholder input and insights
- Consulting firm will analyze and evaluate feedback received to identify areas for improvement and refinement
- Consulting firm will seek approval and alignment on design changes and iterate on the design based on feedback
- Consulting firm must ensure continuous communication throughout the process

## 20. Visual Design and Branding Guidelines:

To define design principles, interaction patterns and visual standards for the Nothi system, user guidelines will be prepared.

### Expected output

- Consulting firm will define design principles for Nothi system to establish interaction patterns and guidelines.
- Consulting firm will also create visual standards and style guides to develop consistent branding guidelines.

## 21. Accessibility for Diverse User Needs:

To reach diverse user needs, Consulting firm design and develop the Nothi system by considering some areas like visual accessibility, keyboard accessibility, alternative text for image, simple language, error handling, consistent navigation and accessibility standards.

### Expected output

Page 25 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

![img-0.jpeg](img-0.jpeg)

![img-1.jpeg](img-1.jpeg)

---

# Page 59

- Consulting firm ensures visual accessibility considerations
- Consulting firm also implement keyboard accessibility and alternative text for images
- Consulting firm uses simplified language for better comprehension
- Consulting firm plans to perform system testing for accessibility compliance

## 5.2.4. Integration

## 22. Scope of the Assignment:

- **Integrate 3rd party tools with Nothi (OCR, Spell Checker, STT, E-sign):** Successful integration with various technology, data, or service points, facilitated by the information mediator layer, is the key to the success of the Nothi initiative. The information mediator acts as a data exchange layer, enabling seamless communication and interoperability between different systems and applications. Examples of the information mediator's role include facilitating data exchange between government agencies, integrating external service providers, and connecting with data repositories and APIs. The final integration scope will not be limited to these examples, as the information mediator layer allows for flexible and scalable integration possibilities.

- **AI-Powered Digital Assistant:** Integration of an AI-powered smart chatbot that adheres to international standards. AI-powered chatbot technologies, such as ChatGPT, Google Bard, Jasper, etc., will be integrated to provide advanced conversational capabilities and enhance user experience.

- **Integration of OCR (Optical Character Recognition), Cam Scanner, Facial Recognition, Biometric Login, and Photo Editor Tools:** These modules will be integrated with Nothi using global standards to enable efficient document processing, identity verification, and image editing functionalities on mobile devices.

- **Integration with Government Stacks and Systems:** Integration with other government stacks and systems to enable seamless data exchange, interoperability, and collaboration between different government entities.

- **Documentation and Standards:** Documentation of integration processes, protocols, and standards to facilitate future integrations and ensure consistency, scalability, and interoperability.

- **Information Mediator Layer:** To develop an information mediator layer to enable smooth data exchange and interoperability within the Nothi platform, ensuring seamless, secured, and provision-based integration between different systems and services.

## Integrate external applications like ERP, HRM, GRS etc. with Nothi

The proposed solution must have the facility to integrate with other office applications to receive memo & Dak. Solution provider will be responsible for:

Page 26 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

![img-0.jpeg](img-0.jpeg)

---

# Page 60

- Secure the communication between the API's (https, secure session, API validation, random key generation etc)
- Report panel for utilization.
- Admin UI to enable/disable communication with other application.
- To Enable source IP/domain restriction.
- API key resetting automatically after a certain period of time.
- Integration with various assistive technologies.


# 23. Expected output:

The firm will ensure:

- Interoperability among systems
- Simplicity of use.
- Reliability
- Efficiency (fast enough for the purpose it was created, real-time vs regular updates)
- Minimum development cost
- Conform to standards
- Ensure data is sent to/received from trusted sites. Data integrity must be maintained.


### 5.2.5. Quality Assurance and load testing

## a. Scope of the assignment

The QA and testing team's mission are to help developers to deliver the best possible product within the estimated timeline, detecting any issues that might block the successful operation of the software or even affect the user experience. For the overall management SO 9001/AS9100/ Six Sigma/CMMI can be follow by tailoring according to need. There will be 2 major parts of the quality assessment:

1. Functional - the product's compliance with functional (explicit) requirements and design specifications. This aspect focuses on the practical use of software, from the point of view of the user: its features, performance, ease of use, absence of defects.
2. Non-Functional - system's inner characteristics and architecture, i.e. structural (implicit) requirements. This includes the code maintainability, understandability, efficiency, and security.

## 24. Expected output

1. Quality Planning: Develop a comprehensive quality management plan that outlines the objectives, processes, and resources required to ensure the quality of the Nothi.
2. Requirement Validation: Verify and validate the requirements of the system to ensure they are complete, accurate, and aligned with stakeholder expectations.
3. Test Planning and Execution: Plan and execute testing activities, including functional, performance, security, and usability testing, to identify defects, ensure system reliability,

---

# Page 61

and validate system behavior. To ensure maximum quality of the platform both manual and automated tests will have to be performed.

4. Defect Tracking and Resolution: Establish mechanisms to track, prioritize, and resolve defects identified during testing or reported by users, ensuring timely resolution and quality improvement.

5. Quality Control and Process Compliance: Implement quality control measures to monitor adherence to defined processes, standards, and best practices throughout the development and maintenance lifecycle.

6. Documentation and Audit: Maintain comprehensive documentation of quality processes, test plans, test cases, and test results. Conduct periodic quality audits to identify areas for improvement and ensure compliance with quality standards.

Hiring firm should have to perform below Function testing and non-functional testing:

a. Unit testing

b. Integration testing

c. Regression testing

d. Smoke testing

e. User Acceptance testing

f. Localization

g. Globalization

h. Interoperability

i. Cross-browser testing / cross-platform testing

j. Performance testing

k. Load Testing

l. Stress Testing

m. Volume Testing

n. Scalability Testing

25. Load Test

Software load testing is a type of performance testing that evaluates the behavior and performance of a software system under normal and anticipated peak load conditions. It involves subjecting the software application to simulated user traffic and workload to assess its response time, scalability, and reliability. The primary goal of load testing is to identify performance bottlenecks and ensure that the software can handle the expected user load without degradation in performance.

Key aspects and objectives of software load testing will be:

1. Performance Assessment.

2. Response Time Analysis.

Page 28 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

![img-0.jpeg](img-0.jpeg)

---

# Page 62

3. Stress Testing.
4. Resource Utilization.
5. Performance Optimization.
6. Failover and Recovery Testing
7. Capacity Planning

The consultant firm will be responsible to perform a load test on overall D-Nothi application, rectifying the artifacts and resolving accordingly.

# 5.2.6. Support \& maintenance

The firm will ensure continuous support and maintenance by deploying multi-layered support services. The scope of the assignment and deliverables are:

## 1. Helpdesk Support (1st Layer Support):

The efficient provision of first layer helpdesk support will be the responsibility of the firm. A number of dedicated agents will be responsible for addressing user queries and providing assistance.

The firm will ensure that dedicated agents are available for the helpdesk and support team will be well-equipped and capable of delivering high-quality support services.

## 2. Issue Management (2nd Layer Support):

For issue management, we need to have a monitoring and review stage after actions are implemented.

- Issue's investigation, issue Categorization, Prioritization and Escalation.
- Preparing and managing SoP based on the frequently asked questions and fixing basic level troubleshooting issues of application, database, and infrastructure in accordance with the prepared SoP.
- Collaboration and coordination among the layers
- Collecting feedback from both service recipient and service provider end and adjusting feedback through the proper communication and coordination with Nothi team.
- Prepare customized support reports for the management


## 3. Technical Support (3rd Layer Support):

Consulting firm will ensure third layer technical support in collaboration with core technology partners of Nothi platform.

---

# Page 63

- Core applications, Database and Infrastructure level bug fixing.
- Accommodating change requests at Core applications, Database and Infrastructure level
- Continuously analyze service logs and take necessary actions if required.
- Taking prompt preventive action solely or with the help of core technology partners if any misconfiguration or anomaly is found in the Core applications, Database and Infrastructure.
- Periodically health checking of Core applications, Database and Infrastructure.

The consulting firm will have to deploy:

- A support ticket management system and provide necessary accesses to the management so that they can track the issues and monitor the overall project status.
- An online FAQ with possible solutions should be available for the user. The consulting firm will ensure to up to date the FAQtal/product portal


# 5.2.7. Capacity Management:

The consulting firm will develop a capacity management framework, provide training support, assist with training planning and materials, provide trainers, collect feedback, and offer other relevant assistance as needed for capacity enhancement.

- The Consulting firm will arrange at least 2 times to explore local industries best practice.
- The Consulting firm will assist to prepare and share the training related documents, presentations and user manuals.
- Furthermore, any other relevant assistance regarding training and workshop will be provided by the consulting firm as and when required.


### 5.2.8. Documentation and Manuals

Interactive Online User Manual \& Training Manual should be available for the user.

## Expected output

- Nothi Online Manual should be available on platforms like Gitbook, Atlassian documentation etc.
- The System should have user management in documentation platforms.
- Online manual should consist of navigation, chaptering, searching, mock representation.
- Training manuals should be available online.
- Change management documents should be available online.
- Version management documents should be available online.
- SOP (Standard Operation Procedure) should be available online.

Page 30 of 48
Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

---

# Page 64

- Any other documents as and when required.


# 5.2.9. Workshop and Knowledge transfer:

The firm will cover the costs of workshops, training, and certification for the Nothi initiative. These activities will bring stakeholders together to enhance existing systems, equip staff with necessary skills, ensure data security, and leverage emerging technologies. Capacity development will focus on enhancing technical expertise and fostering innovation. The firm's commitment to continuous learning will drive the success of Nothi. This below section may fluctuate and should not be limited to the scope explained within this section.

### 5.2.9.1. Workshop

- Conducting a series of workshops to facilitate knowledge sharing, collaboration, and alignment among stakeholders.
- Each workshop will focus on specific areas such as user experience, proactive service delivery, infrastructure \& application architecture, emerging technology, and continuous improvement.
- A series of workshops will be conducted to promote knowledge sharing and enhance collaboration. This includes Quarterly Review Workshops, Knowledge Sharing \& Capacity Development Sessions, , and External Workshops focusing on UI/UX, Enterprise Architecture, Infrastructure, Emerging Technology, Source code \& Architectural Document Handover etc. These workshops will facilitate valuable discussions and enable participants to stay informed about the latest developments and industry trends in their respective domains.


### 5.2.9.2. Training/Knowledge Transfer/Capacity Development

- Knowledge transfer initiatives will be implemented to share domain-specific knowledge and best practices among team members.
- These training sessions will cover a wide range of topics, ensuring comprehensive understanding and proficiency among staff members.
- Capacity building programs will be implemented to enhance technical skills and knowledge of the team members.
The focus will be on emerging technologies and industry best practices to stay updated with the latest trends and advancements.

---

# Page 65

# 5.2.10. Language and Localization

The language for the solution will be Bangla and the solution should be adapted to the other language especially in the English Version.

### 5.2.11. Resource Auditing

## Expected output

- The solution should provide proper auditing of all data resources, inclusive of the details associated with creation, modification and deletion operations. These details should include the identity of the user performing the operation, and the operation timestamp.
- All deletions should be soft deletes in which the "deleted" resources are either logically marked as deleted or are moved to an online archive. After a certain time, for example 7 days, the system will clean all deleted information but the log will remain intact.
- The solution must retain a copy of all data resources which are transmitted to external systems.


### 5.2.12. Availability

- The solution is expected to be available 24 hours per day, 7 days per week.
- The allowed downtime for regular maintenance is 2 to 4 hours per month.
- Solutions must provide a test environment.
- Solutions should provide for automatic failover between the production and the disaster recovery environments.
- Solutions must provide for real-time replication between the production and disaster recovery environments.
- The consultant firm will be responsible to submit an availability report at the end of each quarter.


### 5.2.13. Fault Tolerance

- The solution should implement proper exception handling at all layers.
- The solution must be able to recover from exceptions relating to communication failures with external or remote systems.
- The solution must ensure atomicity of transactions such that if any element of a transaction is not successful then the whole transaction is roll-backed completely.
- The solution must ensure that no transaction failure will result in irrecoverable data loss.
- The solution must report back all relevant exception and error messages with clear instructions on recovery methods and next steps.

---

# Page 66

# 5.2.14. Supportability

The solution should be modifiable, extensible, and evolvable so as to allow for the future addition of new functionality, features, and capabilities, and exploitation of new technologies.

### 5.2.15. Configurability

- The behavior of the solution should be controlled through configuration.
- Changes to configuration should not require the modification of source code or redeployment of any packages or compiled objects.
- Local or Central Database tables should be used to store the configuration that controls the solution behavior. This configuration should be loaded automatically at runtime.


### 5.2.16. Scalability

The solution should have the ability to easily expand to accommodate additional users and additional transactions and data as the additional users are added.

### 5.2.17. Configuration Management

Al of the source (l.e. software program codes, database object codes, configuration files, operating system scripts, and system documents) for the solution must be maintained under version control software.

### 5.2.18. Human Factors

- The solution should be intuitive and easy to use by users without prior training.
- The solution should be easy to learn and should allow users to efficiently complete tasks once they have learned the solution.
- The solution should be designed to limit the quantity and severity of user errors and should provide the user with clear error messages and instructions on error recovery.

---

# Page 67

1. Delivery Plan

|  Major Area | Expected Deliverables | Q1 | Q2 | Q3 | Q4 | Q5 | Q6  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|   |  | Month 1-4 | month 5-8 | Month 9-12 | Month 13-16 | Month 17-20 | Month 21-24  |
|  Project Plan | Prepare and submit plan and outlining the approach, objectives, scope, and processes |  |  |  |  |  |   |
|   | Submission of inception report |  |  |  |  |  |   |
|   | Delivery of Project Management Documents |  |  |  |  |  |   |
|   | Prepare SRS Document |  |  |  |  |  |   |
|   | Prepare FRS Document |  |  |  |  |  |   |
|   | Prepare and submission of UML document |  |  |  |  |  |   |
|   | Change management and track change reports submission |  |  |  |  |  |   |
|  UI/UX | User Research and Analysis |  |  |  |  |  |   |
|   | Interactive Interaction |  |  |  |  |  |   |
|   | Information Architecture Planning (IAP) |  |  |  |  |  |   |
|   | Wireframing and Prototyping Iterations |  |  |  |  |  |   |
|   | Feedback Incorporation and Communication with Stakeholders |  |  |  |  |  |   |

Page 34 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

---

# Page 68

|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

---

# Page 69

|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|   |

---

# Page 70

|   | Continuous support and monitoring of issues – Remote |  | Continuous Support |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

---

# Page 71

# Other Delivery: (Reimbursable Cost)

Other than the delivery item mentioned above, the supplier will provide the below products/licenses that will be reimbursable upon delivery.

|  SL | Description | Quantity  |
| --- | --- | --- |
|  01 | Project Management tools-Clickup | Licenses for 10 seats for 1 year  |
|  02 | Text Editor | Hosted model, unlimited user  |
|  03 | Call Center solution (opensource/Shared) and accessories for the support members | For 10 persons  |

1. Duration of the contract: Duration of the contract is 24 months (Subject to the extension of the project and availability of the fund)
2. Payment Schedule:

According to the above mentioned delivery plan (in section 6) the payment will be disbursed as per following scheduled as per the acceptance of the deliverables by the client.

|  Timeline | Q1 | Q2 | Q3 | Q4 | Q5 | Q6  |
| --- | --- | --- | --- | --- | --- | --- |
|   | (End of 04 months after signing the contract) | (End of 04 months after signing the contract) | (End of 04 months after signing the contract) | (End of 04 months after signing the contract) | (End of 04 months after signing the contract) | (End of 04 months after signing the contract)  |
|  \% Of Payment | $10 \%$ | $20 \%$ | $20 \%$ | $15 \%$ | $15 \%$ | $20 \%$  |

---

# Page 72

1. Work Distribution and Team Composition:

|  SL | Position | Resource Unit | Minimum Qualification | Brief Job Descriptions  |
| --- | --- | --- | --- | --- |
|   |  |  | Project Management |   |
|  1 | Team Lead | 1 | i) Minimum graduate in Computer Science and Engineering/ICT. ii) 10 years of progressive experience with at least 5years' experience in managing large scale IT projects. iii) Past Experience in leading such an assignment, role including software design and development. | The Project Lead is responsible for the day-to-day operational management of the project, including overseeing the work and preparation of project progress reports. The chosen candidate will be responsible for regular reporting to the client and ensuring effective communication throughout the project. They will also be responsible for overseeing all technical aspects of the project implementation, including analyzing the user requirements, developing software design specific, selecting the appropriate technical solutions, and ensuring the successful implementation for long-term sustainability.  |
|  2 | Business Analyst | 1 | • Minimum Bachelors in CS/CSE/EEE or any relevant discipline from university. • Minimum 8 years professional experience in IT Industry. • Minimum 5 years professional experience as a business analyst. | The Business Analyst will be responsible for conducting business analysis and developing business requirement specifications for the project, under the guidance of the Project manager. They will collaborate closely with stakeholders to gather and document requirements, analyze business processes, and identify areas for improvement. The Business Analyst will play a crucial role in understanding and documenting business needs, translating them into clear and concise  |

Page 39 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

---

# Page 73

|   |  |  |  | specifications, and ensuring alignment between business requirements and technical solutions. They will work as part of the project team to facilitate effective communication and collaboration between business and technical stakeholders throughout the project lifecycle.  |
| --- | --- | --- | --- | --- |
|  3 | Content Designer | 1 | - Minimum graduate in any disciplines from any university.
- Should have minimum 03 years of profound experience in the field of graphics design and digital content preparation. | Content Designer must be experienced in working with agile teams. Ability to collaborate closely with developers, copywriters and UX designers.
Create, improve, and apply wireframes, prototypes, style guides, and user flows, as well as effectively express interaction concepts using any of these approaches. Present and defend design decisions. Design decisions should be based on the overall design roadmap as well as design thinking and fundamental principles (i.e., color theory, visual weight, etc.)
Continually design team must be updated with the latest changes in industry's standards.  |
|   |  |  | Development and Enhancement |   |
|  4 | Lead Developer-web | 1 | i) Minimum graduate in Computer Science and Engineering/ICT preferably having a degree from a reputed university.
ii) At least 7 years of progressive experience in maintaining | Conduct requirement analysis for a particular ICT for development solution. Develop the necessary business and system specifications
Provide assistance to develop system design for any technical solutions. Develop URS, SRS for any outsourcing of project work. Carry out the technical evaluation for project development  |

Page 40 of 48 Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

---

# Page 74

|   |  |  | Development team for a large-scale application. | standardization Monitor execution of the outsourced project work. The lead developer- web will analyze the most effective and efficient solution for the development  |
| --- | --- | --- | --- | --- |
|   | Lead Developer-Mobile | 1 | i) Minimum graduate in Computer Science and Engineering/ICT preferably having a degree from a reputed university.
ii) At least 5 years of progressive experience in maintaining Development team for a large scale application. | Develop the assigned task and assist Mobile Apps Developer to accomplish the project & report on daily basis to team Lead.
The lead developer- mobile will analyze the most effective and efficient solution for the development  |
|   | Database Administrator | 1 | - At least 5 (Five years) of experience as system administration
- Bachelors in CSE/CS/IT/ICT/APE/ETE/EEE or equivalent
- Advanced knowledge of high transactional mysql Database administration
- Ability to ensure smooth software deployment by writing script updates and running diagnostics | Provide first and/or second-level support for MySQL databases, replication settings, cluster environment, etc.
Perform schedule and routine database administration tasks including purging, portioning, backup, etc.
Execute preventive and proactive action on the database environment as suggested
Ensure database-level security settings
Administrate the LAMP environment
Must be skilled in MySQL database, Cluster Database, etc.  |

---

# Page 75

|  Build database systems of high availability and quality depending on each end user's specialized role | |
| --- | --- |
|  Design and implement a database by the end user's information needs and views | |
|  Define users and enable data distribution to the right user, in the appropriate format, and on time | |
|  Use high-speed transaction recovery techniques and backup data | |
|  Minimize database downtime and manage parameters to provide fast query responses | |
|  Provide proactive and reactive data management support and training to users | |
|  Determine, enforce and document database policies, procedures, and standards | |
|  Perform tests and evaluations regularly to ensure data security, privacy, and integrity | |
|  Monitor database performance, implement changes and apply new patches and versions when required | |

![img-0.jpeg](img-0.jpeg)

---

# Page 76

|  7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  11 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  12 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  13 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  14 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  15 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  16 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  17 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  18 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  19 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  20 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  21 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  22 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  23 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  24 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  26 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  27 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  28 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  29 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  30 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  31 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  32 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  33 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  34 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  35 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  36 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  37 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  38 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  39 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  40 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  41 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  42 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  43 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  44 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  45 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  46 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  47 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  48 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  49 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  50 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  51 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  52 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  53 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  54 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  55 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  56 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  57 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  58 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  59 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  60 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  61 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  62 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  63 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  64 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  65 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  66 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  67 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  68 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  69 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  70 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  71 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  72 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  73 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  74 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  76 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  77 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  78 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  79 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  80 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  81 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  82 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  83 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  84 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  85 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  86 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  87 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  88 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  89 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  90 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  91 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  92 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  93 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  94 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  95 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  96 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  97 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  98 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  99 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  100 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  101 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  102 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  103 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  104 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  105 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  106 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  107 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  108 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  109 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  110 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  111 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  112 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  113 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  114 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  115 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  116 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  117 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  118 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  119 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  120 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  121 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  122 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  123 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  124 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  125 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  126 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  127 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  128 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  129 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  130 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  131 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  132 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  133 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  134 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  135 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  136 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  137 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  138 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  139 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  140 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  141 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  142 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  143 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  144 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  145 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  146 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  147 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  148 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  149 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  150 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  151 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  152 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  153 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  154 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  155 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  156 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  157 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  158 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  159 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  160 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  161 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  162 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  163 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  164 | | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  165 | | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  166 | | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  167 | | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  168 | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  169 | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  170 | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  171 | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  172 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
|  173 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

---

# Page 77

|  9 |  |  |  | i) Minimum graduate in
Computer Science and
Engineering/ICT or relevant
subjects preferably having a
degree from a reputed university.
ii) At least 2 years of progressive
experience in designing and
developing enterprise grade
Mobile application | The Mobile App Developer will develop the
mobile app for both ios and android and ensure the
product's usability and stability based on
requirements. Assist team members in critical
areas of programming.  |
| --- | --- | --- | --- | --- | --- |
|  10 |  |  |  | i) Minimum graduate in any
subject
ii) At least 3 years experiences on
providing on writing technical
document | Record Technical description of features, API.
Prepare user manual by describing the current flow
of application
Create release notes with proper explanation for
user  |
|   |  |  | Integration |  |   |
|  11 | Integration Engineer | 1 | i) Minimum graduate in
Computer Science and
Engineering/ICT preferably
having a degree from a reputed
university.
ii) Minimum 3 years experiences
in Integration/system testing
which all ensure bug free
application | Defining an overarching enterprise architecture
which integrates multiple platforms, to allow the
initiation, flow, processing and management of
data flows in a secure and reliable manner. |   |

---

# Page 78

|  12 | Integration Support | 1 | i) Minimum graduate in Computer Science and Engineering/ICT preferably having a degree from a reputed university.
ii) Minimum 2 years experiences in Integration/system support which all ensure bug free application | Ensuring that integration solutions can be delivered, deployed and operated in a highly repeatable and predictable manner through interaction and collaboration with Integration Expert.  |
| --- | --- | --- | --- | --- |
|  13 | Technical Writer | 1 | i) Minimum graduate in any subject
ii) At least 3 years experiences on providing on writing technical document | Record Technical description of features, API, 3rd party integration
Prepare user manual by describing the current flow of application
Create release notes with proper explanation for user  |
|   |  |  | Quality Assurance |   |
|  14 | QA Lead | 1 | i) Minimum graduate in Computer Science and Engineering/ICT.
ii) At least 5 years of progressive experience in Quality Assurance. | To plan, conduct, and monitor the test and inspecting the service delivery eco-system to ensure its quality
To prepare documentation for quality assurance activities
To identify the QA requirements to meet the quality standards  |

---

# Page 79

|   |  |  |  |  | To facilitate the team by defining the task and providing all the necessary resources to execute the testing activities  |
| --- | --- | --- | --- | --- | --- |
|   |  |  |  | i) Minimum graduate in any subjects
ii) 2 years experiences in building/configuring automated tools which will do crucial testing to make a bug free application | QA Engineer is expected to design and develop automated test procedures on the basis of requirements
(S) he is expected to execute the test cases (both automated and manual) all across the system by following the procedures. This role is about designing the interface to ensure it delights the user.  |
|   |  |  |  | i) Minimum graduate in any subjects
ii) 2 years experiences in building/configuring automated tools which will do crucial testing to make a bug free application | QA Engineer is expected to design and develop both automated and manual test procedures on the basis of requirements
(S) he is expected to execute the test cases all across the mobile app by following the procedures. This role is about designing the interface to ensure it delights the user.  |
|   |  |  |  | i) Minimum graduate in any subjects
ii) 2 years experiences in building/configuring automated tools which will do crucial testing to make a bug free application | Test Engineer will thoroughly check materials, procedures, and electrical or network systems to ensure that end-users get high-quality, functional outputs from the platform. They must run tests on various components and features in order to identify and fix technical complexities and issues.  |
|   |  |  |  | i) Minimum graduate in any subjects
ii) 2 years experiences in building/configuring automated tools which will do crucial testing to make a bug free application | Test Engineer will thoroughly check materials, procedures, and electrical or network systems to ensure that end-users get high-quality, functional outputs from the platform. They must run tests on various components and features in order to identify and fix technical complexities and issues.  |

Page 46 of 48

Hiring a firm for enhancement and maintenance of eNothi system (D-nothi)

---

# Page 80

|  18 | Test Engineer -- Mobile | 2 | i) Minimum graduate in any subjects
ii) 2 years experiences in building/configuring automated tools which will do crucial testing to make a bug free application | Test Engineer will thoroughly check materials, procedures and electrical or network systems to ensure that end-users get high-quality, functional outputs of the app. They must run tests on various components and features in order to identify and fix technical complexities and issues.  |
| --- | --- | --- | --- | --- |
|  19 | Technical Writer | 1 | i) Minimum graduate in any subject
ii) At least 3 years experiences on providing on writing technical document | Record Technical description of features, API, 3rd party integration
Prepare user manual by describing the current flow of application
Create release notes with proper explanation for user  |
|   |  |  | Support and Helpdesk |   |
|  20 | Support Manager | 1 | - A bachelor's or master's in Computer Science and Engineering/ICT related Subject preferably having a degree from a reputed university.
- Must have minimum 10 years of profound experience with IT project in the field of support management.
- Must have minimum 5 IT/ICT enable software project support management (maintenance and support) experience which should include minimum 3 (Three) e- | Assessing the technical needs of clients.
Establishing and maintaining strong relationship across teams and with clients.
Continuously measuring service satisfaction levels.
Managing and upholding the troubleshooting escalation process.
Identifying gaps in the support process and amending it accordingly.
Effectively managing, developing and training the support team.  |

Page 47 of 48

---

# Page 81

|   |  |  | Government application/digital service application for the public sector with the government organization.
- Strong record of working with government organizations and their personal structures. | Coordinating and managing all relevant stakeholders including support help desk, customers and other teams that are involved in support operations.  |
| --- | --- | --- | --- | --- |
|   |  |  | i) Minimum graduate in any subject
ii) At least 2 years experiences on providing software support services | Communicate and work with customers to resolve IT related support requests. Perform assigned change requests. Improve customer service, perception, and satisfaction.  |
|   | 21 | System Engineer (L2) | 2 | i) Minimum graduate in any subject
ii) At least 2 years experiences on providing software support services  |
|   | 22 | Support Executive (L1) | 8 | Support Executive will provide support to Users from different offices that need dedicated support to run the application smoothly.  |

---

# Page 82.1

# Appendix 2: Report

## Reporting Requirements

|  Major Area | Expected Deliverables | Q1 |  |  |  |   |
| --- | --- | --- | --- | --- | --- | --- |
|   |  | Month 1-4 |  |  |  |   |
|  Project Plan | Prepare and submit plan and outlining the approach, objectives, scope, and processes | MP | M
P |  |  |   |
|   | Submission of inception report |  |  |  |  |   |
|   | Delivery of Project Management Documents |  |  |  |  |   |
|   | Prepare SRS Document |  |  |  |  |   |
|   | Prepare FRS Document |  |  |  |  |   |
|   | Prepare and submission of UML document |  |  |  |  |   |
|   | Change management and track change reports submission |  |  |  |  |   |
|  UI/UX | User Research and Analysis |  |  |  |  |   |
|   | Interactive Interaction |  |  |  |  |   |
|   | Information Architecture Planning (IAP) |  |  |  |  |   |
|   | Wireframing and Prototyping Iterations |  |  |  |  |   |
|   | Feedback Incorporation and Communication with Stakeholders |  |  |  |  |   |
|   | Visual Design and Branding Guidelines |  |  |  |  |   |
|  Development | Continuous Development (all Module) |  |  |  |  |   |
|   | Continuous Enhancement (all Module) | Continuous Enhancement & bug fixing |  |  |  |   |
|   | Dashboard |  |  |  |  |   |
|   | Audit Trail |  |  |  |  |   |
|   | Reporting Panel |  |  |  |  |   |

![img-0.jpeg](img-0.jpeg)

---

# Page 82.2

# Reporting Requirement

## Statement as per Deliverable.

|  Q2 | Q3 | Q4 | Q5 | Q6  |
| --- | --- | --- | --- | --- |
|  Month 5-8 | Month 9-12 | Month 13-16 | Month 17-20 | Month 21-24  |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |
|  |   |   |   |   |


---

# Page 83.1

|   | Notification system |  |  |  |  |   |
| --- | --- | --- | --- | --- | --- | --- |
|   | Archiving system |  |  |  |  |   |
|   | API Gateway |  |  |  | F |   |
|   | Product Portal |  |  |  |  |   |
|   | Mobile App Development |  |  |  |  |   |
|  Integrati on | Continuous integration with other system |  |  |  |  | Continuous  |
|   | Digital Signature |  |  |  |  | Continuous  |
|   | Smart Search |  |  |  |  |   |
|   | Guard file |  |  |  |  |   |
|   | Integration with Other offices |  |  |  |  |   |
|  QA | Prepare and submit -outlining the approach, objectives, scope, and processes |  |  |  | F |   |
|   | Development of comprehensive test plans & test schedules. |  |  | F |  | R  |
|   | Creation of test cases and test scripts |  |  |  |  | R  |
|   | Execute test cases (automated and Manual) |  |  |  |  |   |
|   | Implementation of a defect tracking system |  |  |  |  |   |
|   | Load-Testing |  |  |  |  |   |
|   | Reporting and Recommendations |  |  |  |  |   |
|  Office Migrati on | Migration of 300 offices to Dnothi from Enothi |  |  |  | F |   |
|  Worksh op | Local workshop | F |  |  |  |   |
|  Knowle dge Sharing Session | Prepare and submit knowledge base report |  |  |  |  |   |
|   | Continuous update |  |  |  |  |   |
|   | Knowledge sharing |  |  |  |  |   |
|  Support & helpdes k | Deploy and manage help desk associates/Agents (level 1 and Level 2) |  |  |  |  |   |
|   | Arrange and manage SIP channels for incoming and outgoing calls |  |  |  |  |   |

![img-0.jpeg](img-0.jpeg)

---

# Page 83.2

|   | P1 |  |  |  | P2 |  |  |  | F | Continuous Enhancement  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|   |  |  |  |  | F |  |  |  | Continuous Enhancement |   |
|   |  |  |  |  | Continuous Enhancement |  |  |  |  |   |
|   |  | F |  |  |  |  |  |  | Continuous Enhancement |   |
|   |  | F |  |  |  |  |  |  | Continuous Enhancement |   |
|   | Continuous Enhancement |  |  |  |  |  |  |  |  |   |
|   | Continuous Integration |  |  |  |  |  |  |  |  |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|   |  |  |  |  | Continuous Enhancement |  |  |  |  |   |
|   |  |  |  |  |  | R |  |  |  |   |
|   |  |  | R |  |  |  | R |  |  | R  |
|   |  |  | F |  |  |  | F |  |  | F  |
|   | F |  |  |  | F |  |  | F |  |   |
|   | F |  |  |  | F |  |  | F |  | F  |
|   | F |  |  |  | F |  |  | F |  | F  |
|   |  | F |  |  |  | F |  |  | F |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |
|  |   |   |   |   |   |   |   |   |   |   |


---

# Page 84.1

|   | Deploy and maintenance of Help desk ticket management system |   |
| --- | --- | --- |
|   | Continuous support and monitoring of issues -on site |   |
|   | Continuous support and monitoring of issues -Remote |   |
|   | Analyze, compile and escalation for remedy |   |
|   | Assist to create knowledge base |   |
|   | Internal Knowledge transfer |   |
|   | Report and documentation |   |
|  Other
Reports | Availability Report |   |
|   | Incident Report |   |
|   | Detailed Report of system enhancement |   |
|  Legends |  | Major Delivery  |
|   | MR | Master Plan  |
|   | P1 | Phase  |
|   | P2 | 2  |
|   | R | Revised Plan  |
|   | F | Final Delivery  |

---

# Page 84.2

# Continuous Support

# Continuous Support

# Continuous Support

# Continuous Support

# Continuous Support

# Continuous Support

# Continuous Support

# Continuous Support

# Continuous Support

![img-0.jpeg](img-0.jpeg)

---

# Page 85

# Appendix 3: Key Personnel

|  Staffing Schedule |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  No | Name of Staff | Staff-Month Input in month by Quarter |  |  |  | Total Staff-Month Input (During Development) |  |  |  | Staff-Month Input in month by Quarter |  |  |  | Total Staff-Month Input (During Maintenance) |  |  |  | Grand Total Staff Man Month |   |
|  Details |  | Q1 | Q2 | Q3 | Q4 | Home | Field | Total | Q5 | Q6 | Q7 | Q8 | Home | Field | Total |  |  | Grand Total |   |
|  1 | Team Lead | 3 | 3 | 2 | 1 | 9 |  | 9 | 2 | 1 | 1 | 2 | 6 |  | 6 |  | 15 |   |
|  2 | Business Analyst | 3 | 3 |  |  | 6 |  | 6 |  |  |  |  | 0 |  | 0 |  | 6 |   |
|  3 | Content Designer | 3 | 3 | 3 |  | 9 |  | 9 |  |  |  |  | 0 |  | 0 |  | 9 |   |
|  4 | Lead Developer-Web | 1 | 2 | 3 | 3 | 9 |  | 9 | 3 | 2 |  |  | 5 |  | 5 |  | 14 |   |
|  5 | Lead Developer-Mobile | 1 | 2 | 3 | 3 | 9 |  | 9 | 3 | 2 |  |  | 5 |  | 5 |  | 14 |   |
|  6 | Database Administrator | 3 | 3 |  |  | 6 |  | 6 |  |  |  |  | 0 |  | 0 |  | 6 |   |
|  7 | Developer-Web-Frontend |  | 3 | 3 | 3 | 9 |  | 9 | 3 | 3 | 3 |  | 9 |  | 9 |  | 18 |   |
|  8 | Developer-Web-Frontend |  | 3 | 3 | 3 | 9 |  | 9 | 3 | 3 | 3 |  | 9 |  | 9 |  | 18 |   |
|  9 | Developer-Web-Frontend |  | 3 | 3 | 3 | 9 |  | 9 | 3 | 3 | 3 |  | 9 |  | 9 |  | 18 |   |
|  10 | Developer-Web-Backend |  | 3 | 3 | 3 | 9 |  | 9 | 3 | 3 | 3 |  | 9 |  | 9 |  | 18 |   |
|  11 | Developer-Web-Backend |  | 3 | 3 | 3 | 9 |  | 9 | 3 | 3 | 3 |  | 9 |  | 9 |  | 18 |   |
|  12 | Developer-Web-Backend |  | 3 | 3 | 3 | 9 |  | 9 | 3 | 3 | 3 |  | 9 |  | 9 |  | 18 |   |

![img-0.jpeg](img-0.jpeg)

---

# Page 86

|  13 | Mobile App Developer | 3 | 3 | 3 | 9 | 9 | 3 | 3 | 3 | 9 | 9 | 18  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  14 | Mobile App Developer | 3 | 3 | 3 | 9 | 9 | 3 | 3 | 3 | 9 | 9 | 18  |
|  15 | Technical Writer (Development & Enhancement) | 3 | 3 | 3 | 12 | 12 | 3 | 3 | 6 | 6 | 6 | 18  |
|  16 | Technical Writer (Development & Enhancement) | 3 | 3 | 3 | 12 | 12 | 3 | 3 | 6 | 6 | 6 | 18  |
|  17 | Integration Engineer | 1 | 1 | 2 | 5 | 5 | 2 | 1 | 1 | 4 | 4 | 9  |
|  18 | Integration Support | 1 | 1 | 2 | 5 | 5 | 2 | 1 | 1 | 4 | 4 | 9  |
|  19 | Technical Writer (Integration) | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 6  |
|  20 | QA Lead (Quality Assurance) | 3 | 2 | 2 | 9 | 9 | 2 | 2 | 2 | 6 | 6 | 15  |
|  21 | QA Engineer-Web | 1 | 3 | 3 | 9 | 9 | 2 | 1 | 3 | 3 | 3 | 12  |
|  22 | QA Engineer-Mobile | 1 | 3 | 3 | 9 | 9 | 2 | 1 | 3 | 3 | 3 | 12  |
|  23 | Test Engineer-Web | 3 | 3 | 3 | 12 | 12 | 3 | 1 | 4 | 4 | 4 | 16  |
|  24 | Test Engineer-Web | 3 | 3 | 3 | 12 | 12 | 3 | 1 | 4 | 4 | 4 | 16  |
|  25 | Test Engineer-Mobile | 3 | 3 | 3 | 12 | 12 | 3 | 1 | 4 | 4 | 4 | 16  |
|  26 | Test Engineer-Mobile | 3 | 3 | 3 | 12 | 12 | 3 | 1 | 4 | 4 | 4 | 16  |

---

# Page 87

|  27 | Technical Writer (Quality Assurance) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 |  |  | 6 |  | 6 | 18  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  28 | Support Manager (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 |  |  | 6 |  | 6 | 18  |
|  29 | System Engineer (L2) (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 |  |  | 6 |  | 6 | 18  |
|  30 | System Engineer (L2) (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 |  |  | 6 |  | 6 | 18  |
|  31 | Support Executive (L1) (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 | 3 | 3 | 12 |  | 12 | 24  |
|  32 | Support Executive (L1) (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 | 3 | 3 | 12 |  | 12 | 24  |
|  33 | Support Executive (L1) (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 | 3 | 3 | 12 |  | 12 | 24  |
|  34 | Support Executive (L1) (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 | 3 | 3 | 12 |  | 12 | 24  |
|  35 | Support Executive (L1) (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 | 3 | 3 | 12 |  | 12 | 24  |
|  36 | Support Executive (L1) (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 | 3 | 3 | 12 |  | 12 | 24  |
|  37 | Support Executive (L1) (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 | 3 | 3 | 12 |  | 12 | 24  |
|  38 | Support Executive (L1) (Support and Help Desk) | 3 | 3 | 3 | 3 | 12 |  | 12 | 3 | 3 | 3 | 3 | 12 |  | 12 | 24  |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 259  |
|   |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 259 | 635  |

---

# Page 88

# Appendix 4
## Services and Facilities to be provided by the Client

# "Not Applicable"

![img-0.jpeg](img-0.jpeg)

![img-1.jpeg](img-1.jpeg)

---

# Page 89

# Appendix 5: Cost Estimates

|  Cost Summary: JV between Tappware Solutions Limited & Technohaven Company Limited |   |
| --- | --- |
|  Cost Component | Contracted Price (In BDT)  |
|  Staff Remuneration | 5,27,80,000.00  |
|  Reimbursable Expenses | 12,80,000.00  |
|  Sub Total | 5,40,60,000.00  |
|  Total VAT & AIT (27%) | 1,45,96,200.00  |
|  Grand Total (Including VAT & AIT) | 6,86,56,200.00  |

# Appendix 6: Form of Bank Guarantee for Advance Payment

## "Not Used"

![img-0.jpeg](img-0.jpeg)

---